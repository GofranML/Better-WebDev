# Security & Privacy Policy

- **Secrets Redacted During Backup:** 40
- **Zero-Credential Distribution:** `.env*`, `oauth_creds.json`, `google_accounts.json`, private keys, and tokens are never exported.
- **Path Sanitization:** Source usernames and home paths are replaced with `${HOME}` / `${AGENT_CONFIG_DIR}`.
- **Path Traversal Protection:** Every file copy and zip extraction validates paths against the destination root.
