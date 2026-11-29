# -*- coding: utf-8 -*-
"""10.26-r2 regression: edit existing TCC employee↔vehicle assignment in place."""
from __future__ import annotations

import inspect
import sqlite3
import unittest
from pathlib import Path

import military_transport_2026 as mt
import military_transport_statement_ui as statement_ui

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
        VALUES(1,'ТЦК','Працівник','Один');
        INSERT INTO vehicles(id,name,plate)
        VALUES(10,'Автобус','BC0010AA');
    """)
    mt.ensure_schema_on_connection(con)
    return con


class TccAssignmentEditR2Test(unittest.TestCase):
    def test_candidate_identity_keeps_stable_on_r1(self):
        self.assertEqual((ROOT / "VERSION.txt").read_text("utf-8"), "Version: 10.26-r2\n")
        self.assertIn('APP_VERSION = "10.26-r2"', (ROOT / "main.py").read_text("utf-8"))
        self.assertIn("Taxo 10.26-r2", (ROOT / "START.bat").read_text("utf-8"))
        self.assertEqual((ROOT / ".release" / "full-current").read_text("utf-8"), "10.26-r2\n")
        self.assertEqual((ROOT / ".release" / "stable-current").read_text("utf-8"), "10.26-r1\n")

    def test_existing_link_dates_and_note_are_editable_in_place(self):
        con = make_db()
        try:
            link_id = mt.add_worker_link(
                con, 10, employee_id=1,
                valid_from="2026-11-01", valid_until="2026-11-30",
                relation_note="Стара примітка",
            )
            mt.update_worker_link(
                con, link_id,
                valid_from="2026-11-05", valid_until="2026-12-15",
                relation_note="Уточнено",
            )
            row = con.execute(
                "SELECT * FROM vehicle_military_transport_workers WHERE id=?",
                (link_id,),
            ).fetchone()
            self.assertEqual(row["vehicle_id"], 10)
            self.assertEqual(row["employee_id"], 1)
            self.assertEqual(row["valid_from"], "2026-11-05")
            self.assertEqual(row["valid_until"], "2026-12-15")
            self.assertEqual(row["relation_note"], "Уточнено")
        finally:
            con.close()

    def test_edit_still_blocks_overlap_with_other_period(self):
        con = make_db()
        try:
            first = mt.add_worker_link(
                con, 10, employee_id=1,
                valid_from="2026-11-01", valid_until="2026-11-30",
            )
            mt.add_worker_link(
                con, 10, employee_id=1,
                valid_from="2026-12-10", valid_until="2026-12-31",
            )
            with self.assertRaisesRegex(ValueError, "перекривне закріплення"):
                mt.update_worker_link(
                    con, first,
                    valid_from="2026-11-01", valid_until="2026-12-15",
                )
        finally:
            con.close()

    def test_dialog_has_explicit_edit_and_double_click(self):
        source = inspect.getsource(statement_ui._worker_assignment_dialog)
        self.assertIn('text="Редагувати…"', source)
        self.assertIn('tree.bind("<Double-1>"', source)
        self.assertIn("mt.update_worker_link", source)
        self.assertIn('("note", "Примітка", 220)', source)
        self.assertIn("Робочу пару водій–ТЗ це не змінить.", source)
        self.assertNotIn("лише з цієї відомості", source)


if __name__ == "__main__":
    unittest.main()
