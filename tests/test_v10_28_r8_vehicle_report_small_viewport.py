# -*- coding: utf-8 -*-
"""10.28-r8: vehicle document report remains reachable in a small scaled viewport."""
from pathlib import Path
import tkinter as tk
from tkinter import ttk
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import Mock, patch

import vehicle_documents_report_ui as report_ui


def walk(widget):
    for child in widget.winfo_children():
        yield child
        yield from walk(child)


def by_text(root, text):
    return next(
        (
            widget
            for widget in walk(root)
            if isinstance(widget, (ttk.Button, ttk.Label, ttk.Checkbutton))
            and str(widget.cget("text")) == text
        ),
        None,
    )


def report_format_box(root):
    return next(
        (
            widget
            for widget in walk(root)
            if isinstance(widget, ttk.Combobox)
            and tuple(str(value) for value in widget.cget("values"))
            == ("PDF — для друку", "Excel — для редагування")
        ),
        None,
    )


class _App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.vehicle_documents_report_win = None

    def _decorate_secondary_window(self, win, title, subtitle):
        win.title(title)

    def _company_name_value(self):
        return "Тестове підприємство"


class VehicleDocumentReportSmallViewportProbeTests(TestCase):
    def test_release_identity_is_r8_after_full_marker_finalization(self):
        root = Path(__file__).resolve().parents[1]
        self.assertEqual(
            (root / "VERSION.txt").read_text("utf-8"),
            "Version: 10.29-r8\n",
        )
        self.assertIn(
            'APP_VERSION = "10.29-r8"',
            (root / "main.py").read_text("utf-8"),
        )
        self.assertEqual(
            (root / ".release" / "full-current").read_text("utf-8"),
            "10.29-r8\n",
        )
        self.assertEqual(
            (root / ".release" / "stable-current").read_text("utf-8"),
            "10.29-r8\n",
        )

    def test_open_last_and_discard_prompts_are_translated(self):
        from localization_catalogs import CATALOGS, SUPPORTED_LOCALES
        for locale in SUPPORTED_LOCALES:
            if locale == "uk":
                continue
            for phrase in ("Відкрити останній", "Незбережені зміни",
                           "Закрити форму без збереження введених даних?"):
                with self.subTest(locale=locale, phrase=phrase):
                    self.assertTrue(CATALOGS[locale][phrase])
                    self.assertNotEqual(CATALOGS[locale][phrase], phrase)

    def test_controls_fit_900x540_under_large_tk_scaling(self):
        app = _App()
        original_scaling = float(app.tk.call("tk", "scaling"))
        app.geometry("1050x720+5+5")
        try:
            # This is a deterministic stress guard for enlarged Tk metrics.
            # It is not a claim of physical Windows 150% DPI acceptance.
            app.tk.call("tk", "scaling", 2.0)

            def fit(win, *_args):
                win.geometry("900x540+30+30")
                win.minsize(900, 540)

            def calendar_button(parent, _variable):
                return ttk.Button(parent, text="Дата", command=lambda: None)

            save = Mock(side_effect=["actual.pdf", None, "actual.xlsx"])
            rows = [dict(vehicle_id=n, vehicle=f"Авто {n}", rank=1 if n == 1 else 3,
                         overall="Проблема" if n == 1 else "Актуально",
                         type_label="Поліс", document_no=f"N{n}", valid_from="2026-01-01",
                         valid_until="2026-12-31", status="Тест", copy=True)
                    for n in range(1, 101)]
            fake_db = SimpleNamespace(close=lambda: None)
            with patch.object(report_ui, "ensure_vehicle_documents_schema"), patch.object(
                report_ui, "vehicle_document_report_rows", return_value=rows
            ):
                report_ui.open_vehicle_documents_report(
                    app,
                    lambda: fake_db,
                    ".",
                    calendar_button=calendar_button,
                    fit_window_to_screen=fit,
                    write_output_file=save,
                )
                win = app.vehicle_documents_report_win
                self.assertIsNotNone(win)
                win.geometry("900x540+30+30")
                app.update_idletasks()
                app.update()

                left = win.winfo_rootx()
                top = win.winfo_rooty()
                right = left + win.winfo_width()
                bottom = top + win.winfo_height()

                def assert_inside(widget, label):
                    self.assertIsNotNone(widget, label)
                    self.assertTrue(widget.winfo_ismapped(), label)
                    x1 = widget.winfo_rootx()
                    y1 = widget.winfo_rooty()
                    x2 = x1 + widget.winfo_width()
                    y2 = y1 + widget.winfo_height()
                    self.assertGreaterEqual(x1, left - 2, label)
                    self.assertGreaterEqual(y1, top - 2, label)
                    self.assertLessEqual(x2, right + 2, label)
                    self.assertLessEqual(y2, bottom + 2, label)

                for label in (
                    "Стан документів на дату:",
                    "Дата",
                    "Тільки авто в експлуатації",
                    "Тільки проблемні / попередження",
                    "Формат:",
                    "Оновити",
                    "Зберегти…",
                    "Закрити",
                    "Відкрити останній",
                ):
                    assert_inside(by_text(win, label), label)

                format_box = report_format_box(win)
                assert_inside(format_box, "report format selector")

                tree = next(
                    (widget for widget in walk(win) if isinstance(widget, ttk.Treeview)),
                    None,
                )
                self.assertIsNotNone(tree, "vehicle document table")
                assert_inside(tree, "vehicle document table")
                self.assertGreaterEqual(tree.winfo_height(), 70)

                reopen = by_text(win, "Відкрити останній")
                self.assertTrue(reopen.instate(["disabled"]))

                horizontal = next(
                    (
                        widget
                        for widget in walk(win)
                        if isinstance(widget, ttk.Scrollbar)
                        and str(widget.cget("orient")) == "horizontal"
                    ),
                    None,
                )
                assert_inside(horizontal, "horizontal report scrollbar")

                vertical = next(w for w in walk(win) if isinstance(w, ttk.Scrollbar)
                                and str(w.cget("orient")) == "vertical")
                assert_inside(vertical, "vertical scrollbar")
                self.assertEqual(tuple(tree["columns"]), (
                    "vehicle", "overall", "document", "number", "from", "until", "status", "copy"))
                self.assertEqual(len(tree.get_children()), 100)
                tree.yview_moveto(1)
                tree.xview_moveto(1)
                app.update()
                self.assertTrue(tree.bbox("v99", "copy"))
                self.assertEqual(tree.set("v99", "number"), "N100")
                self.assertEqual(tree.set("v99", "copy"), "Є")
                summary = next(w for w in walk(win) if isinstance(w, ttk.Label)
                               and "Позицій у таблиці" in str(w.cget("text")))
                assert_inside(summary, "summary")
                self.assertGreaterEqual(summary.winfo_width() + 2, summary.winfo_reqwidth())
                self.assertGreaterEqual(summary.winfo_height() + 2, summary.winfo_reqheight())
                self.assertIn("Позицій у таблиці: 100", str(summary.cget("text")))
                issues = by_text(win, "Тільки проблемні / попередження")
                issues.invoke()
                app.update()
                self.assertEqual(len(tree.get_children()), 1)
                self.assertEqual(tree.set("v0", "number"), "N1")
                issues.invoke()
                by_text(win, "Оновити").invoke()
                app.update()
                self.assertEqual(len(tree.get_children()), 100)

                save_button = by_text(win, "Зберегти…")
                with patch.object(report_ui.filedialog, "asksaveasfilename",
                                  side_effect=["a.pdf", "", "b.xlsx", "c.xlsx"]), \
                     patch.object(report_ui, "open_document") as pdf, \
                     patch.object(report_ui, "open_external") as excel:
                    save_button.invoke()
                    self.assertTrue(reopen.instate(["!disabled"]))
                    format_box.current(1)
                    save_button.invoke()  # cancelled
                    save_button.invoke()  # write failed
                    reopen.invoke()
                    self.assertEqual(pdf.call_count, 2)
                    pdf.assert_called_with(win, "actual.pdf", external_opener=excel)
                    excel.assert_not_called()
                    save_button.invoke()
                    format_box.current(0)
                    reopen.invoke()
                    self.assertEqual(excel.call_count, 2)
                    excel.assert_called_with("actual.xlsx")
                    self.assertEqual(save.call_count, 3)
                    save.side_effect = None
                    save.return_value = "saved.pdf"
                    pdf.side_effect = OSError("test")
                    with patch.object(report_ui.filedialog, "asksaveasfilename", return_value="d.pdf"), \
                         patch.object(report_ui.messagebox, "showwarning") as warn:
                        save_button.invoke()
                        self.assertIn("Файл створено", warn.call_args[0][1])
                        self.assertIn("saved.pdf", warn.call_args[0][1])
                        reopen.invoke()
                        self.assertEqual(warn.call_count, 2)
                        self.assertNotIn("Файл створено", warn.call_args[0][1])
                        self.assertIn("saved.pdf", warn.call_args[0][1])
                        self.assertEqual(save.call_count, 4)
        finally:
            try:
                app.tk.call("tk", "scaling", original_scaling)
            except tk.TclError:
                pass
            app.destroy()


if __name__ == "__main__":
    import unittest

    unittest.main()
