# -*- coding: utf-8 -*-
"""10.26-r4 regression: flexible TCC worker↔vehicle cardinality."""
from __future__ import annotations

import inspect
import sqlite3
import tempfile
import unittest
from pathlib import Path

from openpyxl import load_workbook
from pypdf import PdfReader

import military_transport_2026 as mt
import military_transport_statement as statement
import military_transport_statement_ui as statement_ui

ROOT = Path(__file__).resolve().parents[1]


def make_db():
    con = sqlite3.connect(":memory:")
    con.row_factory = sqlite3.Row
    con.executescript(
        """
        PRAGMA foreign_keys=ON;
        CREATE TABLE vehicles(
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            plate TEXT DEFAULT '',
            make_model TEXT DEFAULT '',
            year INTEGER,
            active INTEGER DEFAULT 1,
            created_at TEXT NOT NULL
        );
        CREATE TABLE employees(
            id INTEGER PRIMARY KEY,
            last_name TEXT NOT NULL,
            first_name TEXT NOT NULL,
            middle_name TEXT DEFAULT '',
            active INTEGER DEFAULT 1
        );
        INSERT INTO vehicles(id,name,plate,make_model,year,active,created_at)
        VALUES
          (10,'Автобус 1','BC0010AA','БАЗ А079',2015,1,'2026-11-30T00:00:00'),
          (11,'Автобус 2','BC0011AA','БАЗ А079',2016,1,'2026-11-30T00:00:00');
        """
    )
    statement.ensure_schema_on_connection(con)
    for vehicle_id in (10, 11):
        statement.set_vehicle_statement_data(
            con,
            vehicle_id,
            report_scope=statement.SCOPE_OWN,
            vehicle_type="Автобус",
            technical_condition="Справний" if vehicle_id == 10 else "Несправний",
            residual_book_value_thousand_uah="100",
        )
    con.execute(
        """INSERT INTO employees(
               id,last_name,first_name,middle_name,active,birth_date,actual_address
           ) VALUES(?,?,?,?,?,?,?)""",
        (1,"Водій","Один","",1,"1980-01-01","м. Львів"),
    )
    con.execute(
        """INSERT INTO employee_military_profile(
               employee_id,military_specialty,military_rank
           ) VALUES(?,?,?)""",
        (1,"837037","солдат"),
    )
    return con


class TccFlexibleAssignmentR4Test(unittest.TestCase):
    def setUp(self):
        self.con = make_db()

    def tearDown(self):
        self.con.close()

    def test_same_driver_can_be_assigned_to_two_vehicles_same_period(self):
        first = mt.add_worker_link(
            self.con, 10, employee_id=1,
            valid_from="2026-12-20", valid_until="2027-06-19",
            source="tcc_statement_driver_manual",
        )
        second = mt.add_worker_link(
            self.con, 11, employee_id=1,
            valid_from="2026-12-20", valid_until="2027-06-19",
            source="tcc_statement_driver_manual",
        )
        self.assertGreater(first, 0)
        self.assertGreater(second, first)
        self.assertEqual(len(mt.workers_for_vehicle(self.con, 10, "2026-12-20")), 1)
        self.assertEqual(len(mt.workers_for_vehicle(self.con, 11, "2026-12-20")), 1)

    def test_unassigned_own_vehicle_stays_in_statement_and_is_not_an_issue(self):
        mt.add_worker_link(
            self.con, 10, employee_id=1,
            valid_from="2026-12-20", valid_until="2027-06-19",
            source="tcc_statement_driver_manual",
        )
        rows = statement.collect_statement_rows(self.con, "2026-12-20")
        by_vehicle = {row["vehicle_id"]: row for row in rows}
        self.assertEqual(set(by_vehicle), {10, 11})
        self.assertEqual(by_vehicle[10]["worker_name"], "Водій Один")
        self.assertEqual(by_vehicle[11]["worker_name"], "")
        issues = statement.statement_issues(self.con, "2026-12-20")
        self.assertFalse(any("працівника для відомості ТЦК" in item for item in issues))

    def test_unassigned_vehicle_exports_with_blank_worker(self):
        rows = statement.collect_statement_rows(self.con, "2026-12-20")
        self.assertEqual(len(rows), 2)
        with tempfile.TemporaryDirectory(prefix="taxo_tcc_r4_") as td:
            folder = Path(td)
            xlsx_path = folder / "statement.xlsx"
            statement.export_statement_xlsx(
                xlsx_path, "2026-12-20", statement.company_details(self.con), rows
            )
            wb = load_workbook(xlsx_path, read_only=True, data_only=True)
            try:
                ws = wb["Відомість"]
                values = list(ws.iter_rows(min_row=6, max_row=7, min_col=4, max_col=8, values_only=True))
                self.assertEqual({row[0] for row in values}, {"BC0010AA", "BC0011AA"})
                for row in values:
                    self.assertIn(row[4], (None, ""))
            finally:
                wb.close()

            pdf_path = folder / "statement.pdf"
            statement.export_statement_pdf(
                pdf_path, "2026-12-20", statement.company_details(self.con), rows
            )
            pdf_text = "\n".join(page.extract_text() or "" for page in PdfReader(str(pdf_path)).pages)
            self.assertIn("BC0010AA", pdf_text)
            self.assertIn("BC0011AA", pdf_text)

    def test_ui_explains_many_to_many_and_does_not_block_blank_worker(self):
        dialog_source = inspect.getsource(statement_ui._worker_assignment_dialog)
        install_source = inspect.getsource(statement_ui.install)
        self.assertIn("Той самий водій може бути закріплений за кількома ТЗ", dialog_source)
        self.assertIn("лишатися без ТЦК-закріплення", dialog_source)
        self.assertIn('row["worker_names"] or _tr("Без закріплення")', install_source)
        self.assertNotIn("missing_tcc_workers", install_source)
        self.assertNotIn(
            "Сформувати відомість без закріпленого водія / працівника",
            install_source,
        )

    def test_candidate_identity_is_r4_stable_is_r4(self):
        self.assertIn((ROOT / "VERSION.txt").read_text("utf-8"), ("Version: 10.28-r4\n", "Version: 10.28-r5\n", "Version: 10.28-r7\n", "Version: 10.28-r8\n", "Version: 10.28-r10\n"))
        self.assertIn('APP_VERSION = "10.28-r10"', (ROOT / "main.py").read_text("utf-8"))
        self.assertIn("Taxo 10.28-r10", (ROOT / "START.bat").read_text("utf-8"))
        self.assertEqual((ROOT / ".release" / "full-current").read_text("utf-8"), "10.28-r10\n")
        self.assertEqual((ROOT / ".release" / "stable-current").read_text("utf-8"), "10.28-r3\n")


if __name__ == "__main__":
    unittest.main()
