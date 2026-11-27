"""Forensic auditor for Google Antigravity (AGY) and AI agent environments."""

from __future__ import annotations

import hashlib
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from .categorizer import classify_component
from .security import (
    detect_license,
    extract_required_env_vars,
    is_sensitive_filename,
    sanitize_paths,
)

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", ".pytest_cache"}


def parse_frontmatter(md_path: Path) -> Dict[str, str]:
    """Extract simple YAML frontmatter key/value pairs from a markdown file."""
    meta: Dict[str, str] = {}
    try:
        text = md_path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return meta
    if not text.startswith("---"):
        return meta
    end = text.find("\n---", 3)
    if end == -1:
        return meta
    block = text[3:end]
    for line in block.splitlines():
        if ":" in line and not line.startswith(" ") and not line.startswith("-"):
            k, v = line.split(":", 1)
            meta[k.strip().lower()] = v.strip().strip('"').strip("'")
    if "description" not in meta:
        # fallback: first non-empty paragraph
        body = text[end + 4 :].strip().splitlines()
        for ln in body:
            s = ln.strip()
            if s and not s.startswith("#"):
                meta["description"] = s[:200]
                break
    return meta


def compute_dir_sha256(path: Path) -> Tuple[str, List[str]]:
    """Compute deterministic SHA-256 of a file or directory (excluding SKIP_DIRS and sensitive files)."""
    h = hashlib.sha256()
    files_list: List[str] = []

    if path.is_file():
        data = path.read_bytes()
        h.update(path.name.encode("utf-8"))
        h.update(data)
        return h.hexdigest(), [path.name]

    for root, dirs, files in os.walk(path):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for fn in sorted(files):
            if is_sensitive_filename(fn):
                continue
            fp = Path(root) / fn
            try:
                rel = fp.relative_to(path).as_posix()
                data = fp.read_bytes()
            except OSError:
                continue
            h.update(rel.encode("utf-8"))
            h.update(data)
            files_list.append(rel)
    return h.hexdigest(), files_list


def _collect_text_sample(path: Path, max_bytes: int = 32768) -> str:
    """Collect text sample from key docs/config files for env var and metadata extraction."""
    chunks: List[str] = []
    total = 0
    if path.is_file():
        return path.read_text(encoding="utf-8", errors="ignore")[:max_bytes]
    for fn in ("SKILL.md", "README.md", "instructions.md", "plugin.json", "package.json"):
        fp = path / fn
        if fp.is_file():
            try:
                t = fp.read_text(encoding="utf-8", errors="ignore")[:8192]
                chunks.append(t)
                total += len(t)
                if total >= max_bytes:
                    break
            except OSError:
                pass
    return "\n".join(chunks)


def _read_json_safe(path: Path) -> Dict[str, Any]:
    try:
        return json.loads(path.read_text(encoding="utf-8", errors="ignore"))
    except Exception:
        return {}


