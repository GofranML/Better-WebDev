# Installation Guide (v2.0.0)

## Quickstart (One Command)

```bash
# Windows PowerShell
.\install.ps1 -Target antigravity -All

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
