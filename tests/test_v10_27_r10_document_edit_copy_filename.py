# -*- coding: utf-8 -*-
"""10.28-r3 pre-version — editable DOCX copy filenames are user-facing Ukrainian."""
from pathlib import Path
import unittest

import main

from document_copy_filename import editable_docx_copy_filename


ROOT = Path(__file__).resolve().parents[1]


class EditableDocxCopyFilenameR10Tests(unittest.TestCase):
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

    def test_editable_copy_keeps_original_stem_and_uses_ukrainian_action(self):
        self.assertEqual(
            editable_docx_copy_filename(Path("Output/Наказ №30.docx")),
            "Наказ №30_копія-для-редагування.docx",
        )

    def test_editable_copy_fallback_is_human_readable_and_not_technical(self):
        name = editable_docx_copy_filename(None)
        self.assertEqual(
            name,
            "Підготовлений_документ_копія-для-редагування.docx",
        )
        self.assertNotIn("_edit", name)
        self.assertNotIn("Taxo_document", name)

    def test_document_catalog_uses_shared_filename_helper(self):
        source = (ROOT / "src/taxo/document_catalog_ui.py").read_text("utf-8")
        self.assertIn(
            "from document_copy_filename import editable_docx_copy_filename",
            source,
        )
        self.assertIn("initial = editable_docx_copy_filename(original)", source)
        self.assertNotIn('original.stem + "_edit.docx"', source)
        self.assertNotIn('"Taxo_document_edit.docx"', source)

    def test_start_package_requires_filename_helper(self):
        start = (ROOT / "START.bat").read_text("utf-8")
        self.assertIn("document_copy_filename.py", start)


if __name__ == "__main__":
    unittest.main()
