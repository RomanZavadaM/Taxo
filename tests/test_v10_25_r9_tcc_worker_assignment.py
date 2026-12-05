# -*- coding: utf-8 -*-
import inspect
import sqlite3
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import diia_reconciliation as diia
import military_transport_2026 as mt
import military_transport_statement as statement
import military_transport_statement_ui as statement_ui
import v1049_features as v1049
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
        self.assertIn("Version: 10.28-r4", version)
        main = (ROOT / "main.py").read_text("utf-8")
        self.assertIn('APP_VERSION = "10.28-r5"', main)
        start = (ROOT / "START.bat").read_text("utf-8")
        self.assertIn("10.28-r4", "10.28-r5", start)

    def test_statement_keeps_required_person_fields_and_clear_missing_message(self):
        self.assertIn("Номер військово-облікової спеціальності", statement.HEADERS)
        self.assertIn("Військове звання", statement.HEADERS)
        self.assertIn("Місце проживання", statement.HEADERS)
        source = inspect.getsource(statement.statement_issues)
        self.assertNotIn("працівника для відомості ТЦК", source)
        self.assertIn("не вказано ВОС", source)
        self.assertIn("не вказано військове звання", source)


class PersonnelRegistryApplyR9Test(unittest.TestCase):
    def test_new_cards_are_created_before_registry_snapshot_is_written(self):
        events = []
        original_preview = {"path": "state.xlsx", "plan": [{"employee_id": None}]}
        actual_preview = {"path": "state.xlsx", "plan": [{"employee_id": 77}]}

        class FakeCon:
            def commit(self):
                events.append("commit")
            def rollback(self):
                events.append("rollback")
            def close(self):
                events.append("close")

        core = SimpleNamespace(db=lambda: FakeCon())

        def create_missing(_core, preview):
            self.assertIs(preview, original_preview)
            events.append("create")
            return 1

        def repreview(_core, path):
            self.assertEqual(path, "state.xlsx")
            events.append("repreview")
            return actual_preview

        def apply_import(_core, preview, mode):
            self.assertIs(preview, actual_preview)
            self.assertEqual(mode, v1049.registry.IMPORT_FILL_EMPTY)
            events.append("apply")
            return {"updated": 0, "matched": 1}

        def sync(_con, preview):
            self.assertIs(preview, actual_preview)
            events.append("sync")

        with patch.object(v1049, "_create_unmatched_employees", side_effect=create_missing),              patch.object(v1049.registry, "preview_registry_import", side_effect=repreview),              patch.object(v1049.registry, "apply_registry_import", side_effect=apply_import),              patch.object(v1049.reconcile, "sync_preview_state", side_effect=sync):
            result, created, used_preview = v1049.apply_registry_preview(
                core,
                original_preview,
                mode=v1049.registry.IMPORT_FILL_EMPTY,
                create_missing=True,
            )

        self.assertEqual(created, 1)
        self.assertEqual(result["matched"], 1)
        self.assertIs(used_preview, actual_preview)
        self.assertLess(events.index("create"), events.index("repreview"))
        self.assertLess(events.index("repreview"), events.index("apply"))
        self.assertLess(events.index("apply"), events.index("sync"))

    def test_compare_snapshot_does_not_create_missing_cards(self):
        events = []
        preview = {"path": "state.xlsx", "plan": [{"employee_id": None}]}

        class FakeCon:
            def commit(self): events.append("commit")
            def rollback(self): events.append("rollback")
            def close(self): events.append("close")

        core = SimpleNamespace(db=lambda: FakeCon())
        with patch.object(v1049, "_create_unmatched_employees") as create_mock,              patch.object(
                 v1049.registry,
                 "apply_registry_import",
                 side_effect=lambda _core, used, mode: (
                     events.append("apply") or {"matched": 0, "mode": mode}
                 ),
             ),              patch.object(v1049.reconcile, "sync_preview_state", side_effect=lambda _con, _p: events.append("sync")):
            result, created, used_preview = v1049.apply_registry_preview(
                core,
                preview,
                mode=v1049.registry.IMPORT_COMPARE,
                create_missing=True,
            )
        create_mock.assert_not_called()
        self.assertEqual(created, 0)
        self.assertIs(used_preview, preview)
        self.assertEqual(result["mode"], v1049.registry.IMPORT_COMPARE)

    def test_registry_preview_ui_exposes_compare_snapshot_action(self):
        source = inspect.getsource(v1049)
        self.assertIn("Зберегти знімок без змін", source)
        self.assertIn("Знімок збережено. Робочі поля Taxo не змінювалися.", source)
        self.assertIn("спочатку будуть створені", source)


class DiiaCycleImportFreshnessR9Test(unittest.TestCase):
    def setUp(self):
        self.con = sqlite3.connect(":memory:")
        self.con.row_factory = sqlite3.Row
        self.con.execute(
            """CREATE TABLE employee_registry_imports(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   source_kind TEXT DEFAULT '',
                   source_name TEXT DEFAULT '',
                   file_sha256 TEXT DEFAULT '',
                   imported_at TEXT NOT NULL,
                   total_rows INTEGER DEFAULT 0,
                   mode TEXT DEFAULT 'compare'
               )"""
        )
        diia.ensure_schema_on_connection(self.con)

    def tearDown(self):
        self.con.close()

    def test_current_diia_cycle_rejects_import_older_than_cycle_start(self):
        self.con.execute(
            """INSERT INTO employee_registry_imports(
                   source_kind,source_name,file_sha256,imported_at,total_rows,mode
               ) VALUES(?,?,?,?,?,?)""",
            ("military_registry_personal", "old.xlsx", "old", "2000-01-01T00:00:00", 1, "compare"),
        )
        cycle = diia.start_cycle(self.con, edrpou="12345678", year=2026)
        self.con.commit()

        with self.assertRaisesRegex(ValueError, "до початку поточного циклу Дії"):
            diia.mark_data_received(self.con, cycle["id"])

        current_import_id = self.con.execute(
            """INSERT INTO employee_registry_imports(
                   source_kind,source_name,file_sha256,imported_at,total_rows,mode
               ) VALUES(?,?,?,?,?,?)""",
            (
                "military_registry_personal",
                "current.xlsx",
                "new",
                str(cycle["started_at"]),
                1,
                "compare",
            ),
        ).lastrowid
        marked = diia.mark_data_received(self.con, cycle["id"], import_id=current_import_id)
        self.assertEqual(marked["registry_import_id"], current_import_id)
        self.assertEqual(marked["status"], diia.STATUS_DATA_RECEIVED)



if __name__ == "__main__":
    unittest.main()
