# -*- coding: utf-8 -*-
"""Read-only adapters for document sources owned by other Taxo domains.

The unified document catalog must not move, rename, copy, delete or rewrite
source data.  These adapters only normalize already existing correspondence,
employee-document and vehicle-document records into the catalog row contract.
"""
from __future__ import annotations

import hashlib
import sqlite3
from datetime import datetime
from pathlib import Path

from correspondence_attachments import (
    list_correspondence_attachments,
    load_correspondence_file,
)
from correspondence_registry import (
    DIRECTION_INCOMING,
    DIRECTION_OUTGOING,
    list_correspondence,
)
from vehicle_documents import DOCUMENT_TYPES
from workspace import paths_for, resolved_path


CATEGORY_PERSONNEL = "Кадрові"
CATEGORY_OPERATIONAL = "Експлуатаційні"
CATEGORY_UNCLASSIFIED = "Не визначено"

SOURCE_CORRESPONDENCE = "correspondence"
SOURCE_EMPLOYEE_DOCUMENT = "employee_document"
SOURCE_VEHICLE_DOCUMENT = "vehicle_document"
SOURCE_TACHOGRAPH_SCAN = "tachograph_scan"
SOURCE_STOIR_DOCUMENT = "stoir_document"
SOURCE_STOIR_REQUEST_DOCUMENT = "stoir_request_document"

STOIR_DOCUMENT_LABELS = {
    "act": "Акт ТО / ремонту",
    "protocol": "Протокол / висновок",
    "invoice": "Рахунок / накладна",
    "photo": "Фото робіт / стану",
    "other": "Інший документ СТОІР",
}

STOIR_REQUEST_DOCUMENT_LABELS = {
    "defect_act": "Акт / дефектна відомість",
    "photo": "Фото несправності / пошкодження",
    "diagnostic": "Діагностика / висновок",
    "estimate": "Кошторис / рахунок",
    "other": "Інший документ заявки",
}

STOIR_REQUEST_STATUS_LABELS = {
    "open": "Відкрита",
    "in_progress": "У роботі",
    "closed": "Закрита",
}


def _readonly_sqlite_uri(file_uri):
    if file_uri.startswith("file://") and not file_uri.startswith("file:///"):
        file_uri = "file:////" + file_uri[len("file://"):]
    return file_uri + "?mode=ro"


def _open_main_db(root):
    db = Path(root) / "Data" / "driver_worktime.sqlite3"
    if not db.is_file():
        return None
    con = sqlite3.connect(
        _readonly_sqlite_uri(db.resolve().as_uri()),
        uri=True,
        timeout=5,
    )
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA query_only=ON")
    return con


def _open_tacho_db(root):
    db = paths_for(root)["tacho_db"]
    if not db.is_file():
        return None
    con = sqlite3.connect(
        _readonly_sqlite_uri(db.resolve().as_uri()),
        uri=True,
        timeout=5,
    )
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA query_only=ON")
    return con


def _tables(con):
    return {
        str(row[0])
        for row in con.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        ).fetchall()
    }


def _columns(con, table):
    return {
        str(row[1])
        for row in con.execute("PRAGMA table_info(%s)" % table).fetchall()
    }


def _column_expr(alias, columns, name):
    return ("%s.%s" % (alias, name)) if name in columns else "''"


def _normalize_day(value):
    raw = str(value or "").strip()
    if not raw:
        return ""
    for pattern in ("%Y-%m-%d", "%d.%m.%Y"):
        try:
            return datetime.strptime(raw, pattern).date().isoformat()
        except ValueError:
            pass
    return raw


