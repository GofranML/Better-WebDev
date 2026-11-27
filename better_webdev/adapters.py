"""Cross-platform OS, home directory, path adaptation, and agent compatibility adapters."""

from __future__ import annotations

import os
import platform
import shutil
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional

from .security import sanitize_paths, validate_safe_path


@dataclass
class PlatformInfo:
    os_name: str  # windows, linux, darwin
    arch: str
    home_dir: Path
    username: str
    env_vars: Dict[str, str]


def detect_platform() -> PlatformInfo:
    """Detect current OS, architecture, home directory, and username."""
    sys_name = platform.system().lower()
    if sys_name.startswith("win"):
        os_name = "windows"
    elif sys_name == "darwin":
        os_name = "darwin"
    else:
        os_name = "linux"

    home = Path.home()
    return PlatformInfo(
        os_name=os_name,
        arch=platform.machine(),
        home_dir=home,
        username=home.name or os.environ.get("USERNAME") or os.environ.get("USER") or "user",
        env_vars={
            "HOME": str(home),
            "USERPROFILE": str(home),
        },
    )


def resolve_placeholders(text: str, plat: PlatformInfo, agent_config_dir: Path) -> str:
    """Substitute portable placeholders with target machine's actual paths."""
    result = text
    result = result.replace("${AGENT_CONFIG_DIR}", str(agent_config_dir).replace("\\", "/"))
    result = result.replace("${HOME}", str(plat.home_dir).replace("\\", "/"))
    result = result.replace("${USERPROFILE}", str(plat.home_dir).replace("\\", "/"))
    return result


