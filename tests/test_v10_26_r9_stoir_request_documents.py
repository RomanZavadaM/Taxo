# -*- coding: utf-8 -*-
"""10.27-r2 — real files attached to exact STOIR repair requests."""
from __future__ import annotations

import hashlib
import sqlite3
import tempfile
import unittest
from pathlib import Path

import document_catalog
import main
import stoir_request_documents
import vehicle_maintenance
from document_library_collections import (
    create_collection,
    document_collection_ids,
    set_document_collections,
)
from workspace import (
    create_workspace_backup_archive,
    ensure_workspace,
    restore_workspace_backup_archive,
)

ROOT = Path(__file__).resolve().parents[1]


class R9StoirRequestDocumentTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "workspace"
        ensure_workspace(self.root)
        self.db = self.root / "Data" / "driver_worktime.sqlite3"

        tacho_db = self.root / "Data" / "tachograph_test.sqlite3"
        tacho_con = sqlite3.connect(str(tacho_db))
        try:
            tacho_con.execute("CREATE TABLE discs(id INTEGER PRIMARY KEY)")
            tacho_con.commit()
        finally:
            tacho_con.close()

        con = sqlite3.connect(str(self.db))
        con.row_factory = sqlite3.Row
        try:
            con.executescript(
                """
                CREATE TABLE vehicles (
                    id INTEGER PRIMARY KEY,
                    name TEXT DEFAULT '',
                    plate TEXT DEFAULT '',
                    make_model TEXT DEFAULT '',
                    active INTEGER DEFAULT 1
                );
                INSERT INTO vehicles(id,name,plate,make_model,active)
                VALUES(11,'Автобус 11','AA1111AA','Model X',1);
                """
            )
            vehicle_maintenance.ensure_schema_on_connection(con)
            self.request_id = int(vehicle_maintenance.create_repair_request(
                con,
                11,
                "Пошкоджено праве дзеркало",
                priority="high",
                reporter="Водій",
                assignee="Майстер",
                reported_at="2026-12-01T08:15:00",
            ))
            stoir_request_documents.ensure_schema_on_connection(con)
            con.commit()
        finally:
            con.close()

        self.source = Path(self.temp.name) / "damage-photo.jpg"
        self.payload = b"\xff\xd8\xff\xe0request-photo\xff\xd9"
        self.source.write_bytes(self.payload)
        self.record = stoir_request_documents.add_request_document(
            self.root,
            self.request_id,
            self.source,
            document_kind="photo",
            title="Фото пошкодження до ремонту",
        )

    def test_candidate_identity_keeps_stable_r4(self):
        self.assertEqual(main.APP_VERSION, "10.28-r9")
        self.assertEqual(
            (ROOT / "VERSION.txt").read_text("utf-8"),
            "Version: 10.28-r8\n",
            "Version: 10.28-r9\n",
        )
        self.assertEqual(
            (ROOT / ".release" / "stable-current").read_text("utf-8"),
            "10.28-r3\n",
        )

    def test_request_file_is_managed_and_original_is_untouched(self):
        self.assertTrue(
            self.record.stored_path.startswith(
                "workspace://Data/STOIRDocuments/request_"
            )
        )
        self.assertEqual(self.source.read_bytes(), self.payload)
        loaded = stoir_request_documents.load_request_document(
            self.root, self.record.document_id
        )
        self.assertEqual(loaded.path.read_bytes(), self.payload)
        self.assertEqual(
            loaded.record.sha256, hashlib.sha256(self.payload).hexdigest()
        )

        loaded.path.write_bytes(self.payload + b"tampered")
        with self.assertRaisesRegex(ValueError, "Розмір|SHA-256"):
            stoir_request_documents.load_request_document(
                self.root, self.record.document_id
            )

    def test_catalog_is_read_only_and_navigates_exact_request(self):
        before_db = hashlib.sha256(self.db.read_bytes()).hexdigest()
        snapshot = document_catalog.read_sources(self.root)
        row = next(
            item for item in snapshot["rows"]
            if item["source"] == "stoir_request_document"
        )
        self.assertEqual(row["source_id"], self.record.document_id)
        self.assertEqual(
            row["key"],
            ("stoir_request_document", str(self.record.document_id), 0),
        )
        self.assertEqual(row["source_callback"], "open_vehicle_maintenance")
        self.assertEqual(
            row["source_callback_args"], (11, None, self.request_id)
        )
        self.assertEqual(row["vehicle_refs"][0][0], "vehicle:11")
        self.assertEqual(row["kind"], "Фото несправності / пошкодження")
        self.assertEqual(row["file_state"], "Копія у workspace")
        self.assertIn(
            "Документи заявок СТОІР: 1.",
            snapshot["stoir_request_document_status"],
        )
        self.assertEqual(
            hashlib.sha256(self.db.read_bytes()).hexdigest(), before_db
        )

    def test_my_folders_accepts_request_document_key(self):
        folder = create_collection(self.root, "Несправності")
        key = "stoir_request_document:%d" % self.record.document_id
        set_document_collections(self.root, key, (folder.collection_id,))
        self.assertEqual(
            document_collection_ids(self.root, key),
            (folder.collection_id,),
        )

    def test_default_full_backup_restores_request_document(self):
        archive = Path(self.temp.name) / "backup.zip"
        create_workspace_backup_archive(
            self.root,
            archive,
            app_version="10.27-r2",
        )
        target = Path(self.temp.name) / "restored"
        restore_workspace_backup_archive(archive, target)
        loaded = stoir_request_documents.load_request_document(
            target, self.record.document_id
        )
        self.assertEqual(loaded.path.read_bytes(), self.payload)

    def test_generated_output_is_still_not_a_catalog_source(self):
        output = self.root / "Output" / "Waybills"
        output.mkdir(parents=True, exist_ok=True)
        generated = output / "generated-waybill.pdf"
        generated.write_bytes(b"%PDF-1.4\ngenerated\n%%EOF\n")
        rows = document_catalog.read_sources(self.root)["rows"]
        self.assertFalse(
            any(
                row.get("file_path") == generated
                or row.get("source") == "waybill_output"
                for row in rows
            )
        )

    def test_maintenance_ui_delegates_file_dialogs_to_module(self):
        ui = (ROOT / "src" / "taxo" / "vehicle_maintenance_ui.py").read_text("utf-8")
        dialogs = (ROOT / "src" / "taxo" / "stoir_documents_ui.py").read_text("utf-8")
        layers = (ROOT / "src" / "taxo" / "feature_layers.py").read_text("utf-8")
        catalog_ui = (ROOT / "src" / "taxo" / "document_catalog_ui.py").read_text("utf-8")

        self.assertIn("import stoir_documents_ui as stoir_docs_ui", ui)
        self.assertNotIn("askopenfilename(", ui)
        self.assertIn('text="Фото / документи…"', ui)
        self.assertIn("open_request_documents_dialog", dialogs)
        self.assertIn("v1026-r9-stoir-request-documents", layers)
        self.assertIn(
            '"Документи заявок СТОІР": "stoir_request_document"',
            catalog_ui,
        )


if __name__ == "__main__":
    unittest.main()