def _make_component_record(
    *,
    name: str,
    comp_type: str,
    source_path: Path,
    source_home: str,
    description: str = "",
    version: str = "1.0.0",
    upstream_repo: str = "Local AGY Environment",
    dependencies: Optional[List[str]] = None,
    install_status: str = "installed",
    activation_status: str = "active",
    distribution_mode: str = "bundled",
    install_method: str = "Copy component directory via Better-WebDev installer",
    verification_method: str = "SHA-256 checksum & target directory presence check",
    license_name: Optional[str] = None,
    source_hint: str = "",
) -> Dict[str, Any]:
    sha256, files_list = compute_dir_sha256(source_path) if source_path.exists() else ("", [])
    sample = _collect_text_sample(source_path) if source_path.exists() else ""
    req_env = extract_required_env_vars(sample)
    lic = license_name or (detect_license(source_path) if source_path.is_dir() else "Unspecified")
    primary_cat, tags = classify_component(name, description, comp_type, source_hint)

    compat = {
        "antigravity": "native" if distribution_mode == "bundled" else "manual_required",
        "claude-code": "adapter_supported" if comp_type in ("skill", "rule", "mcp_server", "workflow", "agent", "hook") and distribution_mode == "bundled" else ("partial" if distribution_mode == "bundled" else "manual_required"),
        "codex": "adapter_supported" if comp_type in ("skill", "rule", "mcp_server", "workflow", "agent") and distribution_mode == "bundled" else ("partial" if distribution_mode == "bundled" else "manual_required"),
        "gemini-cli": "adapter_supported" if comp_type in ("skill", "rule", "mcp_server", "workflow", "agent") and distribution_mode == "bundled" else ("partial" if distribution_mode == "bundled" else "manual_required"),
        "cursor": "adapter_supported" if comp_type in ("skill", "rule", "mcp_server", "workflow", "agent") and distribution_mode == "bundled" else ("partial" if distribution_mode == "bundled" else "manual_required"),
        "windsurf": "adapter_supported" if comp_type in ("skill", "rule", "mcp_server", "workflow") and distribution_mode == "bundled" else ("partial" if distribution_mode == "bundled" else "manual_required"),
        "vscode": "adapter_supported" if comp_type in ("skill", "rule", "mcp_server") and distribution_mode == "bundled" else ("partial" if distribution_mode == "bundled" else "manual_required"),
        "generic": "adapter_supported" if distribution_mode == "bundled" else "manual_required",
    }

    return {
        "name": name,
        "type": comp_type,
        "primary_category": primary_cat,
        "tags": tags,
        "description": description or f"{comp_type} component '{name}'",
        "source_location": sanitize_paths(str(source_path), source_home=source_home),
        "_raw_source_path": str(source_path),
        "version": version,
        "upstream_repo": upstream_repo,
        "dependencies": dependencies or [],
        "install_status": install_status,
        "activation_status": activation_status,
        "distribution_mode": distribution_mode,
        "compatibility": compat,
        "license": lic,
        "supporting_files_count": len(files_list),
        "supporting_files": files_list[:50],
        "required_env_vars": req_env,
        "required_config": [],
        "install_method": install_method,
        "verification_method": verification_method,
        "sha256": sha256,
    }


def _scan_skills_tree(skills_root: Path, source_home: str, origin_label: str, entries: List[Dict[str, Any]], inaccessible: List[Dict[str, str]]) -> None:
    """Scan a skills directory, handling both direct skills and nested category containers."""
    try:
        items = sorted(skills_root.iterdir(), key=lambda p: p.name.lower())
    except OSError as exc:
        inaccessible.append({"path": sanitize_paths(str(skills_root), source_home), "reason": str(exc)})
        return

    for item in items:
        if not item.is_dir() or item.name in SKIP_DIRS:
            continue
        skill_md = item / "SKILL.md"
        if skill_md.is_file():
            fm = parse_frontmatter(skill_md)
            entries.append(
                _make_component_record(
                    name=fm.get("name") or item.name,
                    comp_type="skill",
                    source_path=item,
                    source_home=source_home,
                    description=fm.get("description", ""),
                    version=fm.get("version", "1.0.0"),
                    source_hint=origin_label,
                )
            )
        else:
            # Check if container folder (e.g. engineering/, in-progress/, misc/, productivity/, deprecated/)
            sub_skills = []
            try:
                for sub in sorted(item.iterdir(), key=lambda p: p.name.lower()):
                    if sub.is_dir() and (sub / "SKILL.md").is_file():
                        sub_skills.append(sub)
            except OSError as exc:
                inaccessible.append({"path": sanitize_paths(str(item), source_home), "reason": str(exc)})
                continue

            if sub_skills:
                for sub in sub_skills:
                    fm = parse_frontmatter(sub / "SKILL.md")
                    status = "inactive" if item.name in ("deprecated", "in-progress") else "active"
                    entries.append(
                        _make_component_record(
                            name=sub.name,
                            comp_type="skill",
                            source_path=sub,
                            source_home=source_home,
                            description=fm.get("description", ""),
                            version=fm.get("version", "1.0.0"),
                            activation_status=status,
                            source_hint=f"{origin_label}/{item.name}",
                        )
                    )
            else:
                # Non-skill folder (like deprecated/ with only README.md) -> supporting_resource
                entries.append(
                    _make_component_record(
                        name=f"skills-{item.name}-notes",
                        comp_type="supporting_resource",
                        source_path=item,
                        source_home=source_home,
                        description=f"Supporting directory '{item.name}' in {origin_label}",
                        activation_status="inactive",
                        source_hint=origin_label,
                    )
                )


