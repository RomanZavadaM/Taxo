# -*- coding: utf-8 -*-
import sqlite3
import tempfile
import unittest
from pathlib import Path

from openpyxl import Workbook

import personnel_reconciliation as reconcile
import personnel_registry as registry
import personnel_registry_lossless as lossless
from v1049_features import apply_registry_preview

lossless.install(registry)

DETAILED_HEADERS = [
    "Прізвище, ім’я, по батькові",
    "РНОКПП",
    "Серія та номер паспорту",
    "Номер ID картки",
    "Дата народження",
    "Адреса зареєстрованого місця проживання",
    "Адреса фактичного місця проживання",
    "Ідентифікатор військовозобов'язаного",
    "Вид обліку особи",
    "Статус обліку особи",
    "Належність до резервістів",
    "Бронювання",
    "Дата кінця бронювання",
    "Причина відстрочки",
    "Дата закінчення відстрочки",
    "Військове звання",
    "Військово-облікова спеціальність",
    "Найменування ТЦК, органу СБУ, відповідного підрозділу розвідувального органу, в якому перебуває на військовому обліку",
    "Військова служба",
]


def connect(path):
    con = sqlite3.connect(path)
    con.row_factory = sqlite3.Row
    return con


class FakeCore:
    def __init__(self, path):
        self.path = path

    def db(self):
        return connect(self.path)


def make_xlsx(path):
    wb = Workbook()
    ws = wb.active
    ws.title = "Відомості персонального обліку"
    ws.append(DETAILED_HEADERS)
    ws.append([
        "Тестовий Олег Один",
        "1234567890",
        "АА123456",
        "123456789",
        "01.02.1990",
        "м. Тест, вул. Реєстрова, 1",
        "м. Тест, вул. Фактична, 2",
        "REG-001",
        "військовозобов'язаний",
        "на обліку",
        "ні",
        "не заброньовано",
        "",
        "",
        "",
        "солдат",
        "123456",
        "Тестовий РТЦК та СП",
        "не проходить",
    ])
    wb.save(path)
    wb.close()


