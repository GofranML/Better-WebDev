---
name: pomerado
description: Turn any website into a deterministic, reusable API or MCP tool in minutes using Pomerado integration minting harness.
---

# Pomerado: Web-to-API & MCP Integration Minting

Pomerado is an open-source tool (YC F26) designed to turn any website—including pages behind authentication and 2FA—into reusable, deterministic API / Model Context Protocol (MCP) tools.

Instead of running slow and expensive general-purpose browser agents for recurring tasks, Pomerado explores a website once, records the workflow, and generates clean, reusable TypeScript/JavaScript source code that AI assistants and scripts can call directly.

---

## 1. Prerequisites & Environment

- **Node.js**: Node 18+ or Node 24 (recommended: Node 24.21+)
- **Chromium**: Run once to pre-download browser binaries:
  ```bash
  npx -y -p pomerado playwright install chromium
  ```
- **OpenAI API Key**: Required **only during the initial minting/generation phase**:
  ```bash
  set OPENAI_API_KEY=your-api-key       # Windows CMD
# [REDACTED_POTENTIAL_SECRET line 24]
  ```
  *(Note: Generated integrations run deterministically without calling LLMs or incurring API costs).*

---

## 2. Configuration & Integration Directory

- **Integrations Root**: `${HOME}\pomerado-integrations`
- **MCP Server Stdio Definition**:
  - Command: `npx`
  - Args: `["-y", "-p", "pomerado", "pomerado-mcp", "mint", "--root", "${HOME}\\pomerado-integrations"]`

---

## 3. How to Mint a New Website Tool

When a user wants to automate a website or turn a website into a tool:

1. **Describe the Task**:
   Formulate a prompt describing the target site and the action, for example:
   > *"Use Pomerado to create an integration named `github_trending` that fetches today's trending repositories from `https://github.com/trending`. Keep it read-only."*

2. **Run Pomerado**:
   Pomerado launches Chromium, explores the page, handles forms/logins if needed, and writes the integration code into:
   ```text
   ${HOME}\pomerado-integrations/<tool_name>/
   ├── src/                  # Deterministic operation modules
   ├── pomerado.json         # Entrypoint, input/output schemas
   ├── auth-fill.json        # Recorded authentication screens
   ├── deployment.json       # Tool metadata and permissions
   ├── mcp.mjs               # Standalone MCP launcher
   └── README.md             # Integration documentation & usage
   ```

3. **Register Generated Integration**:
   To add the generated tool directly as an MCP server to Claude Code or Antigravity, follow the instructions in the integration's generated `README.md` (or run `mcp.mjs`).
