# -*- coding: utf-8 -*-
"""10.25-r8: owner-facing template preparation language stays human."""
from __future__ import annotations

import inspect
import unittest

import company_template_draft_form_ui
import company_template_draft_preview_ui
import company_template_fact_widgets
import template_library_preview_ui


class TemplateUxAcceptanceR8Test(unittest.TestCase):
    def test_fill_form_explains_human_workflow(self):
        source = inspect.getsource(company_template_draft_form_ui)
        self.assertIn("Заповніть дані для документа", source)
        self.assertIn("Перевірити документ", source)
        self.assertIn("Доступні дані Taxo вже підставлено", source)
        self.assertNotIn("Готую in-memory чернетку", source)
        self.assertNotIn("Поля чернетки", source)

    def test_prepared_document_actions_are_plain_language(self):
        source = inspect.getsource(company_template_draft_preview_ui)
        self.assertIn("Зберегти підготовлений документ", source)
        self.assertIn("Зберегти копію DOCX…", source)
        self.assertIn("Зберегти DOCX у Taxo", source)
        self.assertIn("підпис і проведення ним не підтверджуються", source)
        self.assertNotIn("Snapshot ще не створено", source)
        self.assertNotIn("Зберігаю immutable snapshot", source)
        self.assertNotIn("Створюю editable DOCX", source)

    def test_library_fields_hide_internal_ids_and_types(self):
        source = inspect.getsource(template_library_preview_ui)
        self.assertIn("обов'язкове поле", source)
        self.assertIn("необов'язкове поле", source)
        self.assertNotIn('lines.append("    ID: " + v.name)', source)
        self.assertNotIn('"%s  [%s]  •  %s"', source)

    def test_pair_help_is_owner_facing(self):
        source = inspect.getsource(company_template_fact_widgets)
        self.assertIn(
            "Taxo збереже вибрані дані разом із підготовленим документом",
            source,
        )
        self.assertNotIn("У preview зберігаються стабільні ID", source)


if __name__ == "__main__":
    unittest.main()
