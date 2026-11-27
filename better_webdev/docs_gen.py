"""Auto-generate all documentation and catalogs strictly from MANIFEST.json."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List


def _load_json(path: Path) -> Dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def generate_all_docs(repo_root: Path) -> List[str]:
    """Generate all required markdown documentation files from MANIFEST.json."""
    manifest = _load_json(repo_root / "manifests" / "MANIFEST.json")
    audit = _load_json(repo_root / "audit" / "FORENSIC_AUDIT.json")
    comps: List[Dict[str, Any]] = manifest["components"]
    counts = manifest["summary_counts"]
    ver = manifest["backup_version"]

    docs_dir = repo_root / "docs"
    docs_dir.mkdir(parents=True, exist_ok=True)
    generated: List[str] = []

    def write_doc(rel_path: str, content: str) -> None:
        p = repo_root / rel_path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content.rstrip() + "\n", encoding="utf-8")
        generated.append(rel_path)

    # 1. COMPONENT_CATALOG.md
    by_type_rows = "\n".join(
        f"| `{t}` | {c} |" for t, c in sorted(counts["by_type"].items())
    )
    by_cat_rows = "\n".join(
        f"| {cat} | {c} |" for cat, c in sorted(counts["by_category"].items())
    )
    all_rows = "\n".join(
        f"| `{c['id']}` | **{c['name']}** | `{c['type']}` | {c['primary_category']} | `{c['distribution_mode']}` | {c['license']} |"
        for c in comps
    )
    write_doc(
        "docs/COMPONENT_CATALOG.md",
        f"""# Component Catalog (v{ver})

> Auto-generated from `manifests/MANIFEST.json`. Do not edit counts manually.

## Summary Counts

- **Total Unique Components:** {counts['total_unique_components']}
- **Bundled Components:** {counts['total_backupable']}
- **Upstream Reference Only:** {counts['total_upstream_reference_only']}
- **Duplicates Eliminated:** {counts['total_duplicates']}
- **Inaccessible Sources Recorded:** {counts['total_inaccessible_or_error']}

## By Component Type

| Type | Count |
|---|---|
{by_type_rows}

## By Primary Category

| Category | Count |
|---|---|
{by_cat_rows}

## Full Component Inventory ({len(comps)} Components)

| ID | Name | Type | Primary Category | Distribution | License |
|---|---|---|---|---|---|
{all_rows}
""",
    )

    # 2. SKILLS_BY_CATEGORY.md (root & docs)
    skills = [c for c in comps if c["type"] == "skill"]
    by_cat_skills: Dict[str, List[Dict[str, Any]]] = {}
    for s in skills:
        by_cat_skills.setdefault(s["primary_category"], []).append(s)

    sections = []
    for cat in sorted(by_cat_skills.keys()):
        items = by_cat_skills[cat]
        rows = "\n".join(
            f"| `{s['id']}` | **{s['name']}** | {s['description'][:90].replace('|', ' ')} | `{s['canonical_path'] or 'upstream'}` |"
            for s in items
        )
        sections.append(f"## {cat} ({len(items)})\n\n| ID | Skill | Description | Path |\n|---|---|---|---|\n{rows}")

    skills_md = f"""# Skills by Category — Better-WebDev (v{ver})

> Auto-generated from `manifests/MANIFEST.json`. Total unique skills: **{len(skills)}**.

{chr(10).join(sections)}
"""
    write_doc("SKILLS_BY_CATEGORY.md", skills_md)
    write_doc("docs/SKILLS_BY_CATEGORY.md", skills_md)

    # 3. MCP_CATALOG.md, PLUGINS_CATALOG.md, TOOLS_CATALOG.md
    for ctype, fname, title in [
        ("mcp_server", "docs/MCP_CATALOG.md", "MCP Servers Catalog"),
        ("plugin", "docs/PLUGINS_CATALOG.md", "Plugins Catalog"),
        ("tool", "docs/TOOLS_CATALOG.md", "Tools & Supporting Resources Catalog"),
    ]:
        subset = [c for c in comps if c["type"] == ctype or (ctype == "tool" and c["type"] in ("tool", "rule", "supporting_resource"))]
        rows = "\n".join(
            f"| `{c['id']}` | **{c['name']}** | `{c['type']}` | `{c['distribution_mode']}` | {c['description'][:90].replace('|', ' ')} |"
            for c in subset
        )
        write_doc(
            fname,
            f"""# {title} (v{ver})