def run_forensic_audit(agy_root: Optional[Path] = None) -> Dict[str, Any]:
    """Perform a read-only forensic audit of the AGY environment."""
    home = str(Path.home())
    root = agy_root or (Path.home() / ".gemini")

    raw_entries: List[Dict[str, Any]] = []
    inaccessible: List[Dict[str, str]] = []

    if not root.exists():
        raise FileNotFoundError(f"AGY root directory not found: {root}")

    # 1. config/skills (primary global skills)
    cfg_skills = root / "config" / "skills"
    if cfg_skills.exists():
        _scan_skills_tree(cfg_skills, home, "config/skills", raw_entries, inaccessible)

    # 2. top-level skills, antigravity/skills, antigravity-cli/skills
    for rel in ("skills", "antigravity/skills", "antigravity-cli/skills"):
        p = root / rel
        if p.exists():
            _scan_skills_tree(p, home, rel, raw_entries, inaccessible)

    # 3. builtin skills & plugins
    for rel in ("antigravity/builtin", "antigravity-cli/builtin", "antigravity-ide/builtin"):
        bp = root / rel
        if bp.exists():
            if (bp / "skills").exists():
                _scan_skills_tree(bp / "skills", home, f"{rel}/skills", raw_entries, inaccessible)
            if (bp / "plugins").exists():
                try:
                    for plug in sorted((bp / "plugins").iterdir()):
                        if plug.is_dir():
                            raw_entries.append(
                                _make_component_record(
                                    name=f"builtin-{plug.name}",
                                    comp_type="plugin",
                                    source_path=plug,
                                    source_home=home,
                                    description=f"Built-in AGY plugin '{plug.name}'",
                                    source_hint=rel,
                                )
                            )
                except OSError as exc:
                    inaccessible.append({"path": sanitize_paths(str(bp / "plugins"), home), "reason": str(exc)})

    # 4. config/plugins
    cfg_plugins = root / "config" / "plugins"
    if cfg_plugins.exists():
        try:
            for plug in sorted(cfg_plugins.iterdir()):
                if not plug.is_dir():
                    continue
                pjson = _read_json_safe(plug / "plugin.json") or _read_json_safe(plug / ".claude-plugin" / "plugin.json") or _read_json_safe(plug / "package.json")
                desc = pjson.get("description", f"AGY plugin '{plug.name}'")
                ver = str(pjson.get("version", "1.0.0"))
                repo = pjson.get("repository", "")
                if isinstance(repo, dict):
                    repo = repo.get("url", "")
                raw_entries.append(
                    _make_component_record(
                        name=plug.name,
                        comp_type="plugin",
                        source_path=plug,
                        source_home=home,
                        description=desc,
                        version=ver,
                        upstream_repo=repo or "Local AGY Plugin",
                        source_hint="config/plugins",
                    )
                )
        except OSError as exc:
            inaccessible.append({"path": sanitize_paths(str(cfg_plugins), home), "reason": str(exc)})

    # 5. config/rules
    cfg_rules = root / "config" / "rules"
    if cfg_rules.exists():
        try:
            for rf in sorted(cfg_rules.iterdir()):
                if rf.is_file():
                    fm = parse_frontmatter(rf)
                    raw_entries.append(
                        _make_component_record(
                            name=rf.stem,
                            comp_type="rule",
                            source_path=rf,
                            source_home=home,
                            description=fm.get("description", f"Global AGY rule '{rf.name}'"),
                            source_hint="config/rules",
                        )
                    )
        except OSError as exc:
            inaccessible.append({"path": sanitize_paths(str(cfg_rules), home), "reason": str(exc)})

    # 6. Global GEMINI.md
    gemini_md = root / "GEMINI.md"
    if gemini_md.is_file():
        fm = parse_frontmatter(gemini_md)
        raw_entries.append(
            _make_component_record(
                name="agy-global-instructions",
                comp_type="rule",
                source_path=gemini_md,
                source_home=home,
                description=fm.get("description", "Global GEMINI.md instructions for AGY"),
                source_hint="GEMINI.md",
            )
        )

    # 7. MCP servers (cached schemas in antigravity/mcp, antigravity-cli/mcp, antigravity-ide/mcp)
    for rel in ("antigravity-cli/mcp", "antigravity/mcp", "antigravity-ide/mcp"):
        mp = root / rel
        if mp.exists():
            try:
                for mdir in sorted(mp.iterdir()):
                    if mdir.is_dir():
                        tool_count = len([f for f in mdir.iterdir() if f.suffix == ".json"])
                        raw_entries.append(
                            _make_component_record(
                                name=mdir.name,
                                comp_type="mcp_server",
                                source_path=mdir,
                                source_home=home,
                                description=f"MCP server '{mdir.name}' ({tool_count} tool schemas cached)",
                                upstream_repo=f"MCP Server ({mdir.name})",
                                install_method="Register in agent MCP config (mcp_config.json / .mcp.json) and bundle schemas/instructions",
                                source_hint=rel,
                            )
                        )
            except OSError as exc:
                inaccessible.append({"path": sanitize_paths(str(mp), home), "reason": str(exc)})

    # 8. settings.json mcpServers (e.g. rust-anything)
    settings_file = root / "settings.json"
    if settings_file.is_file():
        sdata = _read_json_safe(settings_file)
        for srv_name, srv_cfg in sdata.get("mcpServers", {}).items():
            raw_entries.append({
                "name": srv_name,
                "type": "mcp_server",
                "primary_category": "Reverse Engineering" if "rust" in srv_name else "AI Agent Development",
                "tags": ["mcp_server", "AI Agent Development"],
                "description": f"MCP server '{srv_name}' configured in settings.json",
                "source_location": sanitize_paths(str(settings_file), home),
                "_raw_source_path": str(settings_file),
                "version": "1.0.0",
                "upstream_repo": "Local binary / settings.json",
                "dependencies": [sanitize_paths(str(srv_cfg.get("command", "")), home)],
                "install_status": "installed",
                "activation_status": "active",
                "distribution_mode": "upstream_reference",
                "compatibility": {
                    "antigravity": "manual_required",
                    "claude-code": "manual_required",
                    "codex": "manual_required",
                    "gemini-cli": "manual_required",
                    "cursor": "manual_required",
                    "windsurf": "manual_required",
                    "vscode": "manual_required",
                    "generic": "manual_required",
                },
                "license": "Unspecified",
                "supporting_files_count": 0,
                "supporting_files": [],
                "required_env_vars": [],
                "required_config": [{"command": sanitize_paths(str(srv_cfg.get("command", "")), home), "args": srv_cfg.get("args", [])}],
                "install_method": "Install binary locally and register in settings.json mcpServers",
                "verification_method": "Verify binary exists on target PATH",
                "sha256": hashlib.sha256(srv_name.encode()).hexdigest(),
            })

    # 9. CLI binaries (upstream_reference only — never redistribute executables)
    agy_ver_file = root / "bin" / "agy.version.json"
    if agy_ver_file.is_file():
        vdata = _read_json_safe(agy_ver_file)
        raw_entries.append({
            "name": "antigravity-cli-binary",
            "type": "tool",
            "primary_category": "AI Agent Development",
            "tags": ["tool", "AI Agent Development"],
            "description": "Google Antigravity CLI executable (agy.exe)",
            "source_location": sanitize_paths(str(root / "bin" / "agy.exe"), home),
            "_raw_source_path": str(root / "bin" / "agy.exe"),
            "version": str(vdata.get("version", "unknown")),
            "upstream_repo": str(vdata.get("releaseBaseUrl", "Google Antigravity Official Release")),
            "dependencies": [],
            "install_status": "installed",
            "activation_status": "active",
            "distribution_mode": "upstream_reference",
            "compatibility": {k: ("native" if k == "antigravity" else "unsupported") for k in ("antigravity", "claude-code", "codex", "gemini-cli", "cursor", "windsurf", "vscode", "generic")},
            "license": "Proprietary",
            "supporting_files_count": 0,
            "supporting_files": [],
            "required_env_vars": [],
            "required_config": [],
            "install_method": "Install official Google Antigravity CLI from upstream release",
            "verification_method": "agy --version",
            "sha256": str(vdata.get("sha512", ""))[:64] or hashlib.sha256(b"agy").hexdigest(),
        })

    # 10. Probe known protected/inaccessible AGY paths explicitly
    for protected_rel in ("config/references", "config/config.json", "config/mcp_config.json", "config/import_manifest.json", "config/node_modules"):
        pp = root / protected_rel
        try:
            if pp.is_dir():
                os.listdir(pp)
            elif pp.is_file():
                pp.read_bytes()
        except OSError as exc:
            inaccessible.append({
                "path": sanitize_paths(str(pp), home),
                "reason": str(exc),
            })

    # Deduplicate by (type, name, sha256) or (type, name) keeping canonical first occurrence
    unique_components: List[Dict[str, Any]] = []
    duplicates: List[Dict[str, Any]] = []
    seen_by_key: Dict[Tuple[str, str], Dict[str, Any]] = {}

    for entry in raw_entries:
        key = (entry["type"], entry["name"].lower())
        if key not in seen_by_key:
            seen_by_key[key] = entry
            unique_components.append(entry)
        else:
            existing = seen_by_key[key]
            duplicates.append({
                "name": entry["name"],
                "type": entry["type"],
                "duplicate_source": entry["source_location"],
                "canonical_source": existing["source_location"],
                "identical_content": entry["sha256"] == existing["sha256"],
                "sha256": entry["sha256"],
            })

    # Assign deterministic Unique Component IDs
    type_counters: Dict[str, int] = {}
    for comp in unique_components:
        t = comp["type"]
        type_counters[t] = type_counters.get(t, 0) + 1
        prefix = t.upper().replace("_", "-")
        comp["id"] = f"{prefix}-{type_counters[t]:04d}"

    active_count = sum(1 for c in unique_components if c["activation_status"] == "active")
    inactive_count = sum(1 for c in unique_components if c["activation_status"] != "active")
    backupable_count = sum(1 for c in unique_components if c["distribution_mode"] == "bundled")
    upstream_count = sum(1 for c in unique_components if c["distribution_mode"] == "upstream_reference")

    return {
        "schema_version": "2.0.0",
        "audited_at": datetime.now(timezone.utc).isoformat(),
        "source_root": sanitize_paths(str(root), home),
        "metrics": {
            "total_entries_found": len(raw_entries),
            "total_unique_components": len(unique_components),
            "total_duplicates": len(duplicates),
            "total_active": active_count,
            "total_installed_inactive": inactive_count,
            "total_backupable": backupable_count,
            "total_upstream_reference_only": upstream_count,
            "total_inaccessible_or_error": len(inaccessible),
        },
        "inaccessible_sources": inaccessible,
        "duplicates": duplicates,
        "components": unique_components,
    }
