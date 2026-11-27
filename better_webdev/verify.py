"""15-layer automated verification and anti-mismatch round-trip testing."""

from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Any, Dict, List

from .adapters import ADAPTERS, detect_platform, resolve_placeholders
from .audit import compute_dir_sha256
from .installer import install_ecosystem, load_manifest, rollback_install
from .restore import restore_from_archive, verify_zip_checksum
from .security import scan_text_for_secrets, validate_safe_path


def run_verification_suite(repo_root: Path, run_roundtrip: bool = True) -> Dict[str, Any]:
    """Execute all 15 verification layers and return structured evidence."""
    checks: List[Dict[str, Any]] = []
    manifest = load_manifest(repo_root)
    comps = manifest.get("components", [])
    summary = manifest.get("summary_counts", {})

    def record(num: int, name: str, passed: bool, details: str) -> None:
        checks.append({"layer": num, "name": name, "passed": passed, "details": details})

    # 1. Source Inventory Validation
    audit_file = repo_root / "audit" / "FORENSIC_AUDIT.json"
    audit_ok = audit_file.is_file()
    audit_data = json.loads(audit_file.read_text(encoding="utf-8")) if audit_ok else {}
    record(1, "Source Inventory Validation", audit_ok and len(comps) > 0, f"Audit present={audit_ok}, unique={len(comps)}")

    # 2. Manifest Validation
    req_keys = {"schema_version", "backup_version", "summary_counts", "components"}
    m_ok = req_keys.issubset(manifest.keys()) and all("id" in c and "name" in c and "type" in c for c in comps)
    record(2, "Manifest Validation", m_ok, f"Schema={manifest.get('schema_version')}, components={len(comps)}")

    # 3. Component Count Validation
    by_type_sum = sum(summary.get("by_type", {}).values())
    by_cat_sum = sum(summary.get("by_category", {}).values())
    count_ok = len(comps) == summary.get("total_unique_components") == by_type_sum == by_cat_sum
    record(3, "Component Count Validation", count_ok, f"manifest={len(comps)}, summary={summary.get('total_unique_components')}, by_type={by_type_sum}, by_cat={by_cat_sum}")

    # 4. Duplicate Detection Validation
    ids = [c["id"] for c in comps]
    type_names = [(c["type"], c["name"].lower()) for c in comps]
    dup_ok = len(ids) == len(set(ids)) and len(type_names) == len(set(type_names))
    record(4, "Duplicate Detection Validation", dup_ok, f"unique_ids={len(set(ids))}/{len(ids)}, dup_eliminated={len(manifest.get('duplicates_eliminated', []))}")

    # 5. Backup Completeness Validation
    bundled = [c for c in comps if c.get("distribution_mode") == "bundled"]
    missing_paths = [c["id"] for c in bundled if not c.get("canonical_path") or not (repo_root / c["canonical_path"]).exists()]
    record(5, "Backup Completeness Validation", len(missing_paths) == 0, f"bundled={len(bundled)}, missing={len(missing_paths)}")

    # 6. SHA-256 Integrity Validation
    sha_mismatches = []
    for c in bundled:
        cpath = repo_root / c["canonical_path"]
        actual_sha, _ = compute_dir_sha256(cpath)
        if actual_sha != c.get("sha256"):
            sha_mismatches.append(c["id"])
    zip_files = list((repo_root / "backups").glob("*.zip"))
    zip_ok = all(verify_zip_checksum(zf) for zf in zip_files) if zip_files else False
    record(6, "SHA-256 Integrity Validation", len(sha_mismatches) == 0 and zip_ok, f"component_mismatches={len(sha_mismatches)}, zip_verified={zip_ok}")

    # 7. Dependency Validation
    deps_ok = all(isinstance(c.get("dependencies", []), list) for c in comps)
    record(7, "Dependency Validation", deps_ok, "All component dependency lists well-formed")

    # 8. Category Index Validation
    cat_idx = json.loads((repo_root / "indexes" / "by_category.json").read_text(encoding="utf-8"))
    type_idx = json.loads((repo_root / "indexes" / "by_type.json").read_text(encoding="utf-8"))
    cat_ids = [cid for lst in cat_idx["categories"].values() for cid in lst]
    type_ids = [cid for lst in type_idx["types"].values() for cid in lst]
    idx_ok = set(cat_ids) == set(ids) and set(type_ids) == set(ids)
    record(8, "Category Index Validation", idx_ok, f"cat_indexed={len(cat_ids)}, type_indexed={len(type_ids)}, expected={len(ids)}")

    # 9. Agent Compatibility Validation
    expected_agents = set(ADAPTERS.keys())
    compat_ok = all(expected_agents.issubset(c.get("compatibility", {}).keys()) for c in comps)
    record(9, "Agent Compatibility Validation", compat_ok, f"adapters={len(expected_agents)}")

    # 10. Cross-Platform Path Validation
    plat = detect_platform()
    sample_adapted = resolve_placeholders("${AGENT_CONFIG_DIR}/skills/test", plat, Path("/tmp/test-agent"))
    traversal_blocked = False
    try:
        validate_safe_path(Path("/tmp/base"), Path("/tmp/base/../../etc/passwd"))
    except ValueError:
        traversal_blocked = True
    no_hardcoded_user = all("C:\\Users\\epann" not in c.get("source_location", "") for c in comps)
    record(10, "Cross-Platform Path Validation", ("/tmp/test-agent" in sample_adapted or "test-agent" in sample_adapted) and traversal_blocked and no_hardcoded_user, f"traversal_blocked={traversal_blocked}, sanitized_sources={no_hardcoded_user}")

    # 11-14. Round-trip Install, Restore, Idempotency, Rollback
    roundtrip_summary: Dict[str, Any] = {}
    if run_roundtrip:
        with tempfile.TemporaryDirectory(prefix="bw_verify_") as tmp:
            tmp_path = Path(tmp)
            restore_dir = tmp_path / "restored_pkg"
            target_dir = tmp_path / "fresh_agent_env"

            # 12. Restore Validation
            if zip_files:
                r_res = restore_from_archive(zip_files[0], restore_dir, verify_checksum=True)
                restore_ok = r_res["checksum_verified"] and r_res["manifest_components"] == len(comps)
                pkg_root = restore_dir
            else:
                restore_ok = False
                pkg_root = repo_root
            record(12, "Restore Validation", restore_ok, f"restored_components={r_res.get('manifest_components', 0) if zip_files else 0}")

            # Seed dummy pre-existing file to test backup + rollback
            (target_dir / "skills" / "pre-existing-user-skill").mkdir(parents=True, exist_ok=True)
            (target_dir / "skills" / "pre-existing-user-skill" / "SKILL.md").write_text("user-owned", encoding="utf-8")

            # 11. Installation Validation (full install into fresh isolated temp dir)
            inst1 = install_ecosystem(pkg_root, target_agent="antigravity", dest_dir=target_dir, install_all=True)
            expected_bundled = len(bundled)
            expected_manual = len(comps) - expected_bundled
            inst_ok = inst1["counts"]["installed"] == expected_bundled and inst1["counts"]["manual_required"] == expected_manual and inst1["counts"]["failed"] == 0
            record(11, "Installation Validation", inst_ok, f"installed={inst1['counts']['installed']}/{expected_bundled}, manual_required={inst1['counts']['manual_required']}, failed={inst1['counts']['failed']}")

            # 13. Idempotency Validation (re-run install on same target)
            inst2 = install_ecosystem(pkg_root, target_agent="antigravity", dest_dir=target_dir, install_all=True, skip_backup=True)
            idem_ok = inst2["counts"]["installed"] == expected_bundled and inst2["counts"]["failed"] == 0
            record(13, "Idempotency Validation", idem_ok, f"reinstalled={inst2['counts']['installed']}/{expected_bundled}, failed={inst2['counts']['failed']}")

            # 14. Rollback Validation
            snap_path = Path(inst1["pre_install_backup"]) if inst1.get("pre_install_backup") else None
            rb_ok = False
            if snap_path and snap_path.exists():
                rollback_install(target_dir, snap_path)
                rb_ok = (target_dir / "skills" / "pre-existing-user-skill" / "SKILL.md").is_file() and not (target_dir / "skills" / "karpathy-guidelines").exists()
            record(14, "Rollback Validation", rb_ok, f"snapshot_restored={rb_ok}")

            roundtrip_summary = {
                "source_unique": len(comps),
                "bundled_in_package": expected_bundled,
                "upstream_reference_only": expected_manual,
                "fresh_env_installed": inst1["counts"]["installed"],
                "fresh_env_manual_required": inst1["counts"]["manual_required"],
                "fresh_env_failed": inst1["counts"]["failed"],
            }
    else:
        for num, nm in [(11, "Installation Validation"), (12, "Restore Validation"), (13, "Idempotency Validation"), (14, "Rollback Validation")]:
            record(num, nm, False, "Skipped (run_roundtrip=False)")

    # 15. Secret Leakage Validation (scan canonical components + manifests)
    leaks: List[Dict[str, str]] = []
    for folder in ("components", "manifests", "indexes"):
        fp = repo_root / folder
        if not fp.exists():
            continue
        for root, _, files in os.walk(fp):
            for fn in files:
                p = Path(root) / fn
                if p.suffix.lower() in {".md", ".json", ".txt", ".yaml", ".yml", ".py", ".sh", ".ps1", ".js", ".ts"}:
                    try:
                        txt = p.read_text(encoding="utf-8")
                        hits = scan_text_for_secrets(txt, p.relative_to(repo_root).as_posix())
                        leaks.extend(hits)
                    except (OSError, UnicodeDecodeError):
                        pass
    record(15, "Secret Leakage Validation", len(leaks) == 0, f"leaks_found={len(leaks)}")

    all_passed = all(c["passed"] for c in checks)
    return {
        "all_passed": all_passed,
        "passed_count": sum(1 for c in checks if c["passed"]),
        "total_checks": len(checks),
        "checks": checks,
        "roundtrip_summary": roundtrip_summary,
    }
