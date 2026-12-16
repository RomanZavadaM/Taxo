# -*- coding: utf-8 -*-
"""10.23-r4 — narrow-window order UI remains fully reachable."""
import tkinter as tk
from tkinter import ttk
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import patch

import main
import operations_orders_ui
import order_preview_ui
from runtime_reachability import runtime_routes, activate_widget, assert_widget_reachable


def walk(widget):
    for child in widget.winfo_children():
        yield child
        yield from walk(child)


def button(root, text):
    return next(
        (w for w in walk(root)
         if isinstance(w, ttk.Button) and str(w.cget("text")) == text),
        None,
    )


class _App(tk.Tk):
    def __init__(self):
        super().__init__()
        self._operations_center_window = None

    def _company_name_value(self):
        return "Тестове підприємство"


class OrderSmallWindowR4Tests(TestCase):
    @runtime_routes("operations.order_preview_formats")
    def test_order_preview_format_controls_fit_760px_and_are_usable(self):
        root=tk.Tk()
        root.geometry("900x700+10+10")
        preview = "\n".join(f"Рядок {n}" for n in range(1, 101))
        row={"id":41,"order_no":"41"}
        ops=SimpleNamespace(
            order_preview_text=lambda *_a,**_k:preview,
        )
        messages=SimpleNamespace(
            showinfo=lambda *a,**k:None,
            showerror=lambda *a,**k:self.fail("Unexpected format error: %r" % (a,)),
            showwarning=lambda *a,**k:None,
        )
        def configure(win,title=None,minsize=None,**_kwargs):
            if minsize:
                win.minsize(*minsize)
        core=SimpleNamespace(tk=tk,ttk=ttk,configure_toplevel=configure,messagebox=messages)
        try:
            with patch.object(order_preview_ui,"generate_order_formats",return_value={}):
                dlg=order_preview_ui.open_order_preview(
                    core,ops,root,row,
                    lambda current:(current,[],[],{"name":"Тест"},""),
                    lambda *_a,**_k:None,
                    lambda *_a,**_k:"read-only",
                    lambda *_a,**_k:None,
                )
                dlg.geometry("760x560+30+30")
                root.update()
                expected=(
                    "Створити DOCX","Створити PDF","Створити JPG","Створити все",
                    "Перегляд DOCX","Перегляд PDF","Перегляд JPG",
                    "Відкрити у програмі: DOCX","Відкрити у програмі: PDF",
                    "Відкрити у програмі: JPG",
                )
                controls=[]
                for label in expected:
                    widget=button(dlg,label)
                    self.assertIsNotNone(widget,label)
                    assert_widget_reachable(
                        widget,"operations.order_preview_formats",container=dlg
                    )
                    controls.append(widget)
                # The format area is deliberately limited to two columns so
                # long external-open labels do not get squeezed off-screen.
                self.assertLessEqual(
                    max(int(w.grid_info()["column"]) for w in controls),1
                )
                left=dlg.winfo_rootx()
                right=left+dlg.winfo_width()
                for widget in controls:
                    self.assertGreaterEqual(widget.winfo_rootx(),left)
                    self.assertLessEqual(
                        widget.winfo_rootx()+widget.winfo_width(),right+2
                    )
                activate_widget(
                    button(dlg,"Створити DOCX"),
                    "operations.order_preview_formats",
                    container=dlg,
                )
                root.update_idletasks()
                self.assertIsNone(button(dlg, "Редагувати наказ"))
                for label in ("Оновити зміст", "Закрити", "Сформувати PDF / друк", *expected):
                    control = button(dlg, label)
                    self.assertTrue(control.winfo_ismapped(), label)
                    self.assertGreaterEqual(control.winfo_rooty(), dlg.winfo_rooty(), label)
                    self.assertLessEqual(
                        control.winfo_rooty() + control.winfo_height(),
                        dlg.winfo_rooty() + dlg.winfo_height() + 2, label,
                    )
                viewer = next(w for w in walk(dlg) if isinstance(w, tk.Text))
                scroll = next(w for w in walk(dlg) if isinstance(w, ttk.Scrollbar))
                for size in ("1100x700", "760x560"):
                    dlg.geometry(size + "+10+10")
                    root.update()
                    button(dlg, "Оновити зміст").invoke()
                    root.update_idletasks()
                    self.assertTrue(scroll.winfo_ismapped())
                    self.assertTrue(viewer.winfo_ismapped())
                    self.assertEqual(viewer.get("1.0", "end-1c"), preview)
                    viewer.yview_moveto(0)
                    root.update_idletasks()
                    self.assertIsNotNone(viewer.dlineinfo("1.0"))
                    viewer.yview_moveto(1)
                    root.update_idletasks()
                    self.assertIsNotNone(viewer.dlineinfo("100.0"))
                button(dlg, "Закрити").invoke()
                self.assertFalse(dlg.winfo_exists())

                edited = []
                dlg = order_preview_ui.open_order_preview(
                    core, ops, root, row, lambda current: (current, [], [], {}, ""),
                    lambda *_: None, lambda *_: "", edited.append,
                )
                dlg.geometry("760x560+10+10")
                root.update()
                edit = button(dlg, "Редагувати наказ")
                self.assertTrue(edit.winfo_ismapped())
                edit.invoke()
                self.assertEqual(edited, [row])
                self.assertFalse(dlg.winfo_exists())
        finally:
            root.destroy()

    def test_operations_center_hint_wraps_to_real_940px_viewport(self):
        app=_App()
        app.geometry("1000x700+10+10")
        core=SimpleNamespace(
            tk=tk,ttk=ttk,
            fit_window_to_screen=lambda win,*_a:win.geometry("940x600+20+20"),
            configure_toplevel=lambda win,title=None,minsize=None,**_k:(
                win.minsize(*minsize) if minsize else None
            ),
        )
        def fake_register(*_a,**_k):
            return SimpleNamespace(
                order_dialog=lambda *_a,**_k:None,
                preview_catalog_order=lambda *_a,**_k:None,
                refresh_orders=lambda:None,
            )
        try:
            with patch.object(operations_orders_ui.ops,"ensure_schema"), \
                 patch.object(operations_orders_ui,"install_operations_settings",return_value={}), \
                 patch.object(operations_orders_ui,"install_instruction_tab",return_value=None), \
                 patch.object(
                     operations_orders_ui,"install_internship_tab",
                     side_effect=lambda _app,_core,book:ttk.Frame(book),
                 ), \
                 patch.object(operations_orders_ui,"install_order_register",side_effect=fake_register), \
                 patch.object(operations_orders_ui,"install_order_type_catalog",return_value=None):
                win=operations_orders_ui.open_operations_center(app,core)
                win.geometry("940x600+20+20")
                app.update()
                hint=next(
                    w for w in walk(win)
                    if isinstance(w,ttk.Label)
                    and str(w.cget("text")).startswith("Робочий центр експлуатації:")
                )
                first=int(float(hint.cget("wraplength")))
                self.assertLess(first,940)
                self.assertLessEqual(hint.winfo_width(),win.winfo_width()-20)
                win.geometry("1100x650+20+20")
                app.update()
                second=int(float(hint.cget("wraplength")))
                self.assertGreater(second,first)
                self.assertLessEqual(second,win.winfo_width())
        finally:
            app.destroy()


if __name__ == "__main__":
    import unittest
    unittest.main()