class RegistryImportAtomicR10Tests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db_path = str(Path(self.tmp.name) / "taxo.sqlite3")
        self.xlsx = Path(self.tmp.name) / "registry.xlsx"
        con = connect(self.db_path)
        con.execute("""CREATE TABLE employees(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            last_name TEXT NOT NULL,
            first_name TEXT NOT NULL,
            middle_name TEXT DEFAULT '',
            personnel_no TEXT DEFAULT '',
            position TEXT DEFAULT '',
            employment_date TEXT DEFAULT '',
            dismissal_date TEXT DEFAULT '',
            active INTEGER NOT NULL DEFAULT 1
        )""")
        registry.ensure_schema_on_connection(con)
        con.execute(
            """INSERT INTO employees(
                   last_name,first_name,middle_name,personnel_no,active
               ) VALUES(?,?,?,?,1)""",
            ("Тестовий", "Олег", "Один", "001"),
        )
        con.commit()
        con.close()
        make_xlsx(self.xlsx)
        self.core = FakeCore(self.db_path)
        self.original_hook = registry._IMPORT_BEFORE_COMMIT_HOOK

    def tearDown(self):
        registry._IMPORT_BEFORE_COMMIT_HOOK = self.original_hook
        self.tmp.cleanup()

    def preview(self):
        return registry.preview_registry_import(self.core, self.xlsx)

    def snapshot(self):
        con = self.core.db()
        employee = con.execute("SELECT * FROM employees WHERE id=1").fetchone()
        military = con.execute(
            "SELECT * FROM employee_military_profile WHERE employee_id=1"
        ).fetchone()
        imports = con.execute("SELECT COUNT(*) FROM employee_registry_imports").fetchone()[0]
        raw = con.execute("SELECT COUNT(*) FROM employee_registry_raw_fields").fetchone()[0]
        con.close()
        return employee, military, imports, raw

    def test_update_writes_raw_snapshot_and_verifies_every_applied_field(self):
        result = registry.apply_registry_import(
            self.core, self.preview(), mode=registry.IMPORT_UPDATE
        )
        self.assertGreater(result["applied_fields"], 0)
        self.assertEqual(result["verified_fields"], result["applied_fields"])
        self.assertEqual(result["raw_fields"], len(DETAILED_HEADERS))

        employee, military, imports, raw = self.snapshot()
        self.assertEqual(employee["rnokpp"], "1234567890")
        self.assertEqual(employee["birth_date"], "1990-02-01")
        self.assertEqual(military["military_rank"], "солдат")
        self.assertEqual(military["military_specialty"], "123456")
        self.assertEqual(imports, 1)
        self.assertEqual(raw, len(DETAILED_HEADERS))

    def test_raw_snapshot_failure_rolls_back_working_fields_and_import_record(self):
        def fail_raw(**_kwargs):
            raise RuntimeError("synthetic raw snapshot failure")

        registry._IMPORT_BEFORE_COMMIT_HOOK = fail_raw
        with self.assertRaisesRegex(RuntimeError, "synthetic raw snapshot failure"):
            registry.apply_registry_import(
                self.core, self.preview(), mode=registry.IMPORT_UPDATE
            )

        employee, military, imports, raw = self.snapshot()
        self.assertEqual(employee["rnokpp"], "")
        self.assertEqual(employee["birth_date"], "")
        self.assertIsNone(military)
        self.assertEqual(imports, 0)
        self.assertEqual(raw, 0)

    def test_reconciliation_failure_rolls_back_fields_raw_snapshot_and_import(self):
        def fail_reconcile(_con):
            raise RuntimeError("synthetic reconciliation failure")

        with self.assertRaisesRegex(RuntimeError, "synthetic reconciliation failure"):
            registry.apply_registry_import(
                self.core,
                self.preview(),
                mode=registry.IMPORT_UPDATE,
                before_commit=fail_reconcile,
            )

        employee, military, imports, raw = self.snapshot()
        self.assertEqual(employee["rnokpp"], "")
        self.assertEqual(employee["birth_date"], "")
        self.assertIsNone(military)
        self.assertEqual(imports, 0)
        self.assertEqual(raw, 0)

    def test_reviewed_apply_updates_reconciliation_state_in_same_commit(self):
        result, created, actual = apply_registry_preview(
            self.core,
            self.preview(),
            mode=registry.IMPORT_FILL_EMPTY,
            create_missing=False,
        )
        self.assertEqual(created, 0)
        self.assertGreater(result["verified_fields"], 0)
        self.assertGreater(result["reconciled_fields"], 0)
        con = self.core.db()
        rows = reconcile.current_fields(con, employee_id=1)
        con.close()
        self.assertTrue(rows)
        self.assertTrue(all(row["state"] == reconcile.STATE_MATCH for row in rows if row["registry_value"]))

    def test_missing_employee_is_created_and_fully_imported_in_one_transaction(self):
        con = self.core.db()
        con.execute("DELETE FROM employees")
        con.commit()
        con.close()

        preview = self.preview()
        self.assertEqual(preview["plan"][0]["status"], "unmatched")

        result, created, used_preview = apply_registry_preview(
            self.core,
            preview,
            mode=registry.IMPORT_FILL_EMPTY,
            create_missing=True,
        )

        self.assertEqual(created, 1)
        self.assertEqual(result["created"], 1)
        self.assertEqual(result["verified_fields"], result["applied_fields"])
        self.assertGreater(result["verified_fields"], 0)
        self.assertGreater(result["raw_fields"], 0)
        self.assertIs(used_preview, preview)
        self.assertIsNotNone(preview["plan"][0]["employee_id"])

        con = self.core.db()
        employee = con.execute("SELECT * FROM employees").fetchone()
        military = con.execute(
            "SELECT * FROM employee_military_profile WHERE employee_id=?",
            (employee["id"],),
        ).fetchone()
        raw_employee_ids = {
            row["employee_id"]
            for row in con.execute(
                "SELECT employee_id FROM employee_registry_raw_fields"
            ).fetchall()
        }
        imports = con.execute(
            "SELECT COUNT(*) FROM employee_registry_imports"
        ).fetchone()[0]
        con.close()

        self.assertEqual(employee["rnokpp"], "1234567890")
        self.assertEqual(employee["birth_date"], "1990-02-01")
        self.assertEqual(military["military_rank"], "солдат")
        self.assertEqual(military["military_specialty"], "123456")
        self.assertEqual(raw_employee_ids, {employee["id"]})
        self.assertEqual(imports, 1)

    def test_missing_employee_is_rolled_back_when_raw_snapshot_fails(self):
        con = self.core.db()
        con.execute("DELETE FROM employees")
        con.commit()
        con.close()

        preview = self.preview()
        self.assertEqual(preview["plan"][0]["status"], "unmatched")

        def fail_raw(**_kwargs):
            raise RuntimeError("synthetic new-card raw failure")

        registry._IMPORT_BEFORE_COMMIT_HOOK = fail_raw
        with self.assertRaisesRegex(RuntimeError, "synthetic new-card raw failure"):
            apply_registry_preview(
                self.core,
                preview,
                mode=registry.IMPORT_FILL_EMPTY,
                create_missing=True,
            )

        # The in-memory preview must also be restored: retrying the same dialog
        # may not point at an employee ID that was rolled back from SQLite.
        self.assertIsNone(preview["plan"][0]["employee_id"])
        self.assertEqual(preview["plan"][0]["status"], "unmatched")

        con = self.core.db()
        employee_count = con.execute("SELECT COUNT(*) FROM employees").fetchone()[0]
        military_count = con.execute(
            "SELECT COUNT(*) FROM employee_military_profile"
        ).fetchone()[0]
        import_count = con.execute(
            "SELECT COUNT(*) FROM employee_registry_imports"
        ).fetchone()[0]
        raw_count = con.execute(
            "SELECT COUNT(*) FROM employee_registry_raw_fields"
        ).fetchone()[0]
        con.close()

        self.assertEqual(employee_count, 0)
        self.assertEqual(military_count, 0)
        self.assertEqual(import_count, 0)
        self.assertEqual(raw_count, 0)

    def test_bulk_update_action_is_explicit_in_current_ui(self):
        source = (Path(__file__).resolve().parents[1] / "src" / "taxo" / "v1049_features.py").read_text("utf-8")
        self.assertIn("Оновити всі з реєстру…", source)
        self.assertIn("mode=registry.IMPORT_UPDATE", source)
        self.assertIn("Внесено й перевірено полів", source)


if __name__ == "__main__":
    unittest.main()
