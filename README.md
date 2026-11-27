<div align="center">

# Better-WebDev (v2.0.0)

### Universal AI Agent Ecosystem Backup & Distribution Platform

[![Version](https://img.shields.io/badge/version-2.0.0-2563eb.svg)](docs/CHANGELOG.md)
[![Python](https://img.shields.io/badge/python-3.8%2B%20(zero--deps)-3776ab.svg)](better_webdev/cli.py)
[![Components](https://img.shields.io/badge/unique%20components-451-16a34a.svg)](docs/COMPONENT_CATALOG.md)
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
- **Zero-Credential & Path-Safe:** Strips `.env`, tokens, and secrets; replaces host-specific paths with portable placeholders (`${HOME}`, `${USERPROFILE}`, `${AGENT_CONFIG_DIR}`); blocks path traversal.
- **15-Layer Verification & Round-Trip Proof:** Validates SHA-256 integrity, deduplication, restore, idempotency, rollback, and zero secret leakage.

---

## Live Ecosystem Metrics

> Auto-generated strictly from [`manifests/MANIFEST.json`](manifests/MANIFEST.json).

| Metric | Count |
|---|---|
| **Total Unique Components** | **451** |
| Bundled & Ready to Install | 449 |
| Upstream Reference Only | 2 |
| Duplicates Deduplicated | 42 |
| Skills | 424 |
| Plugins | 11 |
| MCP Servers | 10 |
| Rules & Instructions | 4 |
| Tools & Supporting Resources | 2 |

<details>
<summary><strong>Breakdown by Primary Category (11 categories)</strong></summary>

| Category | Count |
|---|---|
| UI/UX Design | 178 |
| AI Agent Development | 109 |
| Cybersecurity | 37 |
| Frontend Development | 33 |
| Reverse Engineering | 30 |
| SEO & Marketing | 30 |
| Graphics & 3D | 25 |
| Animation & Motion | 6 |
| Mobile Development | 1 |
| Software Engineering | 1 |
| Writing & Documentation | 1 |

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
.\install.ps1 -Target antigravity -All -DryRun
.\install.ps1 -Target antigravity -All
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
| [docs/COMPONENT_CATALOG.md](docs/COMPONENT_CATALOG.md) | Full inventory of all 451 unique components |
| [SKILLS_BY_CATEGORY.md](SKILLS_BY_CATEGORY.md) | All 424 skills organized by functional category |
| [docs/MCP_CATALOG.md](docs/MCP_CATALOG.md) | MCP servers & cached tool schemas |
| [docs/PLUGINS_CATALOG.md](docs/PLUGINS_CATALOG.md) | Bundled AGY plugins |
| [docs/TOOLS_CATALOG.md](docs/TOOLS_CATALOG.md) | Tools, rules, and supporting resources |
| [docs/INSTALL.md](docs/INSTALL.md) | Detailed installation modes & safeguards |
| [docs/BACKUP.md](docs/BACKUP.md) & [docs/RESTORE.md](docs/RESTORE.md) | Backup packaging & verified archive restore |
| [docs/AGENT_COMPATIBILITY.md](docs/AGENT_COMPATIBILITY.md) | Per-agent feature & adapter matrix |
| [docs/PLATFORM_COMPATIBILITY.md](docs/PLATFORM_COMPATIBILITY.md) | Windows, Linux, and macOS portability |
| [docs/SECURITY.md](docs/SECURITY.md) & [docs/LICENSES.md](docs/LICENSES.md) | Secret sanitization, path safety & licensing |
| [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) | Common issues & permission notes |