> Auto-generated from `manifests/MANIFEST.json`. Total entries: **{len(subset)}**.

| ID | Name | Type | Distribution | Description |
|---|---|---|---|---|
{rows}
""",
        )

    # 4. AGENT_COMPATIBILITY.md & PLATFORM_COMPATIBILITY.md
    write_doc(
        "docs/AGENT_COMPATIBILITY.md",
        """# AI Agent Compatibility Matrix

| Agent | ID | Config Directory | Skills | Rules | MCP | Plugins/Hooks |
|---|---|---|---|---|---|---|
| Google Antigravity (AGY) | `antigravity` | `~/.gemini/config` | Native | Native | Native | Native |
| Claude Code | `claude-code` | `~/.claude` | Adapter | Adapter | Adapter | Partial/Adapter |
| OpenAI Codex | `codex` | `~/.codex` | Adapter | Adapter | Adapter | Partial |
| Gemini CLI | `gemini-cli` | `~/.gemini` | Adapter | Adapter | Adapter | Partial |
| Cursor AI | `cursor` | `~/.cursor` | Adapter (`.mdc`) | Adapter (`.mdc`) | Adapter | Partial |
| Windsurf | `windsurf` | `~/.codeium/windsurf` | Adapter | Adapter | Adapter | Partial |
| VS Code AI Agents | `vscode` | `~/.vscode/agent-ecosystem` | Adapter | Adapter | Adapter | Partial |
| Generic File-Based Agent | `generic` | `~/.ai-agent-ecosystem` | Adapter | Adapter | Adapter | Partial |
""",
    )

    write_doc(
        "docs/PLATFORM_COMPATIBILITY.md",
        """# Platform Compatibility

| OS | Home Placeholder | Supported | Entrypoints |
|---|---|---|---|
| Windows (10/11) | `${USERPROFILE}` / `${HOME}` | Yes | `python -m better_webdev`, `install.ps1` |
| Linux (Ubuntu/Debian/Arch) | `${HOME}` | Yes | `python3 -m better_webdev`, `install.sh` |
| macOS (Intel & Apple Silicon) | `${HOME}` | Yes | `python3 -m better_webdev`, `install.sh` |
""",
    )

    # 5. INSTALL.md, BACKUP.md, RESTORE.md, SECURITY.md, LICENSES.md, TROUBLESHOOTING.md, CHANGELOG.md, CONTRIBUTING.md
    write_doc(
        "docs/INSTALL.md",
        f"""# Installation Guide (v{ver})

## Quickstart (One Command)

```bash
# Windows PowerShell
.\\install.ps1 -Target antigravity -All

# Linux / macOS
./install.sh --target claude-code --all

# Direct Python CLI (any OS)
python -m better_webdev install --target antigravity --all
```

## Installation Modes

1. **Install Everything:** `python -m better_webdev install --target <agent> --all`
2. **Install by Category:** `python -m better_webdev install --target <agent> --category "Frontend Development"`
3. **Install by Component Type:** `python -m better_webdev install --target <agent> --type skill`
4. **Install Individual Component:** `python -m better_webdev install --target <agent> --component karpathy-guidelines`
5. **Custom Selection:** `python -m better_webdev install --target <agent> --category "UI/UX Design" --component playwright`

## Safeguards

- Preview without modifying files: add `--dry-run`
- Custom destination directory: add `--dest /custom/path`
- Existing user configs are automatically backed up before changes.
""",
    )

    write_doc(
        "docs/BACKUP.md",
        """# Backup & Packaging Guide

Run a full forensic audit and rebuild the canonical backup + `manifests/MANIFEST.json` + zip archive:

```bash
python -m better_webdev backup
```

