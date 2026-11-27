"""Backup, canonical packaging, manifest generation, and distribution archive builder."""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

from . import __schema_version__, __version__
from .audit import SKIP_DIRS, compute_dir_sha256, run_forensic_audit
from .categorizer import TYPE_PLURALS
from .security import is_sensitive_filename, sanitize_paths, scan_text_for_secrets, validate_safe_path

TEXT_EXTENSIONS = {
    ".md", ".txt", ".json", ".yaml", ".yml", ".toml", ".sh", ".ps1",
    ".py", ".js", ".ts", ".mjs", ".cjs", ".mdc", ".css", ".html", ".svg",
}


def _copy_sanitized_tree(src: Path, dst: Path, source_home: str) -> List[Dict[str, str]]:
    """Copy a file or directory to dst, sanitizing home paths and skipping secrets/.git."""
    secret_alerts: List[Dict[str, str]] = []
    if dst.exists():
        shutil.rmtree(dst) if dst.is_dir() else dst.unlink()

    if src.is_file():
        dst.parent.mkdir(parents=True, exist_ok=True)
        _copy_single_file(src, dst, source_home, secret_alerts)
        return secret_alerts

    dst.mkdir(parents=True, exist_ok=True)
    for root, dirs, files in os.walk(src):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        rel_root = Path(root).relative_to(src)
        out_root = dst / rel_root
        out_root.mkdir(parents=True, exist_ok=True)
        for fn in sorted(files):
            if is_sensitive_filename(fn):
                continue
            sfile = Path(root) / fn
            dfile = out_root / fn
            _copy_single_file(sfile, dfile, source_home, secret_alerts)
    return secret_alerts


def _copy_single_file(src: Path, dst: Path, source_home: str, secret_alerts: List[Dict[str, str]]) -> None:
    if src.suffix.lower() in TEXT_EXTENSIONS:
        try:
            text = src.read_text(encoding="utf-8")
            sanitized = sanitize_paths(text, source_home=source_home)
            alerts = scan_text_for_secrets(sanitized, src.name)
            if alerts:
                secret_alerts.extend(alerts)
                # Redact matched secret values in-place before writing
                for line_idx, line in enumerate(sanitized.splitlines()):
                    if scan_text_for_secrets(line, src.name):
                        sanitized = sanitized.replace(line, f"# [REDACTED_POTENTIAL_SECRET line {line_idx + 1}]")
            dst.write_text(sanitized, encoding="utf-8")
            return
        except UnicodeDecodeError:
            pass
    shutil.copy2(src, dst)


def build_backup_and_manifest(
    repo_root: Path,
    agy_root: Optional[Path] = None,
    version: str = __version__,
    create_zip: bool = True,
) -> Dict[str, Any]:
    """Run forensic audit, populate canonical component storage, and emit MANIFEST.json."""
    audit_data = run_forensic_audit(agy_root=agy_root)
    source_home = str(Path.home())

    components_dir = repo_root / "components"
    manifests_dir = repo_root / "manifests"
    indexes_dir = repo_root / "indexes"
    audit_dir = repo_root / "audit"
    backups_dir = repo_root / "backups"

    for d in (components_dir, manifests_dir, indexes_dir, audit_dir, backups_dir):
        d.mkdir(parents=True, exist_ok=True)

    manifest_components: List[Dict[str, Any]] = []
    secret_findings: List[Dict[str, str]] = []

    for comp in audit_data["components"]:
        entry = {k: v for k, v in comp.items() if k != "_raw_source_path"}
        raw_src = Path(comp["_raw_source_path"])
        type_plural = TYPE_PLURALS.get(comp["type"], f"{comp['type']}s")
        safe_name = comp["name"].replace("/", "_").replace("\\", "_")
        rel_canonical = Path("components") / type_plural / safe_name
        dst_path = validate_safe_path(repo_root, repo_root / rel_canonical)

        if comp["distribution_mode"] == "bundled" and raw_src.exists():
            alerts = _copy_sanitized_tree(raw_src, dst_path, source_home)
            secret_findings.extend(alerts)
            canonical_sha, files_list = compute_dir_sha256(dst_path)
            entry["canonical_path"] = rel_canonical.as_posix()
            entry["sha256"] = canonical_sha
            entry["supporting_files_count"] = len(files_list)
            entry["supporting_files"] = files_list[:50]
        else:
            entry["canonical_path"] = None

        manifest_components.append(entry)

    # Build category & type indexes strictly from manifest_components
    by_category: Dict[str, List[str]] = {}
    by_type: Dict[str, List[str]] = {}
    for c in manifest_components:
        by_type.setdefault(c["type"], []).append(c["id"])
        by_category.setdefault(c["primary_category"], []).append(c["id"])

    summary_counts = {
        **audit_data["metrics"],
        "by_type": {k: len(v) for k, v in sorted(by_type.items())},
        "by_category": {k: len(v) for k, v in sorted(by_category.items())},
        "secrets_redacted_count": len(secret_findings),
    }

    manifest = {
        "schema_version": __schema_version__,
        "project": {
            "name": "Better-WebDev",
            "description": "Universal AI Agent Ecosystem Backup & Distribution System",
            "repository": "https://github.com/GofranML/Better-WebDev",
        },
        "backup_version": version,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source_environment": {
            "agent": "Google Antigravity (AGY)",
            "source_root": audit_data["source_root"],
        },
        "summary_counts": summary_counts,
        "inaccessible_sources": audit_data["inaccessible_sources"],
        "duplicates_eliminated": audit_data["duplicates"],
        "components": manifest_components,
    }

    manifest_path = manifests_dir / "MANIFEST.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")

    (indexes_dir / "by_category.json").write_text(
        json.dumps({"generated_at": manifest["generated_at"], "counts": summary_counts["by_category"], "categories": by_category}, indent=2),
        encoding="utf-8",
    )
    (indexes_dir / "by_type.json").write_text(
        json.dumps({"generated_at": manifest["generated_at"], "counts": summary_counts["by_type"], "types": by_type}, indent=2),
        encoding="utf-8",
    )
    (audit_dir / "FORENSIC_AUDIT.json").write_text(
        json.dumps(
            {
                "audited_at": audit_data["audited_at"],
                "metrics": audit_data["metrics"],
                "inaccessible_sources": audit_data["inaccessible_sources"],
                "duplicates": audit_data["duplicates"],
                "secret_findings_redacted": secret_findings,
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    zip_info: Dict[str, Any] = {}
    if create_zip:
        zip_path = backups_dir / f"better-webdev-v{version}.zip"
        with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for folder in ("better_webdev", "components", "manifests", "indexes", "audit"):
                fpath = repo_root / folder
                if not fpath.exists():
                    continue
                for root, dirs, files in os.walk(fpath):
                    dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
                    for fn in sorted(files):
                        fp = Path(root) / fn
                        zf.write(fp, fp.relative_to(repo_root).as_posix())
        h = hashlib.sha256()
        with zip_path.open("rb") as fh:
            for chunk in iter(lambda: fh.read(65536), b""):
                h.update(chunk)
        zip_sha = h.hexdigest()
        (backups_dir / f"better-webdev-v{version}.zip.sha256").write_text(f"{zip_sha}  {zip_path.name}\n", encoding="utf-8")
        zip_info = {"zip_path": str(zip_path), "zip_sha256": zip_sha, "zip_size_bytes": zip_path.stat().st_size}

    return {"manifest_path": str(manifest_path), "summary_counts": summary_counts, **zip_info}
