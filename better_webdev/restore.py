"""Restore and integrity validation engine for Better-WebDev backup archives."""

from __future__ import annotations

import hashlib
import json
import zipfile
from pathlib import Path
from typing import Any, Dict

from .security import validate_safe_path


def verify_zip_checksum(zip_path: Path, sha_file: Path | None = None) -> bool:
    """Verify SHA-256 checksum of a backup zip archive."""
    sf = sha_file or Path(str(zip_path) + ".sha256")
    if not sf.is_file():
        return False
    expected = sf.read_text(encoding="utf-8").strip().split()[0].lower()
    h = hashlib.sha256()
    with zip_path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest().lower() == expected


def restore_from_archive(zip_path: Path, dest_dir: Path, verify_checksum: bool = True) -> Dict[str, Any]:
    """Safely extract a Better-WebDev backup archive into dest_dir with path-traversal protection."""
    if not zip_path.is_file():
        raise FileNotFoundError(f"Backup archive not found: {zip_path}")

    checksum_ok = True
    if verify_checksum:
        checksum_ok = verify_zip_checksum(zip_path)
        if not checksum_ok:
            raise ValueError(f"SHA-256 checksum verification failed for {zip_path}")

    dest_dir.mkdir(parents=True, exist_ok=True)
    extracted_count = 0
    with zipfile.ZipFile(zip_path, "r") as zf:
        for member in zf.infolist():
            target = validate_safe_path(dest_dir, dest_dir / member.filename)
            if member.is_dir():
                target.mkdir(parents=True, exist_ok=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                with zf.open(member, "r") as src, target.open("wb") as dst:
                    dst.write(src.read())
                extracted_count += 1

    manifest_path = dest_dir / "manifests" / "MANIFEST.json"
    manifest_valid = manifest_path.is_file()
    comp_count = 0
    if manifest_valid:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        comp_count = len(data.get("components", []))

    return {
        "archive": str(zip_path),
        "dest_dir": str(dest_dir),
        "checksum_verified": checksum_ok,
        "extracted_files": extracted_count,
        "manifest_present": manifest_valid,
        "manifest_components": comp_count,
    }