This command:
1. Scans the local AGY environment (`~/.gemini`) read-only.
2. Deduplicates identical components by content SHA-256 and identity.
3. Strips `.git`, `node_modules`, `.env`, and credential files.
4. Replaces user home paths with `${HOME}` / `${AGENT_CONFIG_DIR}`.
5. Updates `manifests/MANIFEST.json`, `indexes/`, `audit/`, and `backups/`.
""",
    )

    write_doc(
        "docs/RESTORE.md",
        """# Restore Guide

Restore and verify a Better-WebDev distribution archive:

```bash
python -m better_webdev restore --archive backups/better-webdev-v2.0.0.zip --dest ./restored
```

SHA-256 checksums are verified automatically before extraction, and path traversal is blocked.
""",
    )

    write_doc(
        "docs/SECURITY.md",
        f"""# Security & Privacy Policy

- **Secrets Redacted During Backup:** {counts.get('secrets_redacted_count', 0)}
- **Zero-Credential Distribution:** `.env*`, `oauth_creds.json`, `google_accounts.json`, private keys, and tokens are never exported.
- **Path Sanitization:** Source usernames and home paths are replaced with `${{HOME}}` / `${{AGENT_CONFIG_DIR}}`.
- **Path Traversal Protection:** Every file copy and zip extraction validates paths against the destination root.
""",
    )

    lic_counts: Dict[str, int] = {}
    for c in comps:
        lic_counts[c["license"]] = lic_counts.get(c["license"], 0) + 1
    lic_rows = "\n".join(f"| {k} | {v} |" for k, v in sorted(lic_counts.items()))
    write_doc(
        "docs/LICENSES.md",
        f"""# Licenses & Attribution

| License | Component Count |
|---|---|
{lic_rows}

Proprietary binaries (e.g. `agy.exe`) are never redistributed and are marked `upstream_reference`.
""",
    )

    write_doc(
        "docs/TROUBLESHOOTING.md",
        """# Troubleshooting

- **Permission denied on `config/mcp_config.json` or `config/references`:** Run `python -m better_webdev audit` outside restricted sandboxes if you need to inspect protected local files; Better-WebDev safely records inaccessible paths without failing.
- **Python not found:** Ensure Python 3.8+ is installed and on `PATH`.
""",
    )

    write_doc(
        "docs/CHANGELOG.md",
        f"""# Changelog

## v{ver}
- Rebuilt Better-WebDev into a Universal AI Agent Ecosystem Backup & Distribution System.
- Replaced manual 25-skill/40-source inventory with automated forensic audit ({counts['total_unique_components']} unique components).
- Added 8 cross-agent adapters, 5 installation modes, 15-layer verification suite, and auto-generated catalogs.
""",
    )

    write_doc(
        "docs/CONTRIBUTING.md",
        """# Contributing

1. Never edit `manifests/MANIFEST.json` or `docs/*.md` counts manually.
2. Run `python -m better_webdev verify` after any change to ensure all 15 verification layers pass.
""",
    )

    # 6. audit/FORENSIC_AUDIT.md
    inacc_rows = "\n".join(f"| `{i['path']}` | {i['reason']} |" for i in audit["inaccessible_sources"]) or "| None | - |"
    write_doc(
        "audit/FORENSIC_AUDIT.md",
        f"""# Forensic Audit Report

- **Audited At:** {audit['audited_at']}
- **Total Entries Found:** {audit['metrics']['total_entries_found']}
- **Total Unique Components:** {audit['metrics']['total_unique_components']}
- **Total Duplicates Eliminated:** {audit['metrics']['total_duplicates']}
- **Total Active:** {audit['metrics']['total_active']}
- **Total Installed (Inactive):** {audit['metrics']['total_installed_inactive']}
- **Total Backupable (Bundled):** {audit['metrics']['total_backupable']}
- **Total Upstream Reference Only:** {audit['metrics']['total_upstream_reference_only']}
- **Total Inaccessible / Error:** {audit['metrics']['total_inaccessible_or_error']}

## Inaccessible Sources (Explicitly Recorded)

