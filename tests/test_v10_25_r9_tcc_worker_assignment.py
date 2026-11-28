# -*- coding: utf-8 -*-
import inspect
import sqlite3
import unittest
from pathlib import Path

import military_transport_2026 as mt
import military_transport_statement as statement
import military_transport_statement_ui as statement_ui
import v1072_features as v1072

ROOT = Path(__file__).resolve().parents[1]


def make_db():
    con = sqlite3.connect(":memory:")
    con.row_factory = sqlite3.Row
    con.executescript("""
        PRAGMA foreign_keys=ON;
        CREATE TABLE employees(
            id INTEGER PRIMARY KEY,
            last_name TEXT DEFAULT '',
            first_name TEXT DEFAULT '',
            middle_name TEXT DEFAULT ''
        );
        CREATE TABLE vehicles(
            id INTEGER PRIMARY KEY,
            name TEXT DEFAULT '',
            plate TEXT DEFAULT ''
        );
        INSERT INTO employees(id,last_name,first_name,middle_name)
        VALUES(1,'ТЦК','Працівник','Окремий');
        INSERT INTO vehicles(id,name,plate)
        VALUES(10,'Автобус','BC0010AA');
    """)
    mt.ensure_schema_on_connection(con)
    return con


class TccWorkerAssignmentR9Test(unittest.TestCase):
    def setUp(self):
        self.con = make_db()

    def tearDown(self):
        self.con.close()

    def test_explicit_tcc_assignment_has_own_validity_and_blocks_overlap(self):
        first = mt.add_worker_link(
            self.con, 10, employee_id=1,
            valid_from="2026-11-01", valid_until="2026-11-30",
            source="tcc_statement_manual",
        )
        self.assertGreater(first, 0)
        with self.assertRaisesRegex(ValueError, "перекривне закріплення"):
            mt.add_worker_link(
                self.con, 10, employee_id=1,
                valid_from="2026-11-15", valid_until="2026-12-15",
                source="tcc_statement_manual",
            )
        second = mt.add_worker_link(
            self.con, 10, employee_id=1,
            valid_from="2026-12-01", valid_until="2026-12-31",
            source="tcc_statement_manual",
        )
        self.assertGreater(second, first)
        self.assertEqual(len(mt.workers_for_vehicle(self.con, 10, "2026-11-28")), 1)
        self.assertEqual(len(mt.workers_for_vehicle(self.con, 10, "2026-12-20")), 1)

    def test_explicit_link_can_be_removed_without_touching_operational_tables(self):
        link_id = mt.add_worker_link(
            self.con, 10, employee_id=1, valid_from="2026-11-01"
        )
        self.con.commit()
        self.assertTrue(mt.delete_worker_link(self.con, link_id))
        self.assertFalse(mt.delete_worker_link(self.con, link_id))
        self.assertEqual(mt.worker_links_for_vehicle(self.con, 10), [])

    def test_statement_layer_does_not_silently_use_operational_driver_assignment(self):
        source = inspect.getsource(v1072._install_statement_sources)
        self.assertIn("return base_workers(con, vehicle_id, as_of)", source)
        self.assertNotIn("current = ops.active_driver_assignments", source)
        scope = (ROOT / "docs" / "maintenance" / "R1_MILITARY_TRANSPORT_STATEMENT_SCOPE.md").read_text("utf-8")
        self.assertIn("працівник: тільки явний link `vehicle_military_transport_workers`", scope)

    def test_statement_ui_exposes_separate_tcc_worker_workflow(self):
        source = inspect.getsource(statement_ui)
        self.assertIn("Працівники для ТЦК…", source)
        self.assertIn("Додати працівника…", source)
        self.assertIn("Взяти робоче закріплення", source)
        self.assertIn("НЕ змінює робочі пари водій–ТЗ", source)
        self.assertIn("ВОС і військове звання", source)
        self.assertIn("Працівників для ТЦК", source)

    def test_candidate_identity_is_r9(self):
        version = (ROOT / "VERSION.txt").read_text("utf-8")
        self.assertIn("Version: 10.25-r9", version)
        main = (ROOT / "main.py").read_text("utf-8")
        self.assertIn('APP_VERSION = "10.25-r9"', main)
        start = (ROOT / "START.bat").read_text("utf-8")
        self.assertIn("10.25-r9", start)

    def test_statement_keeps_required_person_fields_and_clear_missing_message(self):
        self.assertIn("Номер військово-облікової спеціальності", statement.HEADERS)
        self.assertIn("Військове звання", statement.HEADERS)
        self.assertIn("Місце проживання", statement.HEADERS)
        source = inspect.getsource(statement.statement_issues)
        self.assertIn("працівника для відомості ТЦК", source)
        self.assertIn("не вказано ВОС", source)
        self.assertIn("не вказано військове звання", source)


if __name__ == "__main__":
    unittest.main()
