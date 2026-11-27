# Restore Guide

Restore and verify a Better-WebDev distribution archive:

```bash
python -m better_webdev restore --archive backups/better-webdev-v2.0.0.zip --dest ./restored
```

SHA-256 checksums are verified automatically before extraction, and path traversal is blocked.
