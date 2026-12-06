# -*- coding: utf-8 -*-
"""10.26-r7 — read-only tachograph scans in the unified document catalog."""
from __future__ import annotations

import hashlib
import sqlite3
import tempfile
import unittest
from pathlib import Path

import document_catalog
from document_library_collections import create_collection, document_collection_ids, set_document_collections
import main
import tachograph
from workspace import create_workspace_backup_archive, restore_workspace_backup_archive

ROOT = Path(__file__).resolve().parents[1]


class _FakeTree:
    def __init__(self):
        self.selected = None
        self.focused = None
        self.seen = None

    def exists(self, iid):
        return str(iid) == "7"

    def selection_set(self, iid):
        self.selected = str(iid)

    def focus(self, iid):
        self.focused = str(iid)

    def see(self, iid):
        self.seen = str(iid)


class R7TachographCatalogSourceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "workspace"
        data = self.root / "Data"
        scans = data / "TachographScans"
        scans.mkdir(parents=True)

        con = sqlite3.connect(str(data / "driver_worktime.sqlite3"))
        try:
            con.executescript(
                """
                CREATE TABLE drivers (
                    id INTEGER PRIMARY KEY,
                    last_name TEXT DEFAULT '',
                    first_name TEXT DEFAULT '',
                    middle_name TEXT DEFAULT '',
                    active INTEGER DEFAULT 1
                );
                CREATE TABLE vehicles (
                    id INTEGER PRIMARY KEY,
                    name TEXT DEFAULT '',
                    plate TEXT DEFAULT '',
                    make_model TEXT DEFAULT '',
                    active INTEGER DEFAULT 1
                );
                INSERT INTO drivers(id,last_name,first_name,active)
                VALUES(3,'Коваль','Олег',1);
                INSERT INTO vehicles(id,name,plate,make_model,active)
                VALUES(11,'Автобус 11','AA1111AA','Model X',1);
                """
            )
            con.commit()
        finally:
            con.close()

        self.scan = scans / "disc-7.jpg"
        self.scan.write_bytes(b"synthetic-tachograph-scan")
        self.tacho_db = data / "tachograph_test.sqlite3"
        con = sqlite3.connect(str(self.tacho_db))
        try:
            con.executescript(
                """
                CREATE TABLE discs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    source_path TEXT NOT NULL,
                    scan_name TEXT NOT NULL,
                    disc_no INTEGER DEFAULT 1,
                    driver_id INTEGER,
                    vehicle_id INTEGER,
                    disc_date TEXT DEFAULT '',
                    cx REAL DEFAULT 0,
                    cy REAL DEFAULT 0,
                    radius REAL DEFAULT 0,
                    rotation_deg REAL DEFAULT 0,
                    status TEXT DEFAULT 'Новий',
                    notes TEXT DEFAULT '',
                    created_at TEXT NOT NULL
                );
                INSERT INTO discs(
                    id,source_path,scan_name,disc_no,driver_id,vehicle_id,
                    disc_date,status,created_at
                ) VALUES(
                    7,'workspace://Data/TachographScans/disc-7.jpg','disc-7.jpg',
                    2,3,11,'2026-11-29','Перевірено','2026-11-29T10:00:00'
                );
                """
            )
            con.commit()
        finally:
            con.close()

    def test_candidate_identity_keeps_stable_r4(self):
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

    def test_catalog_reads_exact_owned_scan_without_writing_or_copying(self):
        before_db = hashlib.sha256(self.tacho_db.read_bytes()).hexdigest()
        before_scan = hashlib.sha256(self.scan.read_bytes()).hexdigest()
        snapshot = document_catalog.read_sources(self.root)
        row = next(
            item for item in snapshot["rows"]
            if item["source"] == "tachograph_scan"
        )

        self.assertEqual(row["source_id"], 7)
        self.assertEqual(row["key"], ("tachograph_scan", "7", 0))
        self.assertEqual(row["file_path"], self.scan)
        self.assertEqual(row["file_sha256"], before_scan)
        self.assertEqual(row["source_callback"], "open_tachograph_disc_by_id")
        self.assertEqual(row["source_callback_args"], (7,))
        self.assertEqual(row["vehicle_refs"][0][0], "vehicle:11")
        self.assertIn("Коваль Олег", row["person"])
        self.assertIn(
            "Тахографічні скани: 1.", snapshot["tachograph_scan_status"]
        )
        self.assertEqual(
            hashlib.sha256(self.tacho_db.read_bytes()).hexdigest(), before_db
        )
        self.assertEqual(
            hashlib.sha256(self.scan.read_bytes()).hexdigest(), before_scan
        )
        self.assertFalse((self.root / "Data" / "PaperDocuments").exists())
        self.assertFalse((self.root / "Data" / "DocumentVault").exists())

    def test_catalog_rejects_tachograph_path_outside_owned_tree(self):
        outside = Path(self.temp.name) / "outside.jpg"
        outside.write_bytes(b"outside")
        con = sqlite3.connect(str(self.tacho_db))
        try:
            con.execute(
                "UPDATE discs SET source_path=? WHERE id=7", (str(outside),)
            )
            con.commit()
        finally:
            con.close()
        row = next(
            item for item in document_catalog.read_sources(self.root)["rows"]
            if item["source"] == "tachograph_scan"
        )
        self.assertEqual(row["file_state"], "Зовнішній шлях")
        self.assertIsNone(row["file_path"])

    def test_tachograph_source_keeps_stable_my_folder_membership(self):
        folder = create_collection(self.root, "Тахограф")
        set_document_collections(self.root, "tachograph_scan:7", (folder.collection_id,))
        self.assertEqual(
            document_collection_ids(self.root, "tachograph_scan:7"),
            (folder.collection_id,),
        )

    def test_source_focus_uses_stable_id_and_disables_legacy_recognition(self):
        module = object.__new__(tachograph.TachographModule)
        module.tree = _FakeTree()
        module.catalog_collapsed = False
        calls = []
        module.load = lambda: calls.append(("load",))
        module.select = lambda allow_legacy_recognition=True: calls.append(
            ("select", allow_legacy_recognition)
        )

        self.assertTrue(module.focus_disc(7))
        self.assertEqual(module.tree.selected, "7")
        self.assertEqual(module.tree.focused, "7")
        self.assertEqual(module.tree.seen, "7")
        self.assertEqual(calls, [("load",), ("select", False)])

    def test_app_source_navigation_opens_tachograph_tab_then_exact_disc(self):
        class Module:
            def __init__(self):
                self.ids = []

            def focus_disc(self, disc_id):
                self.ids.append(disc_id)
                return True

        class Host:
            tab_tacho = object()

            def __init__(self):
                self.tacho_module = Module()
                self.tabs = []

            def show_tab(self, tab):
                self.tabs.append(tab)

        host = Host()
        self.assertTrue(main.App.open_tachograph_disc_by_id(host, 7))
        self.assertEqual(host.tabs, [host.tab_tacho])
        self.assertEqual(host.tacho_module.ids, [7])

    def test_full_backup_restore_preserves_tacho_db_and_scan_source(self):
        archive = Path(self.temp.name) / "full.zip"
        create_workspace_backup_archive(
            self.root,
            archive,
            app_version="10.27-r2",
            include_tacho_scans=True,
        )
        restored = Path(self.temp.name) / "restored"
        restore_workspace_backup_archive(archive, restored)
        row = next(
            item for item in document_catalog.read_sources(restored)["rows"]
            if item["source"] == "tachograph_scan"
        )
        self.assertEqual(row["source_id"], 7)
        self.assertTrue(row["file_path"].is_file())
        self.assertEqual(
            row["file_path"].read_bytes(), b"synthetic-tachograph-scan"
        )

    def test_ui_exposes_tachograph_source_and_separates_actions(self):
        ui = (
            ROOT / "src" / "taxo" / "document_catalog_ui.py"
        ).read_text("utf-8")
        self.assertIn('"Тахографічні скани": "tachograph_scan"', ui)
        self.assertIn('"tachograph_scan"', ui)
        self.assertIn("open_source_record", ui)
        self.assertIn("open_selected", ui)


if __name__ == "__main__":
    unittest.main()
