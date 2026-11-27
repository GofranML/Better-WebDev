"""Unit and integration tests for Better-WebDev."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from better_webdev.adapters import detect_platform, get_adapter, resolve_placeholders
from better_webdev.categorizer import classify_component
from better_webdev.installer import install_ecosystem, load_manifest, select_components
from better_webdev.security import sanitize_paths, scan_text_for_secrets, validate_safe_path
from better_webdev.verify import run_verification_suite

REPO_ROOT = Path(__file__).resolve().parent.parent


class TestSecurityAndPortability(unittest.TestCase):
    def test_sanitize_paths_removes_user_home(self) -> None:
        raw = r"C:\Users\TestUser\.gemini\config\skills\demo"
        sanitized = sanitize_paths(raw, source_home=r"C:\Users\TestUser", source_user="TestUser")
        self.assertNotIn("TestUser", sanitized)
        self.assertIn("${AGENT_CONFIG_DIR}", sanitized)

    def test_resolve_placeholders_adapts_to_target(self) -> None:
        plat = detect_platform()
        resolved = resolve_placeholders("${AGENT_CONFIG_DIR}/skills/x", plat, Path("/custom/agent"))
        self.assertIn("custom/agent/skills/x", resolved.replace("\\", "/"))

    def test_path_traversal_blocked(self) -> None:
        base = Path(tempfile.gettempdir()) / "bw_base"
        with self.assertRaises(ValueError):
            validate_safe_path(base, base / ".." / "outside.txt")

    def test_secret_scanner_detects_tokens(self) -> None:
        hits = scan_text_for_secrets('API_KEY = "sk-1234567890abcdef1234567890"', "test.py")
        self.assertGreater(len(hits), 0)


class TestCategorizerAndAdapters(unittest.TestCase):
    def test_classify_component(self) -> None:
        cat, tags = classify_component("gsap-motion-specialist", "GSAP ScrollTrigger timelines", "skill")
        self.assertEqual(cat, "Animation & Motion")
        self.assertIn("skill", tags)

    def test_all_eight_adapters_registered(self) -> None:
        for agent_id in ("antigravity", "claude-code", "codex", "gemini-cli", "cursor", "windsurf", "vscode", "generic"):
            adapter = get_adapter(agent_id)
            self.assertEqual(adapter.agent_id, agent_id)


class TestEndToEndDistribution(unittest.TestCase):
    def test_select_modes_and_cross_agent_install(self) -> None:
        manifest = load_manifest(REPO_ROOT)
        self.assertGreater(len(manifest["components"]), 400)

        # Mode 2: by category
        fe = select_components(manifest, categories=["Frontend Development"])
        self.assertGreater(len(fe), 0)

        # Mode 3: by type
        mcps = select_components(manifest, types=["mcp_server"])
        self.assertGreaterEqual(len(mcps), 9)

        # Mode 4: individual component
        one = select_components(manifest, components=["karpathy-guidelines"])
        self.assertEqual(len(one), 1)

        # Cross-agent install into Cursor isolated temp dir (emits .mdc)
        with tempfile.TemporaryDirectory() as tmp:
            res = install_ecosystem(
                REPO_ROOT,
                target_agent="cursor",
                dest_dir=Path(tmp) / ".cursor",
                components=["karpathy-guidelines"],
            )
            self.assertEqual(res["counts"]["installed"], 1)
            self.assertTrue((Path(tmp) / ".cursor" / "skills" / "karpathy-guidelines" / "karpathy-guidelines.mdc").is_file())

    def test_15_layer_verification_suite(self) -> None:
        report = run_verification_suite(REPO_ROOT, run_roundtrip=True)
        self.assertTrue(report["all_passed"], f"Failed checks: {[c for c in report['checks'] if not c['passed']]}")


if __name__ == "__main__":
    unittest.main()
