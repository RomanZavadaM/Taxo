# -*- coding: utf-8 -*-
"""Stable 10.29-r1 release-asset naming maintenance guard."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = (ROOT / ".github" / "workflows" / "publish-current.yml").read_text("utf-8")
README = (ROOT / "README.md").read_text("utf-8")


class StableAssetNamingMaintenanceTests(unittest.TestCase):
    def test_product_version_is_not_bumped_for_release_maintenance(self):
        self.assertEqual((ROOT / "VERSION.txt").read_text("utf-8"), "Version: 10.29-r1\n")
        self.assertEqual((ROOT / ".release" / "stable-current").read_text("utf-8"), "10.29-r1\n")
        self.assertEqual((ROOT / ".release" / "full-current").read_text("utf-8"), "10.29-r1\n")

    def test_stable_promotion_renames_candidate_assets_without_rebuild(self):
        self.assertIn('candidate_assets=(', WORKFLOW)
        self.assertIn('stable_assets=(', WORKFLOW)
        self.assertIn('--method PATCH "repos/${GITHUB_REPOSITORY}/releases/assets/${old_id}"', WORKFLOW)
        self.assertIn(
            "test \"$(jq -r '.id' <<< \"${response}\")\" = \"${old_id}\"",
            WORKFLOW,
        )
        self.assertIn(
            "test \"$(jq -r '.digest // empty' <<< \"${response}\")\" = \"${old_digest}\"",
            WORKFLOW,
        )
        self.assertIn('contains("_candidate_")', WORKFLOW)

    def test_stable_checksum_manifest_is_regenerated_for_clean_names(self):
        self.assertIn('expected="release-maintenance/${checksum}"', WORKFLOW)
        self.assertIn('printf \'%s  %s\\n\' "${digest#sha256:}" "${name}"', WORKFLOW)
        self.assertIn('gh release upload "${tag}" "${expected}"', WORKFLOW)

    def test_current_stable_download_links_are_clean(self):
        self.assertNotIn("Taxo_v10_29_candidate_r1_", README)
        for name in (
            "Taxo_v10_29_r1_Setup_Windows_x64.exe",
            "Taxo_v10_29_r1_Windows_x64_Portable.zip",
            "Taxo_v10_29_r1_Setup_Windows7_x64.exe",
            "Taxo_v10_29_r1_Windows7_x64_Portable.zip",
            "Taxo_v10_29_r1_macOS_arm64_Portable.zip",
            "Taxo_v10_29_r1_macOS_x86_64_Portable.zip",
            "Taxo_v10_29_r1_START.zip",
        ):
            self.assertIn(name, README)


if __name__ == "__main__":
    unittest.main()
