# Backup & Packaging Guide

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
