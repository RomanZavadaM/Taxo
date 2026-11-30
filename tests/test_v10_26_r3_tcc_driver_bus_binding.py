# -*- coding: utf-8 -*-
"""10.26-r3 regression: visible driver↔bus binding for the TCC statement."""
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
import v1026_r3_tcc_driver_bus_binding as r3
import feature_layers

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
        VALUES(10,'Автобус БАЗ','BC0010AA','БАЗ А079',2015,1,'2026-11-29T00:00:00');
        """
    )
    statement.ensure_schema_on_connection(con)
    statement.set_vehicle_statement_data(
        con,
        10,
        report_scope=statement.SCOPE_OWN,
        vehicle_type="Автобус",
        technical_condition="Справний",
        residual_book_value_thousand_uah="100",
    )
    return con


def add_employee(con, employee_id, last_name, first_name):
    con.execute(
        """INSERT INTO employees(
               id,last_name,first_name,middle_name,active,birth_date,actual_address
           ) VALUES(?,?,?,?,?,?,?)""",
        (employee_id,last_name,first_name,"",1,"1980-01-01","м. Львів"),
    )
    con.execute(
        """INSERT INTO employee_military_profile(
               employee_id,military_specialty,military_rank
           ) VALUES(?,?,?)""",
        (employee_id,"837037","солдат"),
    )


class TccDriverBusBindingR3Test(unittest.TestCase):
    def setUp(self):
        self.con = make_db()
        add_employee(self.con, 1, "Водій", "Перший")
        add_employee(self.con, 2, "Водій", "Другий")

    def tearDown(self):
        self.con.close()

    def test_overview_shows_actual_person_for_same_report_date(self):
        mt.add_worker_link(
            self.con, 10, employee_id=1,
            valid_from="2026-12-20", valid_until="2027-06-19",
            source="tcc_statement_driver_manual",
        )
        mt.add_worker_link(
            self.con, 10, employee_id=2,
            valid_from="2027-06-20",
            source="tcc_statement_driver_manual",
        )

        dec = statement.statement_overview(self.con, "2026-12-20")[0]
        self.assertEqual(dec["worker_count"], 1)
        self.assertEqual(dec["worker_names"], "Водій Перший")
        dec_rows = statement.collect_statement_rows(self.con, "2026-12-20")
        self.assertEqual([row["worker_name"] for row in dec_rows], ["Водій Перший"])

        june = statement.statement_overview(self.con, "2027-06-20")[0]
        self.assertEqual(june["worker_count"], 1)
        self.assertEqual(june["worker_names"], "Водій Другий")
        june_rows = statement.collect_statement_rows(self.con, "2027-06-20")
        self.assertEqual([row["worker_name"] for row in june_rows], ["Водій Другий"])

    def test_persisted_driver_survives_database_reopen_and_exports(self):
        with tempfile.TemporaryDirectory(prefix="taxo_tcc_r3_reopen_") as td:
            db_path = Path(td) / "taxo.db"

            con = sqlite3.connect(db_path)
            con.row_factory = sqlite3.Row
            try:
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
                    VALUES(10,'Автобус БАЗ','BC0010AA','БАЗ А079',2015,1,'2026-11-29T00:00:00');
                    """
                )
                statement.ensure_schema_on_connection(con)
                statement.set_vehicle_statement_data(
                    con,
                    10,
                    report_scope=statement.SCOPE_OWN,
                    vehicle_type="Автобус",
                    technical_condition="Справний",
                    residual_book_value_thousand_uah="100",
                )
                add_employee(con, 1, "Водій", "Перший")
                link_id = mt.add_worker_link(
                    con, 10, employee_id=1,
                    valid_from="2026-12-20", valid_until="2027-06-19",
                    source="tcc_statement_driver_manual",
                )
                self.assertGreater(link_id, 0)
                con.commit()
            finally:
                con.close()

            reopened = sqlite3.connect(db_path)
            reopened.row_factory = sqlite3.Row
            try:
                active = mt.workers_for_vehicle(reopened, 10, "2026-12-20")
                self.assertEqual(len(active), 1)
                self.assertEqual(active[0]["employee_id"], 1)

                overview = statement.statement_overview(reopened, "2026-12-20")[0]
                self.assertEqual(overview["worker_names"], "Водій Перший")

                rows = statement.collect_statement_rows(reopened, "2026-12-20")
                self.assertEqual([row["worker_name"] for row in rows], ["Водій Перший"])

                xlsx_path = Path(td) / "statement-reopen.xlsx"
                statement.export_statement_xlsx(
                    xlsx_path,
                    "2026-12-20",
                    statement.company_details(reopened),
                    rows,
                )
                wb = load_workbook(xlsx_path, read_only=True, data_only=True)
                try:
                    self.assertEqual(wb["Відомість"]["H6"].value, "Водій Перший")
                finally:
                    wb.close()

                pdf_path = Path(td) / "statement-reopen.pdf"
                statement.export_statement_pdf(
                    pdf_path,
                    "2026-12-20",
                    statement.company_details(reopened),
                    rows,
                )
                pdf_text = "\n".join(
                    page.extract_text() or ""
                    for page in PdfReader(str(pdf_path)).pages
                )
                self.assertIn("Водій Перший", pdf_text)
            finally:
                reopened.close()

    def test_persisted_driver_is_present_in_xlsx_and_pdf(self):
        mt.add_worker_link(
            self.con, 10, employee_id=1,
            valid_from="2026-12-20", valid_until="2027-06-19",
            source="tcc_statement_driver_manual",
        )
        rows = statement.collect_statement_rows(self.con, "2026-12-20")
        self.assertEqual([row["worker_name"] for row in rows], ["Водій Перший"])
        with tempfile.TemporaryDirectory(prefix="taxo_tcc_r3_") as td:
            folder = Path(td)
            xlsx_path = folder / "statement.xlsx"
            statement.export_statement_xlsx(
                xlsx_path, "2026-12-20",
                statement.company_details(self.con), rows,
            )
            wb = load_workbook(xlsx_path, read_only=True, data_only=True)
            try:
                self.assertEqual(wb["Відомість"]["H6"].value, "Водій Перший")
            finally:
                wb.close()
            pdf_path = folder / "statement.pdf"
            statement.export_statement_pdf(
                pdf_path, "2026-12-20",
                statement.company_details(self.con), rows,
            )
            pdf_text = "\n".join(
                page.extract_text() or ""
                for page in PdfReader(str(pdf_path)).pages
            )
            self.assertIn("Водій Перший", pdf_text)

    def test_tcc_assignment_must_cover_statement_date(self):
        self.assertTrue(statement_ui._require_report_day_coverage(
            "2026-12-20", "2027-06-19", "2026-12-20"
        ))
        with self.assertRaisesRegex(ValueError, "пізніша за дату відомості"):
            statement_ui._require_report_day_coverage(
                "2026-12-21", "", "2026-12-20"
            )
        with self.assertRaisesRegex(ValueError, "раніша за дату відомості"):
            statement_ui._require_report_day_coverage(
                "", "2026-12-19", "2026-12-20"
            )

    def test_assignment_is_read_back_before_commit(self):
        source = inspect.getsource(statement_ui._worker_assignment_dialog)
        self.assertIn("_require_report_day_coverage", source)
        self.assertIn("mt.workers_for_vehicle(con2, vehicle_id, report_day)", source)
        self.assertIn("Збереження скасовано", source)

    def test_export_blocks_own_vehicle_without_persisted_tcc_driver(self):
        source = inspect.getsource(statement_ui.install)
        self.assertIn("missing_tcc_workers", source)
        self.assertIn(
            "Сформувати відомість без закріпленого водія / працівника",
            source,
        )
        self.assertIn("edit_tcc_workers()", source)

    def test_ui_is_driver_first_but_keeps_explicit_other_employee_option(self):
        source = inspect.getsource(statement_ui._worker_assignment_dialog)
        self.assertIn("entity_choices.list_driver_choices", source)
        self.assertIn('text="Закріпити водія…"', source)
        self.assertIn('text="Додати працівника…"', source)
        self.assertIn("tcc_statement_driver_manual", source)
        self.assertIn("tcc_statement_employee_manual", source)

    def test_statement_table_displays_names_not_only_count(self):
        source = inspect.getsource(statement_ui.install)
        self.assertIn('"Працівників для ТЦК — водій / інший працівник"', source)
        self.assertIn('row["worker_names"] or "—"', source)
        self.assertNotIn('row["residual_value"] or "—", row["worker_count"]', source)

    def test_vehicle_card_uses_next_tcc_reporting_deadline(self):
        source = inspect.getsource(r3._open_vehicle_tcc_driver_binding)
        self.assertIn("mt.next_reporting_deadline(date.today())", source)
        self.assertIn("report_day=report_day", source)
        button = inspect.getsource(r3._upgrade_vehicle_tcc_button)
        self.assertIn('text="Водій для ТЦК…"', button)

    def test_r3_layer_is_after_r1_layer(self):
        ids = feature_layers.feature_layer_ids()
        self.assertIn("v1026-r1-tcc-vehicle-assignment", ids)
        self.assertIn("v1026-r3-tcc-driver-bus-binding", ids)
        self.assertLess(
            ids.index("v1026-r1-tcc-vehicle-assignment"),
            ids.index("v1026-r3-tcc-driver-bus-binding"),
        )

    def test_candidate_identity_is_r3_and_stable_stays_r2(self):
        self.assertEqual((ROOT / "VERSION.txt").read_text("utf-8"), "Version: 10.26-r3\n")
        self.assertIn('APP_VERSION = "10.26-r3"', (ROOT / "main.py").read_text("utf-8"))
        self.assertIn("Taxo 10.26-r3", (ROOT / "START.bat").read_text("utf-8"))
        self.assertEqual((ROOT / ".release" / "full-current").read_text("utf-8"), "10.26-r3\n")
        self.assertEqual((ROOT / ".release" / "stable-current").read_text("utf-8"), "10.26-r2\n")


if __name__ == "__main__":
    unittest.main()
