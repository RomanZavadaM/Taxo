# -*- coding: utf-8 -*-
"""Managed files attached to exact STOIR repair/defect requests."""
from __future__ import annotations

import hashlib
import os
import shutil
import sqlite3
import uuid
import zipfile
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from workspace import paths_for, resolved_path, stored_path

STORE_NAME = "STOIRDocuments"
MAX_FILE_BYTES = 256 * 1024 * 1024

DOCUMENT_KINDS = {
    "defect_act": "Акт / дефектна відомість",
    "photo": "Фото несправності / пошкодження",
    "diagnostic": "Діагностика / висновок",
    "estimate": "Кошторис / рахунок",
    "other": "Інший документ заявки",
}

_SOURCE_SUFFIXES = {
    ".pdf": ("pdf", "application/pdf"),
    ".jpg": ("jpg", "image/jpeg"),
    ".jpeg": ("jpg", "image/jpeg"),
    ".png": ("png", "image/png"),
    ".tif": ("tiff", "image/tiff"),
    ".tiff": ("tiff", "image/tiff"),
    ".docx": ("docx", "application/vnd.openxmlformats-officedocument.wordprocessingml.document"),
}


@dataclass(frozen=True)
class RequestDocumentRecord:
    document_id: int
    request_id: int
    vehicle_id: int
    document_kind: str
    title: str
    original_name: str
    stored_path: str
    source_path: str
    size_bytes: int
    sha256: str
    archived: bool
    created_at: str
    updated_at: str


@dataclass(frozen=True)
class RequestDocumentObject:
    record: RequestDocumentRecord
    path: Path


def _now_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _db_path(workspace_root):
    return paths_for(workspace_root)["main_db"]


def documents_root(workspace_root):
    return Path(workspace_root) / "Data" / STORE_NAME


def ensure_schema_on_connection(con):
    con.executescript(
        """
        CREATE TABLE IF NOT EXISTS vehicle_repair_request_documents(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            request_id INTEGER NOT NULL,
            vehicle_id INTEGER NOT NULL,
            document_kind TEXT NOT NULL DEFAULT 'other',
            title TEXT NOT NULL DEFAULT '',
            original_name TEXT NOT NULL,
            stored_path TEXT NOT NULL,
            source_path TEXT NOT NULL DEFAULT '',
            size_bytes INTEGER NOT NULL,
            sha256 TEXT NOT NULL,
            archived INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_vehicle_repair_request_documents_request
            ON vehicle_repair_request_documents(request_id, archived, id);
        CREATE INDEX IF NOT EXISTS idx_vehicle_repair_request_documents_vehicle
            ON vehicle_repair_request_documents(vehicle_id, archived, id);
        """
    )


def ensure_schema(core):
    con = core.db()
    try:
        ensure_schema_on_connection(con)
        con.commit()
    finally:
        con.close()


def _open(workspace_root, readonly=False):
    db = _db_path(workspace_root)
    if readonly:
        if not db.is_file():
            return None
        uri = db.resolve().as_uri()
        if uri.startswith("file://") and not uri.startswith("file:///"):
            uri = "file:////" + uri[len("file://"):]
        con = sqlite3.connect(uri + "?mode=ro", uri=True, timeout=5)
    else:
        con = sqlite3.connect(str(db), timeout=30)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA busy_timeout=30000")
    if readonly:
        con.execute("PRAGMA query_only=ON")
    return con


def _sha256_file(path):
    digest = hashlib.sha256()
    total = 0
    with Path(path).open("rb") as handle:
        while True:
            chunk = handle.read(1024 * 1024)
            if not chunk:
                break
            total += len(chunk)
            if total > MAX_FILE_BYTES:
                raise ValueError("Файл заявки СТОІР завеликий.")
            digest.update(chunk)
    return total, digest.hexdigest()


def _validate_docx(path):
    try:
        with zipfile.ZipFile(str(path), "r") as archive:
            names = set(archive.namelist())
            if "[Content_Types].xml" not in names or "word/document.xml" not in names:
                raise ValueError("DOCX не містить обов'язкових частин Word.")
            for info in archive.infolist():
                if info.file_size < 0 or info.file_size > MAX_FILE_BYTES:
                    raise ValueError("DOCX містить некоректну або завелику частину.")
    except zipfile.BadZipFile as exc:
        raise ValueError("Файл DOCX пошкоджений.") from exc