def _sha256_file(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        while True:
            chunk = handle.read(1024 * 1024)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def _managed_file_state(root, raw_path, managed_root, *, expected_size=0, expected_sha256=""):
    """Resolve and verify a source-owned file without changing the source record."""
    raw = str(raw_path or "").strip()
    if not raw:
        return {
            "file_state": "Копію не прикріплено",
            "file_path": None,
            "file_size": 0,
            "file_sha256": "",
        }
    if raw.lower().startswith(("http://", "https://")):
        return {
            "file_state": "Зовнішнє посилання",
            "file_path": None,
            "file_size": 0,
            "file_sha256": "",
        }

    try:
        path = resolved_path(raw, root)
        if path is None:
            raise ValueError("шлях не визначено")
        path = Path(path)
        path.resolve().relative_to(Path(managed_root).resolve())
    except (OSError, RuntimeError, ValueError):
        return {
            "file_state": "Зовнішній шлях",
            "file_path": None,
            "file_size": 0,
            "file_sha256": "",
        }

    if not path.is_file():
        return {
            "file_state": "Файл не знайдено",
            "file_path": None,
            "file_size": 0,
            "file_sha256": "",
        }

    try:
        actual_size = int(path.stat().st_size)
        actual_hash = _sha256_file(path)
    except OSError:
        return {
            "file_state": "Файл не читається",
            "file_path": None,
            "file_size": 0,
            "file_sha256": "",
        }

    if expected_size and int(expected_size) != actual_size:
        return {
            "file_state": "Копія пошкоджена: змінено розмір",
            "file_path": None,
            "file_size": actual_size,
            "file_sha256": actual_hash,
        }
    clean_expected = str(expected_sha256 or "").strip().lower()
    if clean_expected and clean_expected != actual_hash.lower():
        return {
            "file_state": "Копія пошкоджена: SHA256 не збігається",
            "file_path": None,
            "file_size": actual_size,
            "file_sha256": actual_hash,
        }
    return {
        "file_state": "Копія у workspace",
        "file_path": path,
        "file_size": actual_size,
        "file_sha256": actual_hash,
    }


def _employee_label(employee_id, row):
    values = [
        str(row[key] or "").strip()
        for key in ("last_name", "first_name", "middle_name")
        if key in row.keys() and str(row[key] or "").strip()
    ]
    name = " ".join(values) or "Працівник Taxo #%d" % int(employee_id)
    personnel = (
        str(row["personnel_no"] or "").strip()
        if "personnel_no" in row.keys() else ""
    )
    suffix = "таб. № %s" % personnel if personnel else "Taxo #%d" % int(employee_id)
    return "%s · %s" % (name, suffix)


def _vehicle_label(vehicle_id, row):
    values = []
    for key in ("plate", "make_model", "name"):
        if key in row.keys():
            value = str(row[key] or "").strip()
            if value and value not in values:
                values.append(value)
    base = " · ".join(values) or "ТЗ Taxo #%d" % int(vehicle_id)
    return "%s · Taxo #%d" % (base, int(vehicle_id))


def _driver_label(driver_id, row):
    values = [
        str(row[key] or "").strip()
        for key in ("last_name", "first_name", "middle_name")
        if key in row.keys() and str(row[key] or "").strip()
    ]
    name = " ".join(values) or "Водій Taxo #%d" % int(driver_id)
    return "%s · водій #%d" % (name, int(driver_id))


def _tachograph_reference_labels(root):
    """Read display labels only; driver IDs are not treated as employee IDs."""
    drivers, vehicles = {}, {}
    try:
        con = _open_main_db(root)
        if con is None:
            return drivers, vehicles
        try:
            tables = _tables(con)
            if "drivers" in tables:
                for row in con.execute("SELECT * FROM drivers").fetchall():
                    drivers[int(row["id"])] = _driver_label(row["id"], row)
            if "vehicles" in tables:
                for row in con.execute("SELECT * FROM vehicles").fetchall():
                    vehicles[int(row["id"])] = _vehicle_label(row["id"], row)
        finally:
            con.close()
    except (sqlite3.Error, OSError, RuntimeError, ValueError, TypeError):
        return {}, {}
    return drivers, vehicles


def read_correspondence_rows(root):
    """Normalize correspondence records; attachment verification is read-only."""
    try:
        records = list_correspondence(Path(root))
        attachments = list_correspondence_attachments(Path(root))
    except (OSError, RuntimeError, UnicodeError, ValueError) as exc:
        return [], "Кореспонденція: помилка читання — %s" % exc

    by_correspondence = {}
    for attachment in attachments:
        by_correspondence.setdefault(attachment.correspondence_id, []).append(attachment)

    rows = []
    attachment_problems = 0
    for record in records:
        active = by_correspondence.get(record.correspondence_id, [])
        verified_paths = []
        total_size = 0
        single_hash = ""
        problems = 0
        stored_count = 0
        for attachment in active:
            if attachment.source_kind != "stored":
                continue
            stored_count += 1
            try:
                loaded = load_correspondence_file(
                    Path(root), attachment.attachment_id
                )
                verified_paths.append(loaded.path)
                total_size += int(loaded.record.size_bytes)
                if len(active) == 1:
                    single_hash = str(loaded.record.sha256 or "")
            except (OSError, RuntimeError, UnicodeError, ValueError):
                problems += 1
                attachment_problems += 1

        if problems:
            file_state = "Вкладень: %d · проблемних: %d" % (len(active), problems)
        elif active:
            file_state = "Вкладень: %d" % len(active)
        elif record.document_ref:
            file_state = "Посилання на готовий документ"
        else:
            file_state = "Вкладень немає"

        file_path = (
            verified_paths[0]
            if len(active) == 1 and stored_count == 1 and len(verified_paths) == 1
            else None
        )
        direction_label = (
            "Вхідна кореспонденція"
            if record.direction == DIRECTION_INCOMING
            else "Вихідна кореспонденція"
            if record.direction == DIRECTION_OUTGOING
            else "Кореспонденція"
        )
        rows.append({
            "key": (SOURCE_CORRESPONDENCE, record.correspondence_id, 0),
            "source": SOURCE_CORRESPONDENCE,
            "sources": (SOURCE_CORRESPONDENCE,),
            "source_label": "Кореспонденція",
            "source_id": record.correspondence_id,
            "date": _normalize_day(record.registration_date),
            "created_at": str(record.created_at or record.registration_date or ""),
            "number": str(record.registration_number or record.external_number or ""),
            "kind": direction_label,
            "title": str(record.subject or record.summary or ""),
            "person": str(record.correspondent or ""),
            "employee_refs": (),
            "vehicle_refs": (),
            "entity_text": str(record.correspondent or ""),
            "category": CATEGORY_UNCLASSIFIED,
            "file_state": file_state,
            "file_path": file_path,
            "file_size": total_size,
            "file_sha256": single_hash,
            "origin": "correspondence_registry",
            "document_status": str(record.status or ""),
            "revision_label": "",
            "source_callback": "open_correspondence_center",
            "source_callback_args": (record.correspondence_id,),
            "source_document_ref": str(record.document_ref or ""),
        })
    status = "Кореспонденція: %d." % len(rows)
    if attachment_problems:
        status += " Проблемних вкладень: %d." % attachment_problems
    return rows, status


def read_employee_document_rows(root):
    """Read employee_documents without invoking schema writers or copying files."""
    try:
        con = _open_main_db(root)
        if con is None:
            return [], "Документи працівників: база ще не створена."
        try:
            tables = _tables(con)
            if "employee_documents" not in tables:
                return [], "Документи працівників: таблиці ще немає."
            dcols = _columns(con, "employee_documents")
            ecols = _columns(con, "employees") if "employees" in tables else set()
            select = [
                "d.id", "d.employee_id",
                _column_expr("d", dcols, "doc_type"),
                _column_expr("d", dcols, "series"),
                _column_expr("d", dcols, "number"),
                _column_expr("d", dcols, "issue_date"),
                _column_expr("d", dcols, "expiry_date"),
                _column_expr("d", dcols, "issuer"),
                _column_expr("d", dcols, "file_path"),
                _column_expr("d", dcols, "active"),
                _column_expr("d", dcols, "created_at"),
                _column_expr("d", dcols, "updated_at"),
            ]
            if ecols:
                select.extend(
                    _column_expr("e", ecols, name)
                    for name in ("last_name", "first_name", "middle_name", "personnel_no")
                )
                join = " LEFT JOIN employees e ON e.id=d.employee_id"
            else:
                select.extend(["''", "''", "''", "''"])
                join = ""
            raw = con.execute(
                "SELECT " + ",".join(select)
                + " FROM employee_documents d" + join + " ORDER BY d.id"
            ).fetchall()
        finally:
            con.close()
    except (sqlite3.Error, OSError, RuntimeError, ValueError) as exc:
        return [], "Документи працівників: помилка читання — %s" % exc

    managed_root = paths_for(root)["employee_documents"]
    rows = []
    problems = 0
    for item in raw:
        # The select order above is intentionally stable for old databases.
        data = {
            "id": item[0], "employee_id": item[1], "doc_type": item[2],
            "series": item[3], "number": item[4], "issue_date": item[5],
            "expiry_date": item[6], "issuer": item[7], "file_path": item[8],
            "active": item[9], "created_at": item[10], "updated_at": item[11],
            "last_name": item[12], "first_name": item[13],
            "middle_name": item[14], "personnel_no": item[15],
        }
        label = _employee_label(data["employee_id"], _DictRow(data))
        file_info = _managed_file_state(
            root, data["file_path"], managed_root
        )
        if file_info["file_state"] in {
            "Файл не знайдено", "Файл не читається",
            "Копія пошкоджена: змінено розмір",
            "Копія пошкоджена: SHA256 не збігається",
        }:
            problems += 1
        series_number = " ".join(
            value for value in (
                str(data["series"] or "").strip(),
                str(data["number"] or "").strip(),
            ) if value
        )
        kind = str(data["doc_type"] or "").strip() or "Документ працівника"
        rows.append({
            "key": (SOURCE_EMPLOYEE_DOCUMENT, str(data["id"]), 0),
            "source": SOURCE_EMPLOYEE_DOCUMENT,
            "sources": (SOURCE_EMPLOYEE_DOCUMENT,),
            "source_label": "Документ працівника",
            "source_id": int(data["id"]),
            "date": _normalize_day(data["issue_date"]),
            "created_at": str(data["created_at"] or data["issue_date"] or ""),
            "number": series_number,
            "kind": kind,
            "title": kind,
            "person": label,
            "employee_refs": (("employee:%d" % int(data["employee_id"]), label),),
            "vehicle_refs": (),
            "entity_text": label,
            "category": CATEGORY_PERSONNEL,
            "origin": "employee_documents",
            "document_status": "Чинний" if int(data["active"] or 0) else "Архівний",
            "revision_label": "",
            "source_callback": "open_employee_document_register",
            "source_callback_args": (int(data["id"]),),
            "expiry_date": _normalize_day(data["expiry_date"]),
            "issuer": str(data["issuer"] or ""),
            **file_info,
        })
    status = "Документи працівників: %d." % len(rows)
    if problems:
        status += " Проблемних копій: %d." % problems
    return rows, status


class _DictRow(dict):
    """Tiny mapping with sqlite.Row-compatible keys() for label helpers."""


def read_vehicle_document_rows(root):
    """Read vehicle_documents and verify Taxo-owned copies against stored hashes."""
    try:
        con = _open_main_db(root)
        if con is None:
            return [], "Документи ТЗ: база ще не створена."
        try:
            tables = _tables(con)
            if "vehicle_documents" not in tables:
                return [], "Документи ТЗ: таблиці ще немає."
            dcols = _columns(con, "vehicle_documents")
            vcols = _columns(con, "vehicles") if "vehicles" in tables else set()
            select = [
                "d.id", "d.vehicle_id",
                _column_expr("d", dcols, "doc_type"),
                _column_expr("d", dcols, "document_no"),
                _column_expr("d", dcols, "issuer"),
                _column_expr("d", dcols, "valid_from"),
                _column_expr("d", dcols, "valid_until"),
                _column_expr("d", dcols, "copy_path"),
                _column_expr("d", dcols, "copy_sha256"),
                _column_expr("d", dcols, "copy_size"),
                _column_expr("d", dcols, "archived"),
                _column_expr("d", dcols, "created_at"),
                _column_expr("d", dcols, "updated_at"),
            ]
            if vcols:
                select.extend(
                    _column_expr("v", vcols, name)
                    for name in ("plate", "make_model", "name")
                )
                join = " LEFT JOIN vehicles v ON v.id=d.vehicle_id"
            else:
                select.extend(["''", "''", "''"])
                join = ""
            raw = con.execute(
                "SELECT " + ",".join(select)
                + " FROM vehicle_documents d" + join + " ORDER BY d.id"
            ).fetchall()
        finally:
            con.close()
    except (sqlite3.Error, OSError, RuntimeError, ValueError) as exc:
        return [], "Документи ТЗ: помилка читання — %s" % exc

    managed_root = paths_for(root)["vehicle_documents"]
    rows = []
    problems = 0
    for item in raw:
        data = {
            "id": item[0], "vehicle_id": item[1], "doc_type": item[2],
            "document_no": item[3], "issuer": item[4], "valid_from": item[5],
            "valid_until": item[6], "copy_path": item[7],
            "copy_sha256": item[8], "copy_size": item[9],
            "archived": item[10], "created_at": item[11], "updated_at": item[12],
            "plate": item[13], "make_model": item[14], "name": item[15],
        }
        label = _vehicle_label(data["vehicle_id"], _DictRow(data))
        file_info = _managed_file_state(
            root,
            data["copy_path"],
            managed_root,
            expected_size=int(data["copy_size"] or 0),
            expected_sha256=str(data["copy_sha256"] or ""),
        )
        if file_info["file_state"] in {
            "Файл не знайдено", "Файл не читається",
            "Копія пошкоджена: змінено розмір",
            "Копія пошкоджена: SHA256 не збігається",
        }:
            problems += 1
        kind = DOCUMENT_TYPES.get(
            str(data["doc_type"] or ""),
            str(data["doc_type"] or "").strip() or "Документ ТЗ",
        )
        rows.append({
            "key": (SOURCE_VEHICLE_DOCUMENT, str(data["id"]), 0),
            "source": SOURCE_VEHICLE_DOCUMENT,
            "sources": (SOURCE_VEHICLE_DOCUMENT,),
            "source_label": "Документ ТЗ",
            "source_id": int(data["id"]),
            "date": _normalize_day(data["valid_from"]),
            "created_at": str(data["created_at"] or data["valid_from"] or ""),
            "number": str(data["document_no"] or ""),
            "kind": kind,
            "title": kind,
            "person": label,
            "employee_refs": (),
            "vehicle_refs": (("vehicle:%d" % int(data["vehicle_id"]), label),),
            "entity_text": label,
            "category": CATEGORY_OPERATIONAL,
            "origin": "vehicle_documents",
            "document_status": "Архівний" if int(data["archived"] or 0) else "Чинний",
            "revision_label": "",
            "source_callback": "open_vehicle_documents_by_id",
            "source_callback_args": (
                int(data["vehicle_id"]), int(data["id"])
            ),
            "valid_until": _normalize_day(data["valid_until"]),
            "issuer": str(data["issuer"] or ""),
            **file_info,
        })
    status = "Документи ТЗ: %d." % len(rows)
    if problems:
        status += " Проблемних копій: %d." % problems
    return rows, status



def read_tachograph_scan_rows(root):
    """Index Taxo-owned tachograph scans without copying or changing source data."""
    try:
        con = _open_tacho_db(root)
        if con is None:
            return [], "Тахографічні скани: база ще не створена."
        try:
            if "discs" not in _tables(con):
                return [], "Тахографічні скани: таблиці ще немає."
            raw = con.execute("SELECT * FROM discs ORDER BY id").fetchall()
        finally:
            con.close()
    except (sqlite3.Error, OSError, RuntimeError, ValueError) as exc:
        return [], "Тахографічні скани: помилка читання — %s" % exc

    drivers, vehicles = _tachograph_reference_labels(root)
    managed_root = paths_for(root)["tacho_scans"]
    rows = []
    problems = 0
    for item in raw:
        keys = set(item.keys())
        disc_id = int(item["id"])
        raw_path = str(item["source_path"] or "") if "source_path" in keys else ""
        file_info = _managed_file_state(root, raw_path, managed_root)
        if file_info["file_path"] is None:
            problems += 1

        driver_id = int(item["driver_id"]) if "driver_id" in keys and item["driver_id"] is not None else None
        vehicle_id = int(item["vehicle_id"]) if "vehicle_id" in keys and item["vehicle_id"] is not None else None
        driver_label = drivers.get(driver_id, "Водій Taxo #%d" % driver_id) if driver_id else ""
        vehicle_label = vehicles.get(vehicle_id, "ТЗ Taxo #%d" % vehicle_id) if vehicle_id else ""
        scan_name = str(item["scan_name"] or "") if "scan_name" in keys else ""
        disc_no = str(item["disc_no"] or "") if "disc_no" in keys else ""
        title = scan_name or "Тахографічний скан #%d" % disc_id
        if disc_no:
            title += " — шайба №%s" % disc_no
        entity_text = " · ".join(value for value in (driver_label, vehicle_label) if value)

        rows.append({
            "key": (SOURCE_TACHOGRAPH_SCAN, str(disc_id), 0),
            "source": SOURCE_TACHOGRAPH_SCAN,
            "sources": (SOURCE_TACHOGRAPH_SCAN,),
            "source_label": "Тахограф",
            "source_id": disc_id,
            "date": _normalize_day(item["disc_date"] if "disc_date" in keys else ""),
            "created_at": str(item["created_at"] or "") if "created_at" in keys else "",
            "number": disc_no,
            "kind": "Скан тахокарти",
            "title": title,
            "person": driver_label,
            "employee_refs": (),
            "vehicle_refs": ((("vehicle:%d" % vehicle_id), vehicle_label),) if vehicle_id else (),
            "entity_text": entity_text,
            "category": "Експлуатаційні",
            "origin": "tachograph.discs",
            "document_status": str(item["status"] or "") if "status" in keys else "",
            "revision_label": "",
            "source_callback": "open_tachograph_disc_by_id",
            "source_callback_args": (disc_id,),
            **file_info,
        })
    status = "Тахографічні скани: %d." % len(rows)
    if problems:
        status += " Проблемних файлів: %d." % problems
    return rows, status


def read_stoir_document_rows(root):
    """Read STOIR-owned event documents without changing their source records."""
    try:
        con = _open_main_db(root)
        if con is None:
            return [], "Документи СТОІР: база ще не створена."
        try:
            tables = _tables(con)
            if "vehicle_maintenance_documents" not in tables:
                return [], "Документи СТОІР: таблиці ще немає."
            if "vehicle_maintenance_events" not in tables:
                return [], "Документи СТОІР: немає реєстру подій."
            raw = con.execute(
                """
                SELECT d.*, e.event_date, e.event_type, e.description
                FROM vehicle_maintenance_documents d
                LEFT JOIN vehicle_maintenance_events e ON e.id=d.event_id
                ORDER BY d.id
                """
            ).fetchall()
            vehicle_labels = {}
            if "vehicles" in tables:
                for vehicle in con.execute("SELECT * FROM vehicles").fetchall():
                    vehicle_labels[int(vehicle["id"])] = _vehicle_label(
                        vehicle["id"], vehicle
                    )
        finally:
            con.close()
    except (sqlite3.Error, OSError, RuntimeError, ValueError, TypeError) as exc:
        return [], "Документи СТОІР: помилка читання — %s" % exc

    managed_root = Path(root) / "Data" / "STOIRDocuments"
    rows = []
    problems = 0
    for item in raw:
        file_info = _managed_file_state(
            root,
            item["stored_path"],
            managed_root,
            expected_size=int(item["size_bytes"] or 0),
            expected_sha256=str(item["sha256"] or ""),
        )
        if file_info["file_path"] is None:
            problems += 1
        vehicle_id = int(item["vehicle_id"])
        event_id = int(item["event_id"])
        document_id = int(item["id"])
        vehicle_label = vehicle_labels.get(
            vehicle_id, "ТЗ Taxo #%d" % vehicle_id
        )
        kind_key = str(item["document_kind"] or "other")
        kind_label = STOIR_DOCUMENT_LABELS.get(
            kind_key, STOIR_DOCUMENT_LABELS["other"]
        )
        event_type = str(item["event_type"] or "").strip()
        event_description = str(item["description"] or "").strip()
        title = str(item["title"] or "").strip() or str(item["original_name"] or "")
        if event_description:
            entity_text = "%s %s %s" % (
                vehicle_label, event_type, event_description
            )
        else:
            entity_text = "%s %s" % (vehicle_label, event_type)
        rows.append({
            "key": (SOURCE_STOIR_DOCUMENT, str(document_id), 0),
            "source": SOURCE_STOIR_DOCUMENT,
            "sources": (SOURCE_STOIR_DOCUMENT,),
            "source_label": "Документ СТОІР",
            "source_id": document_id,
            "date": _normalize_day(item["event_date"]),
            "created_at": str(item["created_at"] or item["event_date"] or ""),
            "number": "",
            "kind": kind_label,
            "title": title,
            "person": vehicle_label,
            "employee_refs": (),
            "vehicle_refs": (("vehicle:%d" % vehicle_id, vehicle_label),),
            "entity_text": entity_text,
            "category": CATEGORY_OPERATIONAL,
            "origin": "vehicle_maintenance_documents",
            "document_status": (
                "Архівний" if int(item["archived"] or 0) else "Збережений"
            ),
            "revision_label": "",
            "source_callback": "open_vehicle_maintenance",
            "source_callback_args": (vehicle_id, event_id),
            "stoir_event_id": event_id,
            "original_name": str(item["original_name"] or ""),
            **file_info,
        })
    status = "Документи СТОІР: %d." % len(rows)
    if problems:
        status += " Проблемних файлів: %d." % problems
    return rows, status


def read_stoir_request_document_rows(root):
    """Read request-owned STOIR files without changing their source records."""
    try:
        con = _open_main_db(root)
        if con is None:
            return [], "Документи заявок СТОІР: база ще не створена."
        try:
            tables = _tables(con)
            if "vehicle_repair_request_documents" not in tables:
                return [], "Документи заявок СТОІР: таблиці ще немає."
            if "vehicle_repair_requests" not in tables:
                return [], "Документи заявок СТОІР: немає реєстру заявок."
            raw = con.execute(
                """
                SELECT d.*, r.reported_at, r.defect, r.priority, r.status, r.resolution
                FROM vehicle_repair_request_documents d
                LEFT JOIN vehicle_repair_requests r ON r.id=d.request_id
                ORDER BY d.id
                """
            ).fetchall()
            vehicle_labels = {}
            if "vehicles" in tables:
                for vehicle in con.execute("SELECT * FROM vehicles").fetchall():
                    vehicle_labels[int(vehicle["id"])] = _vehicle_label(
                        vehicle["id"], vehicle
                    )
        finally:
            con.close()
    except (sqlite3.Error, OSError, RuntimeError, ValueError, TypeError) as exc:
        return [], "Документи заявок СТОІР: помилка читання — %s" % exc

    managed_root = Path(root) / "Data" / "STOIRDocuments"
    rows = []
    problems = 0
    for item in raw:
        file_info = _managed_file_state(
            root,
            item["stored_path"],
            managed_root,
            expected_size=int(item["size_bytes"] or 0),
            expected_sha256=str(item["sha256"] or ""),
        )
        if file_info["file_path"] is None:
            problems += 1
        vehicle_id = int(item["vehicle_id"])
        request_id = int(item["request_id"])
        document_id = int(item["id"])
        vehicle_label = vehicle_labels.get(
            vehicle_id, "ТЗ Taxo #%d" % vehicle_id
        )
        kind_key = str(item["document_kind"] or "other")
        kind_label = STOIR_REQUEST_DOCUMENT_LABELS.get(
            kind_key, STOIR_REQUEST_DOCUMENT_LABELS["other"]
        )
        defect = str(item["defect"] or "").strip()
        title = str(item["title"] or "").strip() or str(item["original_name"] or "")
        entity_text = "%s заявка #%d %s" % (
            vehicle_label, request_id, defect
        )
        rows.append({
            "key": (SOURCE_STOIR_REQUEST_DOCUMENT, str(document_id), 0),
            "source": SOURCE_STOIR_REQUEST_DOCUMENT,
            "sources": (SOURCE_STOIR_REQUEST_DOCUMENT,),
            "source_label": "Документ заявки СТОІР",
            "source_id": document_id,
            "date": _normalize_day(str(item["reported_at"] or "")[:10]),
            "created_at": str(item["created_at"] or item["reported_at"] or ""),
            "number": str(request_id),
            "kind": kind_label,
            "title": title,
            "person": vehicle_label,
            "employee_refs": (),
            "vehicle_refs": (("vehicle:%d" % vehicle_id, vehicle_label),),
            "entity_text": entity_text,
            "category": CATEGORY_OPERATIONAL,
            "origin": "vehicle_repair_request_documents",
            "document_status": (
                "Архівний" if int(item["archived"] or 0)
                else STOIR_REQUEST_STATUS_LABELS.get(
                    str(item["status"] or ""),
                    str(item["status"] or "Збережений"),
                )
            ),
            "revision_label": "",
            "source_callback": "open_vehicle_maintenance",
            "source_callback_args": (vehicle_id, None, request_id),
            "stoir_request_id": request_id,
            "original_name": str(item["original_name"] or ""),
            **file_info,
        })
    status = "Документи заявок СТОІР: %d." % len(rows)
    if problems:
        status += " Проблемних файлів: %d." % problems
    return rows, status


def read_additional_catalog_sources(root):
    """Return all non-Paper/Vault/Order sources as one normalized snapshot part."""
    correspondence, correspondence_status = read_correspondence_rows(root)
    employees, employee_status = read_employee_document_rows(root)
    vehicles, vehicle_status = read_vehicle_document_rows(root)
    tachograph, tachograph_status = read_tachograph_scan_rows(root)
    stoir, stoir_status = read_stoir_document_rows(root)
    stoir_requests, stoir_request_status = read_stoir_request_document_rows(root)
    return {
        "rows": (
            correspondence + employees + vehicles + tachograph
            + stoir + stoir_requests
        ),
        "correspondence_status": correspondence_status,
        "employee_document_status": employee_status,
        "vehicle_document_status": vehicle_status,
        "tachograph_scan_status": tachograph_status,
        "stoir_document_status": stoir_status,
        "stoir_request_document_status": stoir_request_status,
    }
