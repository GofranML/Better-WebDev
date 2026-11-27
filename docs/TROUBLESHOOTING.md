# Troubleshooting

- **Permission denied on `config/mcp_config.json` or `config/references`:** Run `python -m better_webdev audit` outside restricted sandboxes if you need to inspect protected local files; Better-WebDev safely records inaccessible paths without failing.
- **Python not found:** Ensure Python 3.8+ is installed and on `PATH`.
