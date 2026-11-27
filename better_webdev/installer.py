"""Universal Cross-Agent Installation Engine with safeguards, dry-run, and rollback."""

from __future__ import annotations

import json
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

from .adapters import detect_platform, get_adapter
from .security import validate_safe_path


def load_manifest(repo_root: Path) -> Dict[str, Any]:
    manifest_path = repo_root / "manifests" / "MANIFEST.json"
    if not manifest_path.is_file():
        raise FileNotFoundError(f"Manifest not found at {manifest_path}")
    return json.loads(manifest_path.read_text(encoding="utf-8"))


def select_components(
    manifest: Dict[str, Any],
    *,
    install_all: bool = False,
    categories: Optional[List[str]] = None,
    types: Optional[List[str]] = None,
    components: Optional[List[str]] = None,
) -> List[Dict[str, Any]]:
    """Filter manifest components according to installation mode."""
    all_comps = manifest.get("components", [])
    if install_all and not (categories or types or components):
        return list(all_comps)

    cat_set = {c.lower() for c in (categories or [])}
    type_set = {t.lower() for t in (types or [])}
    comp_set = {x.lower() for x in (components or [])}

    selected: List[Dict[str, Any]] = []
    seen_ids = set()
    for comp in all_comps:
        match = False
        if cat_set and (comp["primary_category"].lower() in cat_set or any(t.lower() in cat_set for t in comp.get("tags", []))):
            match = True
        if type_set and comp["type"].lower() in type_set:
            match = True
        if comp_set and (comp["id"].lower() in comp_set or comp["name"].lower() in comp_set):
            match = True
        if match and comp["id"] not in seen_ids:
            seen_ids.add(comp["id"])
            selected.append(comp)
    return selected


def _snapshot_existing(target_dir: Path, backup_root: Path) -> Optional[Path]:
    """Backup existing target configuration before modifying it."""
    if not target_dir.exists() or not any(target_dir.iterdir()):
        return None
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    snap = backup_root / f"pre-install-{stamp}"
    snap.mkdir(parents=True, exist_ok=True)
    for sub in ("skills", "rules", "commands", "plugins", "mcp"):
        sp = target_dir / sub
        if sp.exists():
            shutil.copytree(sp, snap / sub, dirs_exist_ok=True)
    return snap


def install_ecosystem(
    repo_root: Path,
    *,
    target_agent: str = "antigravity",
    dest_dir: Optional[Path] = None,
    install_all: bool = False,
    categories: Optional[List[str]] = None,
    types: Optional[List[str]] = None,
    components: Optional[List[str]] = None,
    dry_run: bool = False,
    skip_backup: bool = False,
) -> Dict[str, Any]:
    """Install selected components into target AI agent environment."""
    manifest = load_manifest(repo_root)
    plat = detect_platform()
    adapter = get_adapter(target_agent)
    target_config_dir = dest_dir or adapter.default_config_dir(plat)

    selected = select_components(
        manifest,
        install_all=install_all,
        categories=categories,
        types=types,
        components=components,
    )

    snapshot_path: Optional[Path] = None
    if not dry_run and not skip_backup:
        backup_root = target_config_dir.parent / ".better-webdev-backups"
        snapshot_path = _snapshot_existing(target_config_dir, backup_root)

    results: List[Dict[str, Any]] = []
    counts = {"installed": 0, "dry_run": 0, "manual_required": 0, "failed": 0}

    for comp in selected:
        res = adapter.install_component(comp, repo_root, target_config_dir, plat, dry_run=dry_run)
        results.append(res)
        st = res.get("status", "failed")
        counts[st] = counts.get(st, 0) + 1

    # Write installation receipt for verification & idempotency
    if not dry_run:
        target_config_dir.mkdir(parents=True, exist_ok=True)
        receipt_path = validate_safe_path(target_config_dir, target_config_dir / ".better-webdev-receipt.json")
        receipt = {
            "installed_at": datetime.now(timezone.utc).isoformat(),
            "backup_version": manifest.get("backup_version"),
            "target_agent": target_agent,
            "platform": plat.os_name,
            "target_config_dir": str(target_config_dir),
            "pre_install_backup": str(snapshot_path) if snapshot_path else None,
            "counts": counts,
            "components": results,
        }
        receipt_path.write_text(json.dumps(receipt, indent=2), encoding="utf-8")

    return {
        "target_agent": target_agent,
        "platform": plat.os_name,
        "target_config_dir": str(target_config_dir),
        "dry_run": dry_run,
        "pre_install_backup": str(snapshot_path) if snapshot_path else None,
        "selected_count": len(selected),
        "counts": counts,
        "results": results,
    }


def rollback_install(target_config_dir: Path, snapshot_dir: Path) -> Dict[str, Any]:
    """Restore target_config_dir from a pre-install snapshot."""
    if not snapshot_dir.is_dir():
        raise FileNotFoundError(f"Snapshot directory not found: {snapshot_dir}")
    restored = []
    for sub in ("skills", "rules", "commands", "plugins", "mcp"):
        sp = snapshot_dir / sub
        dp = target_config_dir / sub
        if dp.exists():
            shutil.rmtree(dp)
        if sp.exists():
            shutil.copytree(sp, dp)
            restored.append(sub)
    return {"restored_from": str(snapshot_dir), "restored_subdirs": restored}