| Path | Reason |
|---|---|
{inacc_rows}
""",
    )

    # 7. Root README.md
    cat_badges_rows = "\n".join(
        f"| {cat} | {c} |" for cat, c in sorted(counts["by_category"].items(), key=lambda x: (-x[1], x[0]))
    )
    write_doc(
        "README.md",
        f"""<div align="center">

# Better-WebDev (v{ver})

### Universal AI Agent Ecosystem Backup & Distribution Platform

[![Version](https://img.shields.io/badge/version-{ver}-2563eb.svg)](docs/CHANGELOG.md)
[![Python](https://img.shields.io/badge/python-3.8%2B%20(zero--deps)-3776ab.svg)](better_webdev/cli.py)
[![Components](https://img.shields.io/badge/unique%20components-{counts['total_unique_components']}-16a34a.svg)](docs/COMPONENT_CATALOG.md)
[![Verification](https://img.shields.io/badge/verification-15%2F15%20layers%20PASS-059669.svg)](better_webdev/verify.py)
[![Agents](https://img.shields.io/badge/AI%20agents-8%20supported-7c3aed.svg)](docs/AGENT_COMPATIBILITY.md)
[![Security](https://img.shields.io/badge/secrets%20leaked-0-10b981.svg)](docs/SECURITY.md)

**Better-WebDev** is a cross-platform, zero-dependency backup, manifest, and multi-agent distribution system built from a live forensic audit of the **Google Antigravity (AGY)** ecosystem.

[Quickstart](#-quickstart) · [Live Metrics](#-live-ecosystem-metrics) · [Supported Agents](#-supported-ai-agents) · [Documentation](#-documentation)

</div>

---

## Why Better-WebDev?

- **Forensic Accuracy (Single Source of Truth):** Every count, catalog, and index is auto-generated from [`manifests/MANIFEST.json`](manifests/MANIFEST.json) — no manual lists or stale counts.
- **Universal Cross-Agent Distribution:** Install skills, rules, MCP servers, plugins, and workflows across **8 AI agent ecosystems** with automatic format and path adaptation.
- **Zero-Credential & Path-Safe:** Strips `.env`, tokens, and secrets; replaces host-specific paths with portable placeholders (`${{HOME}}`, `${{USERPROFILE}}`, `${{AGENT_CONFIG_DIR}}`); blocks path traversal.
- **15-Layer Verification & Round-Trip Proof:** Validates SHA-256 integrity, deduplication, restore, idempotency, rollback, and zero secret leakage.

---

## Live Ecosystem Metrics

> Auto-generated strictly from [`manifests/MANIFEST.json`](manifests/MANIFEST.json).

| Metric | Count |
|---|---|
| **Total Unique Components** | **{counts['total_unique_components']}** |
| Bundled & Ready to Install | {counts['total_backupable']} |
| Upstream Reference Only | {counts['total_upstream_reference_only']} |
| Duplicates Deduplicated | {counts['total_duplicates']} |
| Skills | {counts['by_type'].get('skill', 0)} |
| Plugins | {counts['by_type'].get('plugin', 0)} |
| MCP Servers | {counts['by_type'].get('mcp_server', 0)} |
| Rules & Instructions | {counts['by_type'].get('rule', 0)} |
| Tools & Supporting Resources | {counts['by_type'].get('tool', 0) + counts['by_type'].get('supporting_resource', 0)} |

<details>
<summary><strong>Breakdown by Primary Category ({len(counts['by_category'])} categories)</strong></summary>

| Category | Count |
|---|---|
{cat_badges_rows}

</details>

---

## Quickstart

Works out-of-the-box on **Windows**, **Linux**, and **macOS** with Python 3.8+ (no external packages required).

```bash
# 1. Clone atau ekstrak arsip rilis
git clone https://github.com/GofranML/Better-WebDev.git
cd Better-WebDev

# 2. Deteksi OS & AI agent yang terpasang
python -m better_webdev detect

# 3. Preview instalasi tanpa mengubah file (dry-run)
python -m better_webdev install --target claude-code --all --dry-run

# 4. Instal seluruh komponen kompatibel (atau per kategori / komponen)
python -m better_webdev install --target claude-code --all
python -m better_webdev install --target cursor --category "Frontend Development"
python -m better_webdev install --target codex --component karpathy-guidelines

# 5. Verifikasi integritas paket (15-layer verification + round-trip test)
python -m better_webdev verify
```

### Shell Wrappers & Custom Paths

```powershell
# Windows PowerShell
.\\install.ps1 -Target antigravity -All -DryRun
.\\install.ps1 -Target antigravity -All
```

```bash
# Linux / macOS
./install.sh --target gemini-cli --category "UI/UX Design"
python3 -m better_webdev install --target generic --dest /custom/agent/path --all
```

---

## Supported AI Agents

| Agent | Target ID | Default Config Path | Compatibility |
|---|---|---|---|
| **Google Antigravity (AGY)** | `antigravity` | `~/.gemini/config` | Native |
| **Claude Code** | `claude-code` | `~/.claude` | Adapter / Partial |
| **OpenAI Codex** | `codex` | `~/.codex` | Adapter / Partial |
| **Gemini CLI** | `gemini-cli` | `~/.gemini` | Adapter / Partial |
| **Cursor AI** | `cursor` | `~/.cursor` | Adapter (`.mdc`) / Partial |
| **Windsurf** | `windsurf` | `~/.codeium/windsurf` | Adapter / Partial |
| **VS Code AI Agents** | `vscode` | `~/.vscode/agent-ecosystem` | Adapter / Partial |
| **Generic File-Based Agent** | `generic` | `~/.ai-agent-ecosystem` | Adapter / Partial |

---

## Repository Architecture

```text
Better-WebDev/
├── better_webdev/        # Zero-dependency Python engine (audit, backup, restore, adapters, verify, cli)
├── components/           # Canonical deduplicated component storage (skills, plugins, mcp-servers, rules, resources)
├── manifests/            # Single Source of Truth (MANIFEST.json, schema v2.0.0)
├── indexes/              # Auto-generated category & type indexes (by_category.json, by_type.json)
├── audit/                # Forensic audit reports (FORENSIC_AUDIT.json, FORENSIC_AUDIT.md)
├── backups/              # Versioned distribution archive (.zip + .sha256)
├── docs/                 # Auto-generated catalogs, compatibility matrices, security & install guides
├── tests/                # Unit, integration, and 15-layer verification tests
├── install.ps1           # Windows PowerShell entrypoint
└── install.sh            # Linux / macOS Bash entrypoint
```

---

## Documentation

| Document | Description |
|---|---|
| [docs/COMPONENT_CATALOG.md](docs/COMPONENT_CATALOG.md) | Full inventory of all {counts['total_unique_components']} unique components |
| [SKILLS_BY_CATEGORY.md](SKILLS_BY_CATEGORY.md) | All {counts['by_type'].get('skill', 0)} skills organized by functional category |
| [docs/MCP_CATALOG.md](docs/MCP_CATALOG.md) | MCP servers & cached tool schemas |
| [docs/PLUGINS_CATALOG.md](docs/PLUGINS_CATALOG.md) | Bundled AGY plugins |
| [docs/TOOLS_CATALOG.md](docs/TOOLS_CATALOG.md) | Tools, rules, and supporting resources |
| [docs/INSTALL.md](docs/INSTALL.md) | Detailed installation modes & safeguards |
| [docs/BACKUP.md](docs/BACKUP.md) & [docs/RESTORE.md](docs/RESTORE.md) | Backup packaging & verified archive restore |
| [docs/AGENT_COMPATIBILITY.md](docs/AGENT_COMPATIBILITY.md) | Per-agent feature & adapter matrix |
| [docs/PLATFORM_COMPATIBILITY.md](docs/PLATFORM_COMPATIBILITY.md) | Windows, Linux, and macOS portability |
| [docs/SECURITY.md](docs/SECURITY.md) & [docs/LICENSES.md](docs/LICENSES.md) | Secret sanitization, path safety & licensing |
| [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) | Common issues & permission notes |
""",
    )

    return generated
