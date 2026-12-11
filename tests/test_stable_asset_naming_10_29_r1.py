# -*- coding: utf-8 -*-
"""Current Stable release-asset naming maintenance guard."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = (ROOT / ".github" / "workflows" / "publish-current.yml").read_text("utf-8")
README = (ROOT / "README.md").read_text("utf-8")


class StableAssetNamingMaintenanceTests(unittest.TestCase):
    def test_stable_and_full_markers_match_current_r8(self):
        self.assertEqual((ROOT / ".release" / "stable-current").read_text("utf-8"), "10.29-r8\n")
        self.assertEqual((ROOT / ".release" / "full-current").read_text("utf-8"), "10.29-r8\n")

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

    def test_stable_portables_normalize_internal_root_without_rebuild(self):
        self.assertIn("scripts/repack_stable_portable.py", WORKFLOW)
        self.assertIn("candidate_roots=(", WORKFLOW)
        self.assertIn("stable_roots=(", WORKFLOW)
        self.assertIn("payload bytes preserved", WORKFLOW)

    def test_current_stable_download_links_are_clean(self):
        self.assertNotIn("Taxo_v10_29_candidate_r8_", README)
        for name in (
            "Taxo_v10_29_r8_Setup_Windows_x64.exe",
            "Taxo_v10_29_r8_Windows_x64_Portable.zip",
            "Taxo_v10_29_r8_Setup_Windows7_x64.exe",
            "Taxo_v10_29_r8_Windows7_x64_Portable.zip",
            "Taxo_v10_29_r8_macOS_arm64_Portable.zip",
            "Taxo_v10_29_r8_macOS_x86_64_Portable.zip",
            "Taxo_v10_29_r8_START.zip",
        ):
            self.assertIn(name, README)


if __name__ == "__main__":
    unittest.main()
