# -*- coding: utf-8 -*-
"""Strict live Tk checks for new document catalog routes (post-10.22).

These tests open the real catalog, not a synthetic button-only mock.
They are deliberately separate from the structural surface contracts.
"""
from pathlib import Path
import ast
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest import TestCase
import gc
import time
import tkinter as tk
from tkinter import ttk

import document_catalog_ui
from correspondence_service import register_incoming
from document_library_collections import read_collection_state
from runtime_reachability import (
    runtime_routes, activate_widget, assert_widget_reachable, mark_activation
)


def walk(widget):
    for child in widget.winfo_children():
        yield child
        yield from walk(child)


def button(root, label):
    for child in walk(root):
        try:
            if child.winfo_class() in ("Button", "TButton") and str(child.cget("text")) == label:
                return child
        except Exception:
            pass
    return None


def library_selector(root):
    for child in walk(root):
        try:
            if child.winfo_class() == "TCombobox":
                values = tuple(str(v) for v in child.cget("values"))
                if "Мої папки" in values and "За видами" in values:
                    return child
        except Exception:
            pass
    return None


class NewDocumentLiveRouteTests(TestCase):
    def tearDown(self):
        # The catalog loads in a background thread; avoid finalizers leaking
        # across independent real-Tk tests (especially on macOS).
        end = time.monotonic() + 10
        while time.monotonic() < end:
            if document_catalog_ui._READER_SLOT.acquire(blocking=False):
                document_catalog_ui._READER_SLOT.release()
                gc.collect()
                return
            time.sleep(0.02)
        self.fail("Catalog reader did not become idle")

    def open_window(self, workspace, source_host=None):
        root = tk.Tk()
        root.geometry("1200x850")
        core = SimpleNamespace(
            tk=tk,
            ttk=ttk,
            messagebox=SimpleNamespace(
                showinfo=lambda *a, **k: None,
                showerror=lambda *a, **k: self.fail("Catalog error: %s" % (a,)),
            ),
            simpledialog=SimpleNamespace(askstring=lambda *a, **k: "Тестова папка"),
        )
        win = document_catalog_ui.open_document_catalog(
            root, core, workspace, source_host=source_host
        )
        root.update()
        return root, win

    def close_window(self, root):
        # Allow any outstanding catalog read and queued Tk callbacks to
        # finish on the GUI thread before destroying the interpreter.
        deadline = time.monotonic() + 10
        while time.monotonic() < deadline:
            root.update()
            if document_catalog_ui._READER_SLOT.acquire(blocking=False):
                document_catalog_ui._READER_SLOT.release()
                break
            time.sleep(0.02)
        root.update()
        root.destroy()
        # Python 3.8/Tk on Windows 7 must finalize Tcl variables on the
        # thread that owned the GUI, not later inside the catalog reader.
        gc.collect()

    def test_background_catalog_reader_never_captures_tk_state(self):
        # Guard against Win7 Tcl_AsyncDelete: a worker must not own the
        # whole state dictionary with Tk variables and widget callbacks.
        code = Path(document_catalog_ui.__file__).read_text(encoding="utf-8")
        tree = ast.parse(code)
        readers = [
            node for node in ast.walk(tree)
            if isinstance(node, ast.FunctionDef) and node.name == "worker"
            and any(
                isinstance(child, ast.Call)
                and isinstance(child.func, ast.Attribute)
                and child.func.attr == "paginate_sources"
                for child in ast.walk(node)
            )
        ]
        self.assertEqual(len(readers), 1)
        used = {
            name.id for name in ast.walk(readers[0])
            if isinstance(name, ast.Name) and isinstance(name.ctx, ast.Load)
        }
        self.assertNotIn(
            "state", used,
            "Catalog reader captures Tk-bearing state: unsafe on Win7"
        )

    @runtime_routes("documents.catalog_source")
    def test_catalog_source_button_opens_exact_correspondence_record(self):
        with TemporaryDirectory() as directory:
            workspace = Path(directory)
            record = register_incoming(
                workspace,
                registration_date="2026-11-30",
                correspondent="ТОВ Джерело",
                subject="Перехід до конкретного листа",
            )
            calls = []
            source_host = SimpleNamespace(
                open_correspondence_center=lambda correspondence_id: calls.append(
                    correspondence_id
                )
            )
            root, win = self.open_window(workspace, source_host=source_host)
            try:
                tree = win._taxo_catalog_tree
                wanted = None
                deadline = time.monotonic() + 10
                while time.monotonic() < deadline:
                    root.update()
                    for iid in tree.get_children(""):
                        if str(tree.set(iid, "source")) == "Кореспонденція":
                            wanted = iid
                            break
                    if wanted is not None:
                        break
                    time.sleep(0.02)
                self.assertIsNotNone(wanted, "Correspondence row did not reach catalog")
                tree.selection_set(wanted)
                tree.focus(wanted)
                tree.event_generate("<<TreeviewSelect>>")
                root.update()
                source_button = button(win, "Перейти до джерела")
                self.assertIsNotNone(source_button)
                activate_widget(
                    source_button,
                    "documents.catalog_source",
                    container=win,
                )
                self.assertEqual(calls, [record.correspondence_id])
            finally:
                self.close_window(root)

    @runtime_routes(
        "documents.catalog_filters",
        "documents.catalog_folders",
        "documents.catalog_tree_modes",
        "documents.catalog_resize",
        "documents.catalog_small_viewport",
    )
    def test_real_document_catalog_controls_and_persistence(self):
        # One real Tk interpreter covers all three routes. This prevents
        # multiple Tcl interpreter teardowns in the Win7 Python 3.8 suite.
        with TemporaryDirectory() as directory:
            workspace = Path(directory)
            data = workspace / "Data" / "PaperDocuments"
            data.mkdir(parents=True)
            (data / "example.docx").write_bytes(b"test")
            (data / "index.json").write_text(
                '[{"id":"doc-1","date":"2026-11-18","kind":"Інструкція",'
                '"title":"Перевірка дерева","file":"example.docx"}]',
                encoding="utf-8",
            )
            from document_library_collections import create_collection
            create_collection(workspace, "Моя перевірочна папка")
            root, win = self.open_window(workspace)
            try:
                search = win._taxo_catalog_search
                search.set("невідомий документ")
                root.update()
                reset = button(win, "Скинути фільтри")
                self.assertIsNotNone(reset, "Reset control disappeared")
                activate_widget(reset, "documents.catalog_filters", container=win)
                self.assertEqual(search.get(), "")

                selector = library_selector(win)
                self.assertIsNotNone(selector, "Document tree selector missing")
                assert_widget_reachable(
                    selector, "documents.catalog_tree_modes", container=win
                )
                tree = win._taxo_library_tree

                def switch_and_find(mode, expected):
                    selector.set(mode)
                    selector.event_generate("<<ComboboxSelected>>")
                    deadline = time.monotonic() + 10
                    while time.monotonic() < deadline:
                        root.update()
                        labels = [
                            str(tree.item(item, "text"))
                            for parent in ("",) + tuple(tree.get_children())
                            for item in tree.get_children(parent)
                        ]
                        if any(expected in label for label in labels):
                            return
                        time.sleep(0.02)
                    self.fail(
                        "Document tree mode %s did not show %s" % (mode, expected)
                    )

                switch_and_find("Мої папки", "Моя перевірочна папка")
                create = button(win, "Нова папка…")
                self.assertIsNotNone(create, "Create-folder control disappeared")
                activate_widget(create, "documents.catalog_folders", container=win)
                names = [x.name for x in read_collection_state(workspace).collections]
                self.assertIn("Тестова папка", names)

                switch_and_find("За видами", "Інструкція")
                switch_and_find("За датами", "2026")
                mark_activation("documents.catalog_tree_modes")
                split=win._taxo_catalog_split
                assert_widget_reachable(split,"documents.catalog_resize",container=win)
                before=split.sashpos(0)
                selection=tuple(tree.selection())
                split.sashpos(0,before+35)
                root.update_idletasks()
                self.assertNotEqual(split.sashpos(0),before)
                self.assertEqual(tuple(tree.selection()),selection)
                mark_activation("documents.catalog_resize")
                for label in ("Скинути фільтри","Відкрити вибране","Перейти до джерела","Копія для редагування…","Додати редакцію DOCX…","PDF / друк…","Скани…","Паперовий підпис…","Переглянути сховище документів"):
                    widget=button(win,label)
                    self.assertIsNotNone(widget,label)
                    self.assertTrue(widget.winfo_ismapped(),label)
                    self.assertGreater(widget.winfo_width(),1,label)

                # The audited minimum catalog viewport must keep the table,
                # horizontal scroll and all primary actions physically visible.
                win.geometry("760x470")
                root.update()
                table=win._taxo_catalog_tree
                hscroll=win._taxo_catalog_horizontal
                self.assertTrue(table.winfo_ismapped())
                self.assertGreaterEqual(table.winfo_height(),55)
                self.assertTrue(hscroll.winfo_ismapped())
                left,top=win.winfo_rootx(),win.winfo_rooty()
                right,bottom=left+win.winfo_width(),top+win.winfo_height()
                def assert_inside(widget,label):
                    self.assertTrue(widget.winfo_ismapped(),label)
                    x1,y1=widget.winfo_rootx(),widget.winfo_rooty()
                    x2,y2=x1+widget.winfo_width(),y1+widget.winfo_height()
                    self.assertGreaterEqual(x1,left-2,label)
                    self.assertGreaterEqual(y1,top-2,label)
                    self.assertLessEqual(x2,right+2,label)
                    self.assertLessEqual(y2,bottom+2,label)
                assert_inside(table,"catalog table")
                assert_inside(hscroll,"catalog horizontal scroll")
                for label in (
                    "Оновити","Скинути фільтри","Попередня","Наступна",
                    "Копія для редагування…","Додати редакцію DOCX…",
                    "PDF / друк…","Відкрити вибране","Перейти до джерела",
                    "Переглянути сховище документів",
                    "Зберегти вибрану редакцію у сховищі",
                    "Паперовий підпис…","Скани…",
                ):
                    widget=button(win,label)
                    self.assertIsNotNone(widget,label)
                    assert_inside(widget,label)
                activate_widget(
                    button(win,"Скинути фільтри"),
                    "documents.catalog_small_viewport",
                    container=win,
                )

                # Folder commands move to the full-width action strip at the
                # same minimum viewport instead of forcing the left tree tall.
                selector.set("Мої папки")
                selector.event_generate("<<ComboboxSelected>>")
                root.update()
                for label in (
                    "Нова папка…","Перейменувати…","Перемістити папку…",
                    "Архівувати папку…","Відновити з архіву…",
                ):
                    widget=button(win,label)
                    self.assertIsNotNone(widget,label)
                    assert_inside(widget,label)
                assert_inside(
                    win._taxo_catalog_place_in_folder,
                    "Додати / розмістити документ у папці",
                )
            finally:
                self.close_window(root)


if __name__ == "__main__":
    import unittest
    unittest.main()