@dataclass
class AgentAdapter:
    agent_id: str
    display_name: str
    description: str

    def detect(self, plat: PlatformInfo) -> bool:
        return False

    def default_config_dir(self, plat: PlatformInfo) -> Path:
        return plat.home_dir / f".{self.agent_id}"

    def skills_dir(self, config_dir: Path) -> Path:
        return config_dir / "skills"

    def rules_dir(self, config_dir: Path) -> Path:
        return config_dir / "rules"

    def commands_dir(self, config_dir: Path) -> Path:
        return config_dir / "commands"

    def plugins_dir(self, config_dir: Path) -> Path:
        return config_dir / "plugins"

    def mcp_config_file(self, config_dir: Path) -> Path:
        return config_dir / "mcp_config.json"

    def compatibility_for(self, component: dict) -> TupleStatus:
        """Return compatibility status: native, adapter_supported, partial, manual_required, unsupported."""
        ctype = component.get("type", "skill")
        dist_mode = component.get("distribution_mode", "bundled")
        if dist_mode == "upstream_reference":
            return "manual_required"
        if ctype in ("skill", "rule", "workflow", "agent"):
            return "native" if self.agent_id == "antigravity" else "adapter_supported"
        if ctype in ("command", "plugin"):
            return "native" if self.agent_id == "antigravity" else "partial"
        if ctype == "mcp_server":
            return "native" if self.agent_id == "antigravity" else "adapter_supported"
        if ctype == "hook":
            return "native" if self.agent_id in ("antigravity", "claude-code") else "partial"
        return "adapter_supported"

    def install_component(
        self,
        component: dict,
        repo_root: Path,
        target_config_dir: Path,
        plat: PlatformInfo,
        dry_run: bool = False,
    ) -> Dict[str, object]:
        """Install a single component into target_config_dir with path adaptation."""
        ctype = component["type"]
        cid = component["id"]
        name = component["name"]
        dist_mode = component.get("distribution_mode", "bundled")
        compat = self.compatibility_for(component)

        if dist_mode == "upstream_reference":
            return {
                "id": cid,
                "name": name,
                "status": "manual_required",
                "compatibility": compat,
                "target_path": None,
                "message": f"Upstream reference only: {component.get('install_method', 'See manifest')}",
            }

        src_rel = component.get("canonical_path")
        if not src_rel:
            return {"id": cid, "name": name, "status": "failed", "compatibility": compat, "message": "Missing canonical_path"}

        src_path = repo_root / src_rel
        if not src_path.exists():
            return {"id": cid, "name": name, "status": "failed", "compatibility": compat, "message": f"Source missing: {src_rel}"}

        # Determine destination subdirectory based on component type and agent adapter
        if ctype == "skill":
            dest_dir = self.skills_dir(target_config_dir) / name
        elif ctype == "rule":
            dest_dir = self.rules_dir(target_config_dir)
        elif ctype == "command":
            dest_dir = self.commands_dir(target_config_dir)
        elif ctype == "plugin":
            dest_dir = self.plugins_dir(target_config_dir) / name
        elif ctype == "mcp_server":
            dest_dir = target_config_dir / "mcp" / name
        else:
            dest_dir = target_config_dir / f"{ctype}s" / name

        validate_safe_path(target_config_dir, dest_dir)

        if dry_run:
            return {
                "id": cid,
                "name": name,
                "status": "dry_run",
                "compatibility": compat,
                "target_path": str(dest_dir),
            }

        dest_dir.mkdir(parents=True, exist_ok=True)
        copied_files = 0
        if src_path.is_dir():
            for root, dirs, files in os.walk(src_path):
                rel_root = Path(root).relative_to(src_path)
                out_root = dest_dir / rel_root
                validate_safe_path(target_config_dir, out_root)
                out_root.mkdir(parents=True, exist_ok=True)
                for fn in files:
                    sfile = Path(root) / fn
                    dfile = out_root / fn
                    validate_safe_path(target_config_dir, dfile)
                    self._copy_and_adapt(sfile, dfile, plat, target_config_dir)
                    copied_files += 1
        else:
            dfile = dest_dir / src_path.name
            validate_safe_path(target_config_dir, dfile)
            self._copy_and_adapt(src_path, dfile, plat, target_config_dir)
            copied_files = 1

        # Cursor .mdc adaptation for skills/rules
        if self.agent_id == "cursor" and ctype in ("skill", "rule"):
            self._emit_cursor_mdc(dest_dir, name, component)

        return {
            "id": cid,
            "name": name,
            "status": "installed",
            "compatibility": compat,
            "target_path": str(dest_dir),
            "files_copied": copied_files,
        }

    def _copy_and_adapt(self, src: Path, dst: Path, plat: PlatformInfo, target_config_dir: Path) -> None:
        text_exts = {".md", ".txt", ".json", ".yaml", ".yml", ".toml", ".sh", ".ps1", ".py", ".js", ".ts", ".mjs", ".cjs", ".mdc"}
        if src.suffix.lower() in text_exts:
            try:
                content = src.read_text(encoding="utf-8")
                adapted = resolve_placeholders(content, plat, target_config_dir)
                dst.write_text(adapted, encoding="utf-8")
                return
            except UnicodeDecodeError:
                pass
        shutil.copy2(src, dst)

    def _emit_cursor_mdc(self, dest_dir: Path, name: str, component: dict) -> None:
        skill_md = dest_dir / "SKILL.md"
        if skill_md.is_file():
            mdc = dest_dir / f"{name}.mdc"
            if not mdc.exists():
                desc = component.get("description", name).replace('"', "'")
                body = skill_md.read_text(encoding="utf-8", errors="ignore")
                mdc.write_text(f'---\ndescription: "{desc}"\nalwaysApply: false\n---\n\n{body}', encoding="utf-8")


TupleStatus = str


class AntigravityAdapter(AgentAdapter):
    def __init__(self) -> None:
        super().__init__("antigravity", "Google Antigravity (AGY)", "Native Google Antigravity CLI/IDE ecosystem")

    def detect(self, plat: PlatformInfo) -> bool:
        return (plat.home_dir / ".gemini").exists()

    def default_config_dir(self, plat: PlatformInfo) -> Path:
        return plat.home_dir / ".gemini" / "config"