def _source_type(path):
    source = Path(path)
    suffix = source.suffix.lower()
    item = _SOURCE_SUFFIXES.get(suffix)
    if item is None:
        raise ValueError("Підтримуються PDF, DOCX та зображення JPG/PNG/TIFF.")
    if not source.is_file() or source.is_symlink():
        raise ValueError("Вибраний файл недоступний або небезпечний.")
    size = int(source.stat().st_size)
    if size <= 0:
        raise ValueError("Порожній файл не можна додати до заявки.")
    if size > MAX_FILE_BYTES:
        raise ValueError("Файл заявки СТОІР завеликий.")
    with source.open("rb") as handle:
        header = handle.read(16)
    kind = item[0]
    if kind == "pdf" and not header.startswith(b"%PDF-"):
        raise ValueError("Вибраний файл не є коректним PDF.")
    if kind == "jpg" and not header.startswith(b"\xff\xd8\xff"):
        raise ValueError("Вибраний файл не є коректним JPEG.")
    if kind == "png" and not header.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("Вибраний файл не є коректним PNG.")
    if kind == "tiff" and not (
        header.startswith(b"II*\x00") or header.startswith(b"MM\x00*")
    ):
        raise ValueError("Вибраний файл не є коректним TIFF.")
    if kind == "docx":
        _validate_docx(source)
    return suffix


def _safe_name(name):
    value = "".join(
        ch if ch.isalnum() or ch in "._- " else "_"
        for ch in str(name or "")
    ).strip(" .")
    return value or "document"


def _record(row):
    return RequestDocumentRecord(
        document_id=int(row["id"]),
        request_id=int(row["request_id"]),
        vehicle_id=int(row["vehicle_id"]),
        document_kind=str(row["document_kind"] or "other"),
        title=str(row["title"] or ""),
        original_name=str(row["original_name"] or ""),
        stored_path=str(row["stored_path"] or ""),
        source_path=str(row["source_path"] or ""),
        size_bytes=int(row["size_bytes"] or 0),
        sha256=str(row["sha256"] or ""),
        archived=bool(int(row["archived"] or 0)),
        created_at=str(row["created_at"] or ""),
        updated_at=str(row["updated_at"] or ""),
    )


def _managed_path(workspace_root, raw_path):
    root = documents_root(workspace_root).resolve()
    path = resolved_path(raw_path, workspace_root)
    if path is None:
        raise ValueError("Шлях документа заявки СТОІР не визначено.")
    path = Path(path)
    try:
        resolved = path.resolve()
        resolved.relative_to(root)
    except (OSError, RuntimeError, ValueError) as exc:
        raise ValueError("Документ заявки СТОІР знаходиться поза керованим сховищем.") from exc
    current = path
    while True:
        if current.is_symlink():
            raise ValueError("Символічні посилання у сховищі СТОІР заборонені.")
        if current.resolve() == root:
            break
        if current.parent == current:
            raise ValueError("Некоректний шлях документа заявки СТОІР.")
        current = current.parent
    return path


