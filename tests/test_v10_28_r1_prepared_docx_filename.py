# -*- coding: utf-8 -*-
"""10.28-r3 pre-version — prepared DOCX filenames do not expose snapshot IDs."""
from pathlib import Path
import unittest

import main

from prepared_document_docx import suggested_docx_name


ROOT = Path(__file__).resolve().parents[1]


class PreparedDocxFilenameR1Tests(unittest.TestCase):
    def test_candidate_identity_and_stable_boundary(self):
        self.assertEqual(main.APP_VERSION, "10.28-r9")
        self.assertEqual(
            (ROOT / "VERSION.txt").read_text("utf-8"),
            "Version: 10.28-r8\n",
            "Version: 10.28-r9\n",
        )
        self.assertEqual(
            (ROOT / ".release" / "full-current").read_text("utf-8"),
            "10.28-r8\n",
        )
        self.assertEqual(
            (ROOT / ".release" / "stable-current").read_text("utf-8"),
            "10.28-r3\n",
        )

    def test_filename_uses_readable_time_and_revision(self):
        self.assertEqual(
            suggested_docx_name(
                "Наказ №30",
                "2026-12-04T14:27:31+00:00",
                3,
            ),
            "Наказ №30_2026-12-04_14-27-31_редакція-3.docx",
        )

    def test_internal_snapshot_id_is_not_part_of_filename_contract(self):
        name = suggested_docx_name(
            "Інструктаж",
            "2026-12-04T08:01:02+00:00",
            7,
        )
        self.assertNotIn("snapshot", name)
        self.assertNotIn("pd-", name)
        self.assertTrue(name.endswith("_редакція-7.docx"))

    def test_invalid_legacy_time_has_human_fallback(self):
        self.assertEqual(
            suggested_docx_name("Документ", "legacy-time", 1),
            "Документ_дата-невідома_редакція-1.docx",
        )

    def test_both_export_screens_pass_readable_snapshot_metadata(self):
        list_ui = (ROOT / "src/taxo/prepared_document_list_ui.py").read_text("utf-8")
        preview_ui = (
            ROOT / "src/taxo/company_template_draft_preview_ui.py"
        ).read_text("utf-8")
        self.assertIn("item.created_at", list_ui)
        self.assertIn("item.edit_revision", list_ui)
        self.assertIn('state["snapshot_created_at"]', preview_ui)
        self.assertIn('state["snapshot_edit_revision"]', preview_ui)
        self.assertNotIn("suggested_docx_name(\n                item.title, snapshot_id", list_ui)


if __name__ == "__main__":
    unittest.main()