class ClaudeCodeAdapter(AgentAdapter):
    def __init__(self) -> None:
        super().__init__("claude-code", "Claude Code", "Anthropic Claude Code CLI (~/.claude)")

    def detect(self, plat: PlatformInfo) -> bool:
        return (plat.home_dir / ".claude").exists()

    def default_config_dir(self, plat: PlatformInfo) -> Path:
        return plat.home_dir / ".claude"


class CodexAdapter(AgentAdapter):
    def __init__(self) -> None:
        super().__init__("codex", "OpenAI Codex", "OpenAI Codex CLI (~/.codex)")

    def detect(self, plat: PlatformInfo) -> bool:
        return (plat.home_dir / ".codex").exists()

    def default_config_dir(self, plat: PlatformInfo) -> Path:
        return plat.home_dir / ".codex"


class GeminiCliAdapter(AgentAdapter):
    def __init__(self) -> None:
        super().__init__("gemini-cli", "Gemini CLI", "Google Gemini CLI (~/.gemini)")

    def detect(self, plat: PlatformInfo) -> bool:
        return (plat.home_dir / ".gemini").exists()

    def default_config_dir(self, plat: PlatformInfo) -> Path:
        return plat.home_dir / ".gemini"


class CursorAdapter(AgentAdapter):
    def __init__(self) -> None:
        super().__init__("cursor", "Cursor AI", "Cursor IDE (.cursor/rules & .cursor/skills)")

    def detect(self, plat: PlatformInfo) -> bool:
        return (plat.home_dir / ".cursor").exists()

    def default_config_dir(self, plat: PlatformInfo) -> Path:
        return plat.home_dir / ".cursor"

    def rules_dir(self, config_dir: Path) -> Path:
        return config_dir / "rules"


class WindsurfAdapter(AgentAdapter):
    def __init__(self) -> None:
        super().__init__("windsurf", "Windsurf", "Codeium Windsurf IDE (~/.codeium/windsurf)")

    def detect(self, plat: PlatformInfo) -> bool:
        return (plat.home_dir / ".codeium" / "windsurf").exists() or (plat.home_dir / ".windsurf").exists()

    def default_config_dir(self, plat: PlatformInfo) -> Path:
        return plat.home_dir / ".codeium" / "windsurf"


class VSCodeAgentAdapter(AgentAdapter):
    def __init__(self) -> None:
        super().__init__("vscode", "VS Code AI Agents", "VS Code Copilot / Extensions (~/.vscode)")

    def detect(self, plat: PlatformInfo) -> bool:
        return (plat.home_dir / ".vscode").exists()

    def default_config_dir(self, plat: PlatformInfo) -> Path:
        return plat.home_dir / ".vscode" / "agent-ecosystem"


class GenericAgentAdapter(AgentAdapter):
    def __init__(self) -> None:
        super().__init__("generic", "Generic File-Based AI Agent", "Portable directory-based AI agent layout")

    def detect(self, plat: PlatformInfo) -> bool:
        return True

    def default_config_dir(self, plat: PlatformInfo) -> Path:
        return plat.home_dir / ".ai-agent-ecosystem"


ADAPTERS: Dict[str, AgentAdapter] = {
    "antigravity": AntigravityAdapter(),
    "claude-code": ClaudeCodeAdapter(),
    "codex": CodexAdapter(),
    "gemini-cli": GeminiCliAdapter(),
    "cursor": CursorAdapter(),
    "windsurf": WindsurfAdapter(),
    "vscode": VSCodeAgentAdapter(),
    "generic": GenericAgentAdapter(),
}


def get_adapter(agent_id: str) -> AgentAdapter:
    if agent_id not in ADAPTERS:
        raise ValueError(f"Unsupported agent '{agent_id}'. Available: {', '.join(ADAPTERS.keys())}")
    return ADAPTERS[agent_id]


def detect_available_agents(plat: Optional[PlatformInfo] = None) -> List[str]:
    p = plat or detect_platform()
    return [aid for aid, adapter in ADAPTERS.items() if adapter.detect(p)]