def add_request_document(
    workspace_root,
    request_id,
    source_path,
    document_kind="other",
    title="",
):
    workspace_root = Path(workspace_root)
    source = Path(source_path).expanduser()
    document_kind = str(document_kind or "other").strip()
    if document_kind not in DOCUMENT_KINDS:
        raise ValueError("Невідомий вид документа заявки СТОІР.")
    suffix = _source_type(source)
    size_bytes, digest = _sha256_file(source)

    con = _open(workspace_root, readonly=False)
    if con is None:
        raise ValueError("Основна база Taxo ще не створена.")
    target = None
    try:
        ensure_schema_on_connection(con)
        request = con.execute(
            "SELECT id,vehicle_id FROM vehicle_repair_requests WHERE id=?",
            (int(request_id),),
        ).fetchone()
        if request is None:
            raise ValueError("Заявку на несправність / ремонт не знайдено.")
        vehicle_id = int(request["vehicle_id"])

        folder = documents_root(workspace_root) / ("request_%08d" % int(request_id))
        if folder.exists() and (not folder.is_dir() or folder.is_symlink()):
            raise ValueError("Некоректна папка документів заявки СТОІР.")
        folder.mkdir(parents=True, exist_ok=True)
        target = folder / (
            "%s_%s%s" % (
                uuid.uuid4().hex,
                _safe_name(source.stem)[:80],
                ".jpg" if suffix == ".jpeg" else suffix,
            )
        )
        temporary = target.with_name("." + target.name + ".tmp")
        try:
            with source.open("rb") as src, temporary.open("xb") as dst:
                shutil.copyfileobj(src, dst, length=1024 * 1024)
                dst.flush()
                os.fsync(dst.fileno())
            copied_size, copied_hash = _sha256_file(temporary)
            if copied_size != size_bytes or copied_hash != digest:
                raise ValueError("Копія документа заявки не збігається з вибраним файлом.")
            os.replace(temporary, target)
        finally:
            try:
                if temporary.exists():
                    temporary.unlink()
            except OSError:
                pass

        now = _now_iso()
        cur = con.execute(
            """
            INSERT INTO vehicle_repair_request_documents(
                request_id,vehicle_id,document_kind,title,original_name,
                stored_path,source_path,size_bytes,sha256,archived,
                created_at,updated_at
            ) VALUES(?,?,?,?,?,?,?,?,?,0,?,?)
            """,
            (
                int(request_id), vehicle_id, document_kind, str(title or "").strip(),
                source.name, stored_path(target, workspace_root), str(source.resolve()),
                size_bytes, digest, now, now,
            ),
        )
        document_id = int(cur.lastrowid)
        con.commit()
        row = con.execute(
            "SELECT * FROM vehicle_repair_request_documents WHERE id=?",
            (document_id,),
        ).fetchone()
        return _record(row)
    except Exception:
        con.rollback()
        if target is not None:
            try:
                if target.exists():
                    target.unlink()
            except OSError:
                pass
        raise
    finally:
        con.close()


def list_request_documents(workspace_root, request_id, include_archived=False):
    con = _open(workspace_root, readonly=True)
    if con is None:
        return ()
    try:
        tables = {
            str(row[0])
            for row in con.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            ).fetchall()
        }
        if "vehicle_repair_request_documents" not in tables:
            return ()
        sql = "SELECT * FROM vehicle_repair_request_documents WHERE request_id=?"
        params = [int(request_id)]
        if not include_archived:
            sql += " AND archived=0"
        sql += " ORDER BY created_at DESC,id DESC"
        return tuple(_record(row) for row in con.execute(sql, params).fetchall())
    finally:
        con.close()


def load_request_document(workspace_root, document_id, include_archived=False):
    con = _open(workspace_root, readonly=True)
    if con is None:
        raise ValueError("Основна база Taxo ще не створена.")
    try:
        tables = {
            str(row[0])
            for row in con.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            ).fetchall()
        }
        if "vehicle_repair_request_documents" not in tables:
            raise ValueError("Документ заявки СТОІР не знайдено.")
        row = con.execute(
            "SELECT * FROM vehicle_repair_request_documents WHERE id=?",
            (int(document_id),),
        ).fetchone()
    finally:
        con.close()
    if row is None:
        raise ValueError("Документ заявки СТОІР не знайдено.")
    record = _record(row)
    if record.archived and not include_archived:
        raise ValueError("Документ заявки СТОІР архівний.")
    path = _managed_path(workspace_root, record.stored_path)
    if not path.is_file():
        raise ValueError("Файл документа заявки СТОІР відсутній.")
    actual_size, actual_hash = _sha256_file(path)
    if actual_size != record.size_bytes:
        raise ValueError("Розмір документа заявки СТОІР змінився.")
    if actual_hash.lower() != record.sha256.lower():
        raise ValueError("SHA-256 документа заявки СТОІР не збігається.")
    return RequestDocumentObject(record=record, path=path)


def validate_all_documents(workspace_root):
    con = _open(workspace_root, readonly=True)
    if con is None:
        return 0
    try:
        tables = {
            str(row[0])
            for row in con.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            ).fetchall()
        }
        if "vehicle_repair_request_documents" not in tables:
            return 0
        ids = [
            int(row[0])
            for row in con.execute(
                "SELECT id FROM vehicle_repair_request_documents ORDER BY id"
            ).fetchall()
        ]
    finally:
        con.close()
    for document_id in ids:
        load_request_document(
            workspace_root, document_id, include_archived=True
        )
    return len(ids)
