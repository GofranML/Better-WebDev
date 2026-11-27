"""Security, secret detection, path sanitization, and license classification."""

from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Dict, List, Tuple

SECRET_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    ("OpenAI/Anthropic/Stripe Key", re.compile(r"\b(sk-[A-Za-z0-9_-]{20,}|sk-ant-[A-Za-z0-9_-]{20,})\b")),
    ("GitHub Token", re.compile(r"\b(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|gho_[A-Za-z0-9]{20,})\b")),
    ("Google API Key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("AWS Access Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Private Key Block", re.compile(r"-----BEGIN (RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY-----")),
    ("Bearer/JWT Token", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b")),
    ("Generic Secret Assignment", re.compile(r"(?i)(api_key|apikey|secret_key|access_token|auth_token|password|passwd|client_secret)\s*[:=]\s*['\"](?!<|\$\{|YOUR_|EXAMPLE|PLACEHOLDER)[A-Za-z0-9_/+=-]{12,}['\"]")),
]

SENSITIVE_FILENAMES = {
    ".env",
    ".env.local",
    ".env.production",
    ".env.development",
    "oauth_creds.json",
    "google_accounts.json",
    "credentials.json",
    "id_rsa",
    "id_ed25519",
    ".npmrc",
    ".pypirc",
}

ENV_VAR_PATTERN = re.compile(r"\$\{([A-Z][A-Z0-9_]{2,})\}|\b([A-Z][A-Z0-9_]{2,}(?:_KEY|_TOKEN|_SECRET|_PASSWORD|_URI|_URL))\b")

LICENSE_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    ("MIT", re.compile(r"(?i)\bMIT License\b|Permission is hereby granted, free of charge")),
    ("Apache-2.0", re.compile(r"(?i)\bApache License\b.*2\.0")),
    ("BSD-3-Clause", re.compile(r"(?i)Redistribution and use in source and binary forms.*neither the name")),
    ("BSD-2-Clause", re.compile(r"(?i)Redistribution and use in source and binary forms")),
    ("ISC", re.compile(r"(?i)\bISC License\b|Permission to use, copy, modify, and/or distribute this software")),
    ("GPL-3.0", re.compile(r"(?i)GNU GENERAL PUBLIC LICENSE.*Version 3")),
    ("CC-BY-4.0", re.compile(r"(?i)Creative Commons Attribution 4\.0")),
    ("Proprietary/Unlicensed", re.compile(r"(?i)All rights reserved|UNLICENSED|Proprietary")),
]


def is_sensitive_filename(filename: str) -> bool:
    """Return True if filename is known to store credentials or secrets."""
    lower = filename.lower()
    if lower in SENSITIVE_FILENAMES:
        return True
    if lower.startswith(".env.") and lower != ".env.example":
        return True
    if lower.endswith((".pem", ".key", ".p12", ".pfx")):
        return True
    return False


def sanitize_paths(text: str, source_home: str | None = None, source_user: str | None = None) -> str:
    """Replace source machine home/user paths with portable placeholders."""
    if not text:
        return text
    home = source_home or str(Path.home())
    user = source_user or Path(home).name

    # Normalize both backslash and forward slash variants of home
    home_fwd = home.replace("\\", "/")
    home_esc = home.replace("\\", "\\\\")

    result = text
    for variant in (home_esc, home, home_fwd):
        if variant:
            result = result.replace(variant + "\\.gemini\\config", "${AGENT_CONFIG_DIR}")
            result = result.replace(variant + "/.gemini/config", "${AGENT_CONFIG_DIR}")
            result = result.replace(variant + "\\\\.gemini\\\\config", "${AGENT_CONFIG_DIR}")
            result = result.replace(variant, "${HOME}")

    if user and len(user) >= 3:
        result = re.sub(rf"C:\\\\?Users\\\\?{re.escape(user)}", "${USERPROFILE}", result, flags=re.IGNORECASE)
        result = re.sub(rf"/Users/{re.escape(user)}", "${HOME}", result)
        result = re.sub(rf"/home/{re.escape(user)}", "${HOME}", result)

    return result


def scan_text_for_secrets(text: str, rel_path: str = "") -> List[Dict[str, str]]:
    """Scan text for potential leaked secrets or credentials."""
    findings: List[Dict[str, str]] = []
    for label, pattern in SECRET_PATTERNS:
        for match in pattern.finditer(text):
            findings.append({
                "type": label,
                "file": rel_path,
                "snippet": match.group(0)[:12] + "***REDACTED***",
            })
    return findings


def extract_required_env_vars(text: str) -> List[str]:
    """Extract documented environment variable names without values."""
    found = set()
    for m in ENV_VAR_PATTERN.finditer(text):
        var = m.group(1) or m.group(2)
        if var and var not in {"HOME", "USERPROFILE", "AGENT_CONFIG_DIR", "PATH", "PWD", "SHELL"}:
            found.add(var)
    return sorted(found)


def detect_license(directory: Path) -> str:
    """Detect license from LICENSE file or package.json/pyproject.toml in directory."""
    for fname in ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING"):
        fp = directory / fname
        if fp.is_file():
            try:
                content = fp.read_text(encoding="utf-8", errors="ignore")[:4000]
                for lic_name, pat in LICENSE_PATTERNS:
                    if pat.search(content):
                        return lic_name
                return "Custom/See LICENSE"
            except OSError:
                pass
    pkg = directory / "package.json"
    if pkg.is_file():
        try:
            import json
            data = json.loads(pkg.read_text(encoding="utf-8", errors="ignore"))
            if isinstance(data.get("license"), str) and data["license"].strip():
                return data["license"].strip()
        except Exception:
            pass
    return "Unspecified"


def validate_safe_path(base_dir: Path, target_path: Path) -> Path:
    """Ensure target_path resolves strictly inside base_dir (prevents path traversal)."""
    base_resolved = base_dir.resolve()
    target_resolved = target_path.resolve()
    try:
        target_resolved.relative_to(base_resolved)
    except ValueError as exc:
        raise ValueError(f"Path traversal detected: {target_path} escapes {base_dir}") from exc
    return target_resolved
