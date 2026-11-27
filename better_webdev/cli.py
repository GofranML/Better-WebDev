"""Unified CLI entrypoint for Better-WebDev."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import List, Optional

from .adapters import detect_available_agents, detect_platform
from .audit import run_forensic_audit
from .backup import build_backup_and_manifest
from .docs_gen import generate_all_docs
from .installer import install_ecosystem
from .restore import restore_from_archive
from .verify import run_verification_suite


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(prog="better_webdev", description="Universal AI Agent Ecosystem Backup & Distribution System")
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parent.parent, help="Repository root path")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_audit = sub.add_parser("audit", help="Run read-only forensic audit of AGY environment")
    p_audit.add_argument("--agy-root", type=Path, default=None)

    p_backup = sub.add_parser("backup", help="Audit, package components, and generate MANIFEST.json + zip")
    p_backup.add_argument("--agy-root", type=Path, default=None)
    p_backup.add_argument("--no-zip", action="store_true")

    sub.add_parser("catalog", help="Regenerate all catalogs and documentation from MANIFEST.json")

    p_inst = sub.add_parser("install", help="Install components into target AI agent")
    p_inst.add_argument("--target", default="antigravity", help="Target AI agent (antigravity, claude-code, codex, gemini-cli, cursor, windsurf, vscode, generic)")
    p_inst.add_argument("--dest", type=Path, default=None, help="Custom installation destination directory")
    p_inst.add_argument("--all", action="store_true", help="Install all compatible components")
    p_inst.add_argument("--category", action="append", default=[], help="Install by category (repeatable)")
    p_inst.add_argument("--type", action="append", default=[], help="Install by component type (repeatable)")
    p_inst.add_argument("--component", action="append", default=[], help="Install specific component ID or name (repeatable)")
    p_inst.add_argument("--dry-run", action="store_true", help="Preview installation without writing files")

    p_rest = sub.add_parser("restore", help="Restore and verify a backup archive")
    p_rest.add_argument("--archive", type=Path, required=True)
    p_rest.add_argument("--dest", type=Path, required=True)

    p_ver = sub.add_parser("verify", help="Run 15-layer verification suite")
    p_ver.add_argument("--no-roundtrip", action="store_true")

    sub.add_parser("detect", help="Detect current OS and installed AI agents")

    args = parser.parse_args(argv)
    repo = args.repo.resolve()

    if args.cmd == "detect":
        plat = detect_platform()
        print(json.dumps({"os": plat.os_name, "arch": plat.arch, "home": str(plat.home_dir), "detected_agents": detect_available_agents(plat)}, indent=2))
        return 0

    if args.cmd == "audit":
        res = run_forensic_audit(agy_root=args.agy_root)
        print(json.dumps(res["metrics"], indent=2))
        return 0

    if args.cmd == "backup":
        res = build_backup_and_manifest(repo, agy_root=args.agy_root, create_zip=not args.no_zip)
        docs = generate_all_docs(repo)
        res["generated_docs"] = len(docs)
        print(json.dumps(res, indent=2))
        return 0

    if args.cmd == "catalog":
        docs = generate_all_docs(repo)
        print(json.dumps({"generated_docs": docs}, indent=2))
        return 0

    if args.cmd == "install":
        res = install_ecosystem(
            repo,
            target_agent=args.target,
            dest_dir=args.dest,
            install_all=args.all,
            categories=args.category,
            types=args.type,
            components=args.component,
            dry_run=args.dry_run,
        )
        print(json.dumps({k: v for k, v in res.items() if k != "results"}, indent=2))
        return 0 if res["counts"]["failed"] == 0 else 1

    if args.cmd == "restore":
        res = restore_from_archive(args.archive, args.dest)
        print(json.dumps(res, indent=2))
        return 0

    if args.cmd == "verify":
        res = run_verification_suite(repo, run_roundtrip=not args.no_roundtrip)
        print(json.dumps(res, indent=2))
        return 0 if res["all_passed"] else 1

    return 1
