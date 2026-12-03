# -*- coding: utf-8 -*-
"""Issue #251: documentation-only PRs must not run heavy platform packaging."""
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / ".github" / "workflows"


def text(name):
    return (WORKFLOWS / name).read_text("utf-8")


class DocsOnlyCiScopeTests(unittest.TestCase):
    def test_release_docs_do_not_reenable_heavy_workflows(self):
        for name in (
            "source-test-archive.yml",
            "build-windows-v8.70.yml",
            "build-win7-current.yml",
            "build-macos-v8.70.yml",
        ):
            source = text(name)
            self.assertNotIn(
                "- 'docs/releases/**'",
                source,
                "%s must not treat release notes/index as product inputs" % name,
            )

    def test_windows_required_check_accepts_all_docs_tree_as_docs_only(self):
        source = text("build-windows-v8.70.yml")
        self.assertIn("$isDocsTree = $file.StartsWith('docs/')", source)
        self.assertNotIn("-not $file.StartsWith('docs/releases/')", source)
        pr_block = source.split("  pull_request:", 1)[1].split("\npermissions:", 1)[0]
        self.assertNotIn("paths:", pr_block)
        self.assertIn("'docs/i18n/README.zh-CN.md'", source)

    def test_windows_heavy_steps_are_guarded_on_docs_only_pr(self):
        source = text("build-windows-v8.70.yml")
        for step in (
            "Set up Python 3.13 x64",
            "Run regression suite",
            "Build Windows portable application",
            "Build Windows installer",
            "Mandatory Microsoft Defender malware gate",
            "Upload Windows test executables",
        ):
            marker = "- name: " + step
            self.assertIn(marker, source)
            tail = source.split(marker, 1)[1].split("\n      - name:", 1)[0]
            self.assertIn("if: steps.scope.outputs.docs_only != 'true'", tail, step)

    def test_win7_and_macos_pr_paths_stay_product_sensitive(self):
        for name in ("build-win7-current.yml", "build-macos-v8.70.yml"):
            source = text(name)
            pr_block = source.split("  pull_request:", 1)[1].split("\npermissions:", 1)[0]
            self.assertNotIn("docs/", pr_block)
            self.assertIn("'.github/workflows/**'", pr_block)
            self.assertIn("'tests/**'", pr_block)

    def test_start_workflow_excludes_ordinary_and_release_docs(self):
        source = text("source-test-archive.yml")
        self.assertIn("- '!docs/**'", source)
        self.assertNotIn("- 'docs/releases/**'", source)


if __name__ == "__main__":
    unittest.main()
