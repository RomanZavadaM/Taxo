# -*- coding: utf-8 -*-
"""10.26-r5: unified catalog reads existing document domains without copying."""
import hashlib
import sqlite3
import tempfile
import unittest
from pathlib import Path

import document_catalog
from correspondence_attachments import add_correspondence_file
from correspondence_service import register_incoming
from document_library_collections import (
    catalog_document_key,
    create_collection,
    document_collection_ids,
    set_document_collections,
)
from workspace import create_workspace_backup_archive, restore_workspace_backup_archive


class R5UnifiedDocumentCatalogTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "workspace"
        data = self.root / "Data"
        data.mkdir(parents=True)
        self.db_path = data / "driver_worktime.sqlite3"
        con = sqlite3.connect(str(self.db_path))
        try:
            con.executescript(
                """
                CREATE TABLE employees (
                    id INTEGER PRIMARY KEY,
                    last_name TEXT DEFAULT '',
                    first_name TEXT DEFAULT '',
                    middle_name TEXT DEFAULT '',
                    personnel_no TEXT DEFAULT ''
                );
                CREATE TABLE employee_documents (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    employee_id INTEGER NOT NULL,
                    doc_type TEXT NOT NULL,
                    series TEXT DEFAULT '',
                    number TEXT DEFAULT '',
                    issue_date TEXT DEFAULT '',
                    expiry_date TEXT DEFAULT '',
                    issuer TEXT DEFAULT '',
                    source_kind TEXT DEFAULT '',
                    source_name TEXT DEFAULT '',
                    file_path TEXT DEFAULT '',
                    notes TEXT DEFAULT '',
                    active INTEGER NOT NULL DEFAULT 1,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );
                CREATE TABLE vehicles (
                    id INTEGER PRIMARY KEY,
                    name TEXT DEFAULT '',
                    plate TEXT DEFAULT '',
                    make_model TEXT DEFAULT ''
                );
                CREATE TABLE vehicle_documents (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    vehicle_id INTEGER NOT NULL,
                    doc_type TEXT NOT NULL,
                    document_no TEXT DEFAULT '',
                    issuer TEXT DEFAULT '',
                    valid_from TEXT DEFAULT '',
                    valid_until TEXT DEFAULT '',
                    copy_path TEXT DEFAULT '',
                    source_path TEXT DEFAULT '',
                    copy_sha256 TEXT DEFAULT '',
                    copy_size INTEGER DEFAULT 0,
                    notes TEXT DEFAULT '',
                    archived INTEGER DEFAULT 0,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );
                """
            )
            con.executemany(
                "INSERT INTO employees(id,last_name,first_name,middle_name,personnel_no) "
                "VALUES(?,?,?,?,?)",
                (
                    (1, "Іваненко", "Іван", "", "001"),
                    (2, "Іваненко", "Іван", "", "002"),
                ),
            )
            con.execute(
                "INSERT INTO vehicles(id,name,plate,make_model) VALUES(?,?,?,?)",
                (11, "Автобус 11", "AA1111AA", "Model X"),
            )
            con.commit()
        finally:
            con.close()

    def _insert_employee_document(self, employee_id, path, number="EMP-1"):
        con = sqlite3.connect(str(self.db_path))
        try:
            cur = con.execute(
                """
                INSERT INTO employee_documents(
                    employee_id,doc_type,series,number,issue_date,expiry_date,
                    issuer,file_path,active,created_at,updated_at
                ) VALUES(?,?,?,?,?,?,?,?,?,?,?)
                """,
                (
                    employee_id, "Посвідчення водія", "AB", number,
                    "2026-11-10", "2030-11-10", "Сервісний центр",
                    path, 1, "2026-11-10T09:00:00", "2026-11-10T09:00:00",
                ),
            )
            con.commit()
            return cur.lastrowid
        finally:
            con.close()

    def _insert_vehicle_document(self, path, sha256, size, number="VEH-1"):
        con = sqlite3.connect(str(self.db_path))
        try:
            cur = con.execute(
                """
                INSERT INTO vehicle_documents(
                    vehicle_id,doc_type,document_no,issuer,valid_from,valid_until,
                    copy_path,copy_sha256,copy_size,archived,created_at,updated_at
                ) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)
                """,
                (
                    11, "insurance", number, "Insurer", "2026-11-15",
                    "2027-11-15", path, sha256, size, 0,
                    "2026-11-15T10:00:00", "2026-11-15T10:00:00",
                ),
            )
            con.commit()
            return cur.lastrowid
        finally:
            con.close()

    def _managed_employee_file(self, name="employee.pdf", payload=b"employee-copy"):
        path = self.root / "Data" / "EmployeeDocuments" / "employee_000001" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(payload)
        return path

    def _managed_vehicle_file(self, name="vehicle.pdf", payload=b"vehicle-copy"):
        path = self.root / "Data" / "VehicleDocuments" / "11" / "insurance" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(payload)
        return path

    def test_reads_employee_vehicle_and_correspondence_as_separate_sources(self):
        employee = self._managed_employee_file()
        employee_id = self._insert_employee_document(
            1, "workspace://Data/EmployeeDocuments/employee_000001/employee.pdf"
        )
        vehicle = self._managed_vehicle_file()
        digest = hashlib.sha256(vehicle.read_bytes()).hexdigest()
        vehicle_id = self._insert_vehicle_document(
            "workspace://Data/VehicleDocuments/11/insurance/vehicle.pdf",
            digest,
            vehicle.stat().st_size,
        )
        letter = register_incoming(
            self.root,
            registration_date="2026-11-20",
            correspondent="ТОВ Приклад",
            subject="Запит документів",
        )
        source = Path(self.temp.name) / "letter.pdf"
        source.write_bytes(b"%PDF-1.4\nsynthetic\n%%EOF\n")
        attachment = add_correspondence_file(
            self.root, letter.correspondence_id, source
        )

        snapshot = document_catalog.read_sources(self.root)
        by_source = {}
        for row in snapshot["rows"]:
            by_source.setdefault(row["source"], []).append(row)

        self.assertEqual(
            by_source["employee_document"][0]["source_id"], employee_id
        )
        self.assertEqual(
            by_source["vehicle_document"][0]["source_id"], vehicle_id
        )
        self.assertEqual(
            by_source["correspondence"][0]["source_id"],
            letter.correspondence_id,
        )
        self.assertEqual(
            by_source["correspondence"][0]["source_callback_args"],
            (letter.correspondence_id,),
        )
        self.assertEqual(
            by_source["employee_document"][0]["source_callback_args"],
            (employee_id,),
        )
        self.assertEqual(
            by_source["vehicle_document"][0]["source_callback_args"],
            (11, vehicle_id),
        )
        self.assertEqual(
            by_source["employee_document"][0]["file_state"], "Копія у workspace"
        )
        self.assertEqual(
            by_source["vehicle_document"][0]["file_sha256"], digest
        )
        self.assertTrue(by_source["correspondence"][0]["file_path"].is_file())
        self.assertEqual(
            by_source["correspondence"][0]["file_sha256"], attachment.sha256
        )

        employee_filtered = document_catalog.paginate_sources(
            snapshot, employee_filter="employee:1"
        )
        self.assertEqual(
            [row["source"] for row in employee_filtered["rows"]],
            ["employee_document"],
        )
        vehicle_filtered = document_catalog.paginate_sources(
            snapshot, vehicle_filter="vehicle:11"
        )
        self.assertEqual(
            [row["source"] for row in vehicle_filtered["rows"]],
            ["vehicle_document"],
        )
        correspondence_filtered = document_catalog.paginate_sources(
            snapshot, source_filter="correspondence"
        )
        self.assertEqual(correspondence_filtered["total"], 1)
        self.assertEqual(
            correspondence_filtered["rows"][0]["title"], "Запит документів"
        )

    def test_duplicate_employee_names_keep_stable_separate_keys(self):
        first = self._insert_employee_document(1, "", number="ONE")
        second = self._insert_employee_document(2, "", number="TWO")
        snapshot = document_catalog.read_sources(self.root)
        rows = [
            row for row in snapshot["rows"]
            if row["source"] == "employee_document"
        ]
        self.assertEqual({row["source_id"] for row in rows}, {first, second})
        self.assertEqual(
            {catalog_document_key(row) for row in rows},
            {"employee_document:%d" % first, "employee_document:%d" % second},
        )
        self.assertEqual(
            {row["employee_refs"][0][0] for row in rows},
            {"employee:1", "employee:2"},
        )

    def test_missing_employee_file_and_vehicle_hash_mismatch_are_visible(self):
        self._insert_employee_document(
            1,
            "workspace://Data/EmployeeDocuments/employee_000001/missing.pdf",
        )
        vehicle = self._managed_vehicle_file(payload=b"actual")
        self._insert_vehicle_document(
            "workspace://Data/VehicleDocuments/11/insurance/vehicle.pdf",
            "0" * 64,
            vehicle.stat().st_size,
        )
        snapshot = document_catalog.read_sources(self.root)
        employee = next(
            row for row in snapshot["rows"]
            if row["source"] == "employee_document"
        )
        vehicle_row = next(
            row for row in snapshot["rows"]
            if row["source"] == "vehicle_document"
        )
        self.assertEqual(employee["file_state"], "Файл не знайдено")
        self.assertIn("SHA256", vehicle_row["file_state"])
        self.assertIsNone(vehicle_row["file_path"])
        self.assertIn(
            "Проблемних копій: 1",
            snapshot["vehicle_document_status"],
        )

    def test_new_source_keys_work_in_my_folders(self):
        folder = create_collection(self.root, "Робочі")
        for key in (
            "correspondence:cr-" + "a" * 32,
            "employee_document:15",
            "vehicle_document:27",
        ):
            set_document_collections(self.root, key, (folder.collection_id,))
            self.assertEqual(
                document_collection_ids(self.root, key),
                (folder.collection_id,),
            )

    def test_full_backup_restore_keeps_all_three_sources(self):
        employee = self._managed_employee_file(payload=b"employee-backup")
        self._insert_employee_document(
            1, "workspace://Data/EmployeeDocuments/employee_000001/employee.pdf"
        )
        vehicle = self._managed_vehicle_file(payload=b"vehicle-backup")
        digest = hashlib.sha256(vehicle.read_bytes()).hexdigest()
        self._insert_vehicle_document(
            "workspace://Data/VehicleDocuments/11/insurance/vehicle.pdf",
            digest,
            vehicle.stat().st_size,
        )
        letter = register_incoming(
            self.root,
            registration_date="2026-11-21",
            correspondent="ТОВ Резерв",
            subject="Backup test",
        )
        source = Path(self.temp.name) / "backup-letter.pdf"
        source.write_bytes(b"%PDF-1.4\nbackup\n%%EOF\n")
        add_correspondence_file(self.root, letter.correspondence_id, source)

        archive = Path(self.temp.name) / "full.zip"
        create_workspace_backup_archive(
            self.root,
            archive,
            app_version="10.26-r5",
            include_vehicle_documents=True,
        )
        restored = Path(self.temp.name) / "restored"
        restore_workspace_backup_archive(archive, restored)
        snapshot = document_catalog.read_sources(restored)
        sources = {row["source"] for row in snapshot["rows"]}
        self.assertTrue(
            {"correspondence", "employee_document", "vehicle_document"}
            <= sources
        )
        for source_name in (
            "correspondence", "employee_document", "vehicle_document"
        ):
            row = next(
                item for item in snapshot["rows"]
                if item["source"] == source_name
            )
            self.assertNotIn("не знайдено", row["file_state"].casefold())
            self.assertNotIn("пошкоджена", row["file_state"].casefold())

    def test_ui_exposes_new_source_filters_and_source_navigation(self):
        ui = (
            Path(__file__).resolve().parents[1]
            / "src" / "taxo" / "document_catalog_ui.py"
        ).read_text("utf-8")
        for text in (
            '"Кореспонденція": "correspondence"',
            '"Документи працівників": "employee_document"',
            '"Документи ТЗ": "vehicle_document"',
            '"source_callback"',
        ):
            self.assertIn(text, ui)
        adapters = (
            Path(__file__).resolve().parents[1]
            / "src" / "taxo" / "document_catalog_sources.py"
        ).read_text("utf-8")
        for callback in (
            '"open_correspondence_center"',
            '"open_employee_document_register"',
            '"open_vehicle_documents_by_id"',
        ):
            self.assertIn(callback, adapters)


if __name__ == "__main__":
    unittest.main()
