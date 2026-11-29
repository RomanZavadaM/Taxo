# -*- coding: utf-8 -*-
"""Taxo 10.5-r1 UI for the official own-fleet military transport statement."""
from __future__ import annotations

from datetime import date, datetime

import entity_choices
import military_transport_2026 as mt
import military_transport_statement as statement
import operations_orders as ops


def _alive(widget):
    try:
        return bool(widget is not None and widget.winfo_exists())
    except Exception:
        return False


def _walk(widget):
    for child in widget.winfo_children():
        yield child
        yield from _walk(child)


def _find_button(root, text):
    if not _alive(root):
        return None
    for widget in _walk(root):
        try:
            if widget.winfo_class() in ("TButton", "Button") and str(widget.cget("text")) == text:
                return widget
        except Exception:
            pass
    return None


def _parse_day(value):
    text = str(value or "").strip()
    for pattern in ("%d.%m.%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(text, pattern).date().isoformat()
        except ValueError:
            pass
    raise ValueError("Дата має бути у форматі ДД.ММ.РРРР.")


def _edit_dialog(core, parent, row):
    result = {"value": None}
    win = core.tk.Toplevel(parent)
    win.title("Реквізити ТЗ для відомості")
    try:
        core.fit_window_to_screen(win, 720, 500, 620, 430)
    except Exception:
        win.geometry("720x500")
    body = core.ttk.Frame(win, padding=14)
    body.pack(fill="both", expand=True)
    body.columnconfigure(1, weight=1)
    scope_labels = tuple(statement.SCOPE_LABELS.values())
    scope_rev = {v: k for k, v in statement.SCOPE_LABELS.items()}
    scope_var = core.tk.StringVar(value=statement.SCOPE_LABELS.get(row.get("report_scope"), statement.SCOPE_LABELS[statement.SCOPE_UNKNOWN]))
    type_var = core.tk.StringVar(value=row.get("vehicle_type", ""))
    condition_var = core.tk.StringVar(value=row.get("technical_condition", ""))
    value_var = core.tk.StringVar(value=row.get("residual_value", ""))
    note_var = core.tk.StringVar(value=row.get("statement_note", ""))
    specs = (
        ("Належність до відомості", scope_var, scope_labels),
        ("Тип ТЗ/техніки", type_var, None),
        ("Технічний стан", condition_var, None),
        ("Залишкова балансова вартість, тис. грн", value_var, None),
        ("Примітка", note_var, None),
    )
    for idx, (label, var, values) in enumerate(specs):
        core.ttk.Label(body, text=label).grid(row=idx, column=0, sticky="w", padx=(0, 10), pady=6)
        if values:
            widget = core.ttk.Combobox(body, textvariable=var, values=values, state="readonly")
        else:
            widget = core.ttk.Entry(body, textvariable=var)
        widget.grid(row=idx, column=1, sticky="ew", pady=6)
    core.ttk.Label(
        body,
        text=(
            "Належність до власного/балансового парку задається явно. Taxo не визначає її "
            "за active, «Шлях», нарядом або військовим статусом."
        ),
        style="Muted.TLabel", wraplength=650, justify="left",
    ).grid(row=5, column=0, columnspan=2, sticky="w", pady=(10, 4))
    buttons = core.ttk.Frame(body)
    buttons.grid(row=6, column=0, columnspan=2, sticky="ew", pady=(12, 0))

    def save():
        result["value"] = {
            "report_scope": scope_rev[scope_var.get()],
            "vehicle_type": type_var.get().strip(),
            "technical_condition": condition_var.get().strip(),
            "residual_book_value_thousand_uah": value_var.get().strip(),
            "note": note_var.get().strip(),
        }
        win.destroy()

    core.ttk.Button(buttons, text="Скасувати", command=win.destroy).pack(side="right")
    core.ttk.Button(buttons, text="Зберегти", style="Accent.TButton", command=save).pack(side="right", padx=(0, 8))
    win.transient(parent)
    try:
        win.grab_set()
    except Exception:
        pass
    win.wait_window()
    return result["value"]


def _display_day(value):
    text = str(value or "").strip()
    if not text:
        return ""
    try:
        return datetime.fromisoformat(text[:10]).strftime("%d.%m.%Y")
    except Exception:
        return text


def _worker_name(row):
    manual = str(row["worker_name"] or "").strip() if "worker_name" in row.keys() else ""
    if manual:
        return manual
    return " ".join(
        str(row[key] or "").strip()
        for key in ("last_name", "first_name", "middle_name")
        if key in row.keys() and str(row[key] or "").strip()
    )


def _require_report_day_coverage(valid_from, valid_until, report_day):
    """Require the saved TCC link to be active on the statement date."""
    day = str(report_day or "").strip()
    if not day:
        raise ValueError("Не визначено дату відомості ТЦК.")
    if valid_from and str(valid_from) > day:
        raise ValueError(
            "Дата початку закріплення пізніша за дату відомості. "
            "Закріплення має діяти на дату %s." % _display_day(day)
        )
    if valid_until and str(valid_until) < day:
        raise ValueError(
            "Дата завершення закріплення раніша за дату відомості. "
            "Закріплення має діяти на дату %s." % _display_day(day)
        )
    return True


def _worker_assignment_dialog(core, parent, vehicle_id, vehicle_row, report_day, on_change):
    """Edit explicit employee↔vehicle links used only by Appendix 1 / TCC statement."""
    win = core.tk.Toplevel(parent)
    plate = str(vehicle_row.get("plate") or "").strip()
    name = str(vehicle_row.get("name") or "").strip()
    win.title("Водій / працівник для ТЦК — %s" % (plate or name or "ТЗ"))
    try:
        core.fit_window_to_screen(win, 1120, 650, 860, 520)
        core.configure_toplevel(win, title=win.title(), minsize=(860, 520))
    except Exception:
        win.geometry("1120x650")
        win.minsize(860, 520)

    body = core.ttk.Frame(win, padding=12)
    body.pack(fill="both", expand=True)
    core.ttk.Label(
        body,
        text="Закріплення водія / працівника за ТЗ для відомості ТЦК",
        style="Title.TLabel",
    ).pack(anchor="w")
    core.ttk.Label(
        body,
        text=(
            "Основний сценарій — закріпити водія за цим автобусом/ТЗ для відомості ТЦК. "
            "За потреби можна окремо вибрати іншого працівника. "
            "Це окреме закріплення для відомості ТЦК. "
            "Воно НЕ змінює робочі пари водій–ТЗ. "
            "Стан і звіт перевіряються на дату %s." % _display_day(report_day)
        ),
        wraplength=1060, justify="left",
    ).pack(anchor="w", pady=(4, 8))

    frame = core.ttk.Frame(body)
    frame.pack(fill="both", expand=True)
    frame.rowconfigure(0, weight=1)
    frame.columnconfigure(0, weight=1)
    cols = ("employee", "birth", "vos", "rank", "address", "from", "until", "note")
    tree = core.ttk.Treeview(frame, columns=cols, show="headings", selectmode="browse")
    for key, label, width in (
        ("employee", "Працівник", 230),
        ("birth", "Рік нар.", 80),
        ("vos", "ВОС", 110),
        ("rank", "Військове звання", 150),
        ("address", "Місце проживання", 250),
        ("from", "З", 95),
        ("until", "До", 95),
        ("note", "Примітка", 220),
    ):
        tree.heading(key, text=label)
        tree.column(key, width=width, anchor="w")
    sy = core.ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    sx = core.ttk.Scrollbar(frame, orient="horizontal", command=tree.xview)
    tree.configure(yscrollcommand=sy.set, xscrollcommand=sx.set)
    tree.grid(row=0, column=0, sticky="nsew")
    sy.grid(row=0, column=1, sticky="ns")
    sx.grid(row=1, column=0, sticky="ew")

    rows_by_id = {}

    def reload_rows(select_id=None):
        for iid in tree.get_children(""):
            tree.delete(iid)
        rows_by_id.clear()
        con = core.db()
        try:
            rows = mt.worker_links_for_vehicle(con, vehicle_id)
        finally:
            con.close()
        day = str(report_day)
        for row in rows:
            link_id = int(row["id"])
            iid = str(link_id)
            rows_by_id[iid] = row
            birth = str(row["birth_date"] or "").strip()
            birth_year = birth[:4] if len(birth) >= 4 else ""
            address = str(row["actual_address"] or row["registered_address"] or "").strip()
            active = (
                (not str(row["valid_from"] or "") or str(row["valid_from"]) <= day)
                and (not str(row["valid_until"] or "") or str(row["valid_until"]) >= day)
            )
            name_text = _worker_name(row) or "Працівник не знайдений"
            if not active:
                name_text += " · поза датою відомості"
            tree.insert(
                "", "end", iid=iid,
                values=(
                    name_text,
                    birth_year or "—",
                    str(row["military_specialty"] or "").strip() or "—",
                    str(row["military_rank"] or "").strip() or "—",
                    address or "—",
                    _display_day(row["valid_from"]) or "—",
                    _display_day(row["valid_until"]) or "—",
                    str(row["relation_note"] or "").strip() or "—",
                ),
            )
        if select_id is not None and str(select_id) in tree.get_children(""):
            tree.selection_set(str(select_id))
            tree.focus(str(select_id))
            tree.see(str(select_id))

    def add_person(driver_only=True):
        con = core.db()
        try:
            choices = (
                entity_choices.list_driver_choices(con, active_only=True)
                if driver_only
                else entity_choices.list_employee_choices(con, active_only=True)
            )
        finally:
            con.close()
        if not choices:
            if driver_only:
                message = (
                    "У базі Taxo немає активних водіїв для вибору. "
                    "Перевірте роль «Водій» у картці працівника або скористайтесь "
                    "«Додати працівника…», якщо для ТЦК потрібна інша особа."
                )
            else:
                message = "У базі Taxo немає активних працівників для вибору."
            core.messagebox.showinfo(
                "Працівники для ТЦК",
                message,
                parent=win,
            )
            return

        dialog = core.tk.Toplevel(win)
        dialog.title(
            "Закріпити водія для відомості ТЦК"
            if driver_only
            else "Додати працівника для відомості ТЦК"
        )
        try:
            core.fit_window_to_screen(dialog, 760, 390, 680, 340)
        except Exception:
            dialog.geometry("760x390")
        form = core.ttk.Frame(dialog, padding=14)
        form.pack(fill="both", expand=True)
        form.columnconfigure(1, weight=1)

        labels = [row["label"] for row in choices]
        by_label = {row["label"]: row for row in choices}
        employee_var = core.tk.StringVar(value=labels[0])
        from_var = core.tk.StringVar(value=_display_day(report_day))
        until_var = core.tk.StringVar(value="")
        note_var = core.tk.StringVar(value="")

        core.ttk.Label(
            form, text="Водій:" if driver_only else "Працівник:"
        ).grid(row=0, column=0, sticky="w", padx=(0, 10), pady=6)
        core.ttk.Combobox(
            form, textvariable=employee_var, values=labels, state="readonly"
        ).grid(row=0, column=1, sticky="ew", pady=6)
        core.ttk.Label(form, text="Чинне з:").grid(row=1, column=0, sticky="w", padx=(0, 10), pady=6)
        core.ttk.Entry(form, textvariable=from_var).grid(row=1, column=1, sticky="ew", pady=6)
        core.ttk.Label(form, text="Чинне до:").grid(row=2, column=0, sticky="w", padx=(0, 10), pady=6)
        core.ttk.Entry(form, textvariable=until_var).grid(row=2, column=1, sticky="ew", pady=6)
        core.ttk.Label(form, text="Примітка:").grid(row=3, column=0, sticky="w", padx=(0, 10), pady=6)
        core.ttk.Entry(form, textvariable=note_var).grid(row=3, column=1, sticky="ew", pady=6)
        core.ttk.Label(
            form,
            text=(
                "ПІБ, рік народження та адреса беруться з картки працівника. "
                "ВОС і військове звання — з «Працівники → Військові дані / Дія». "
                "Це закріплення використає саме відомість ТЦК на вказану дату."
            ),
            style="Muted.TLabel", wraplength=690, justify="left",
        ).grid(row=4, column=0, columnspan=2, sticky="w", pady=(10, 6))

        buttons = core.ttk.Frame(form)
        buttons.grid(row=5, column=0, columnspan=2, sticky="ew", pady=(10, 0))

        def save_person():
            choice = by_label.get(employee_var.get())
            if not choice:
                return
            try:
                valid_from = _parse_day(from_var.get()) if from_var.get().strip() else ""
                valid_until = _parse_day(until_var.get()) if until_var.get().strip() else ""
                _require_report_day_coverage(valid_from, valid_until, report_day)
            except Exception as exc:
                core.messagebox.showerror("Працівники для ТЦК", str(exc), parent=dialog)
                return
            con2 = core.db()
            try:
                link_id = mt.add_worker_link(
                    con2,
                    vehicle_id,
                    employee_id=int(choice["id"]),
                    relation_note=note_var.get().strip(),
                    valid_from=valid_from,
                    valid_until=valid_until,
                    source=(
                        "tcc_statement_driver_manual"
                        if driver_only
                        else "tcc_statement_employee_manual"
                    ),
                )
                active_link_ids = {
                    int(item["id"])
                    for item in mt.workers_for_vehicle(con2, vehicle_id, report_day)
                }
                if link_id not in active_link_ids:
                    raise RuntimeError(
                        "Закріплення не читається на дату відомості. "
                        "Збереження скасовано."
                    )
                con2.commit()
            except Exception as exc:
                con2.rollback()
                core.messagebox.showerror("Працівники для ТЦК", str(exc), parent=dialog)
                return
            finally:
                con2.close()
            dialog.destroy()
            reload_rows(link_id)
            on_change()

        core.ttk.Button(buttons, text="Скасувати", command=dialog.destroy).pack(side="right")
        if driver_only:
            core.ttk.Button(
                buttons, text="Закріпити",
                style="Accent.TButton", command=save_person
            ).pack(side="right", padx=(0, 8))
        else:
            core.ttk.Button(
                buttons, text="Додати",
                style="Accent.TButton", command=save_person
            ).pack(side="right", padx=(0, 8))
        dialog.transient(win)
        try:
            dialog.grab_set()
        except Exception:
            pass


    def edit_selected():
        selected = tree.selection()
        if not selected:
            core.messagebox.showinfo("Працівники для ТЦК", "Виберіть закріплення для редагування.", parent=win)
            return
        link_id = int(selected[0])
        row = rows_by_id.get(selected[0])
        if row is None:
            return

        dialog = core.tk.Toplevel(win)
        dialog.title("Редагувати ТЦК-закріплення")
        try:
            core.fit_window_to_screen(dialog, 700, 330, 620, 300)
        except Exception:
            dialog.geometry("700x330")
        form = core.ttk.Frame(dialog, padding=14)
        form.pack(fill="both", expand=True)
        form.columnconfigure(1, weight=1)

        from_var = core.tk.StringVar(value=_display_day(row["valid_from"]))
        until_var = core.tk.StringVar(value=_display_day(row["valid_until"]))
        note_var = core.tk.StringVar(value=str(row["relation_note"] or "").strip())

        core.ttk.Label(form, text="Працівник:").grid(row=0, column=0, sticky="w", padx=(0, 10), pady=6)
        core.ttk.Label(form, text=_worker_name(row) or "Працівник не знайдений").grid(row=0, column=1, sticky="w", pady=6)
        core.ttk.Label(form, text="Чинне з:").grid(row=1, column=0, sticky="w", padx=(0, 10), pady=6)
        core.ttk.Entry(form, textvariable=from_var).grid(row=1, column=1, sticky="ew", pady=6)
        core.ttk.Label(form, text="Чинне до:").grid(row=2, column=0, sticky="w", padx=(0, 10), pady=6)
        core.ttk.Entry(form, textvariable=until_var).grid(row=2, column=1, sticky="ew", pady=6)
        core.ttk.Label(form, text="Примітка:").grid(row=3, column=0, sticky="w", padx=(0, 10), pady=6)
        core.ttk.Entry(form, textvariable=note_var).grid(row=3, column=1, sticky="ew", pady=6)
        core.ttk.Label(
            form,
            text=(
                "Редагування змінює тільки строк і примітку цього ТЦК-закріплення. "
                "Працівник і робоча пара водій–ТЗ не змінюються."
            ),
            style="Muted.TLabel", wraplength=630, justify="left",
        ).grid(row=4, column=0, columnspan=2, sticky="w", pady=(10, 6))

        buttons = core.ttk.Frame(form)
        buttons.grid(row=5, column=0, columnspan=2, sticky="ew", pady=(10, 0))

        def save_edit():
            try:
                valid_from = _parse_day(from_var.get()) if from_var.get().strip() else ""
                valid_until = _parse_day(until_var.get()) if until_var.get().strip() else ""
                _require_report_day_coverage(valid_from, valid_until, report_day)
            except Exception as exc:
                core.messagebox.showerror("Працівники для ТЦК", str(exc), parent=dialog)
                return
            con2 = core.db()
            try:
                mt.update_worker_link(
                    con2,
                    link_id,
                    relation_note=note_var.get().strip(),
                    valid_from=valid_from,
                    valid_until=valid_until,
                )
                active_link_ids = {
                    int(item["id"])
                    for item in mt.workers_for_vehicle(con2, vehicle_id, report_day)
                }
                if link_id not in active_link_ids:
                    raise RuntimeError(
                        "Закріплення не читається на дату відомості. "
                        "Збереження скасовано."
                    )
                con2.commit()
            except Exception as exc:
                con2.rollback()
                core.messagebox.showerror("Працівники для ТЦК", str(exc), parent=dialog)
                return
            finally:
                con2.close()
            dialog.destroy()
            reload_rows(link_id)
            on_change()

        core.ttk.Button(buttons, text="Скасувати", command=dialog.destroy).pack(side="right")
        core.ttk.Button(buttons, text="Зберегти", style="Accent.TButton", command=save_edit).pack(side="right", padx=(0, 8))
        dialog.transient(win)
        try:
            dialog.grab_set()
        except Exception:
            pass

    def copy_operational():
        con = core.db()
        copied = 0
        skipped = 0
        try:
            rows = ops.active_driver_assignments(con, vehicle_id, report_day)
            if not rows:
                core.messagebox.showinfo(
                    "Працівники для ТЦК",
                    "На цю дату немає чинного робочого закріплення водія за вибраним ТЗ.",
                    parent=win,
                )
                return
            for row in rows:
                try:
                    mt.add_worker_link(
                        con,
                        vehicle_id,
                        employee_id=int(row["employee_id"]),
                        relation_note="Явно скопійовано з робочого закріплення водій–ТЗ",
                        valid_from=str(row["valid_from"] or report_day),
                        valid_until=str(row["valid_until"] or ""),
                        source="copied_from_operational_assignment",
                    )
                    copied += 1
                except ValueError:
                    skipped += 1
            con.commit()
        except Exception as exc:
            con.rollback()
            core.messagebox.showerror("Працівники для ТЦК", str(exc), parent=win)
            return
        finally:
            con.close()
        reload_rows()
        on_change()
        core.messagebox.showinfo(
            "Працівники для ТЦК",
            "Скопійовано: %d. Уже було / перекривається: %d." % (copied, skipped),
            parent=win,
        )

    def remove_selected():
        selected = tree.selection()
        if not selected:
            core.messagebox.showinfo("Працівники для ТЦК", "Виберіть працівника.", parent=win)
            return
        link_id = int(selected[0])
        row = rows_by_id.get(selected[0])
        if not core.messagebox.askyesno(
            "Працівники для ТЦК",
            "Прибрати ТЦК-закріплення «%s» для цього ТЗ?\n\nРобочу пару водій–ТЗ це не змінить." % (_worker_name(row) or "Працівник"),
            parent=win,
        ):
            return
        con = core.db()
        try:
            mt.delete_worker_link(con, link_id)
            con.commit()
        except Exception as exc:
            con.rollback()
            core.messagebox.showerror("Працівники для ТЦК", str(exc), parent=win)
            return
        finally:
            con.close()
        reload_rows()
        on_change()

    controls = core.ttk.Frame(body)
    controls.pack(fill="x", pady=(8, 0))
    core.ttk.Button(
        controls, text="Закріпити водія…", style="Accent.TButton",
        command=lambda: add_person(True)
    ).pack(side="left")
    core.ttk.Button(
        controls, text="Додати працівника…",
        command=lambda: add_person(False)
    ).pack(side="left", padx=(6, 0))
    core.ttk.Button(
        controls, text="Редагувати…", command=edit_selected
    ).pack(side="left", padx=(6, 0))
    core.ttk.Button(
        controls, text="Взяти робоче закріплення", command=copy_operational
    ).pack(side="left", padx=6)
    core.ttk.Button(
        controls, text="Прибрати", command=remove_selected
    ).pack(side="left", padx=6)
    core.ttk.Button(controls, text="Закрити", command=win.destroy).pack(side="right")
    core.ttk.Label(
        body,
        text=(
            "У таблиці вище показано, кого саме закріплено за цим автобусом/ТЗ на дату відомості. "
            "Дані для друку: ПІБ, рік народження, ВОС, військове звання і місце проживання. "
            "Якщо якесь поле порожнє, Taxo покаже це перед формуванням PDF/XLSX."
        ),
        style="Muted.TLabel", wraplength=1060, justify="left",
    ).pack(anchor="w", pady=(8, 0))
    tree.bind("<Double-1>", lambda _event: edit_selected())
    reload_rows()
    win.transient(parent)


def open_vehicle_tcc_worker_assignments(
    core, parent, vehicle_id, report_day=None, on_change=None
):
    """Open the explicit TCC employee↔vehicle assignment for one vehicle.

    This is the same assignment used by Appendix 1.  It deliberately does not
    infer or copy an operational driver unless the user presses the explicit
    «Взяти робоче закріплення» action inside the dialog.
    """
    day = _parse_day(report_day or date.today().isoformat())
    con = core.db()
    try:
        row = con.execute(
            "SELECT id,name,plate FROM vehicles WHERE id=?",
            (int(vehicle_id),),
        ).fetchone()
    finally:
        con.close()
    if row is None:
        core.messagebox.showinfo(
            "Працівники для ТЦК",
            "Вибраний транспортний засіб не знайдено.",
            parent=parent,
        )
        return False
    vehicle_row = {
        "vehicle_id": int(row["id"]),
        "name": str(row["name"] or ""),
        "plate": str(row["plate"] or ""),
    }
    _worker_assignment_dialog(
        core,
        parent,
        int(vehicle_id),
        vehicle_row,
        day,
        on_change if callable(on_change) else (lambda: None),
    )
    return True


def install(core, base_app):
    if getattr(core, "_TAXO_1051_STATEMENT_UI_INSTALLED", False):
        return core.App

    statement.ensure_schema(core)

    class MilitaryTransportStatementApp(base_app):
        def open_military_transport_dashboard(self):
            result = super().open_military_transport_dashboard()
            win = getattr(self, "_military_transport_window", None)
            if _alive(win) and not getattr(win, "_taxo_statement_button_installed", False):
                anchor = _find_button(win, "Зафіксувати подання")
                if anchor is not None:
                    core.ttk.Button(
                        anchor.master,
                        text="Відомість (додаток 1)",
                        command=self.open_military_transport_statement,
                    ).pack(side="left", padx=6)
                    win._taxo_statement_button_installed = True
            return result

        def open_military_transport_statement(self):
            existing = getattr(self, "_military_transport_statement_window", None)
            if _alive(existing):
                existing.lift()
                existing.focus_force()
                return
            win = core.tk.Toplevel(self)
            self._military_transport_statement_window = win
            win.title("Відомість військово-транспортного обліку — додаток 1")
            try:
                core.fit_window_to_screen(win, 1280, 780, 900, 580)
                core.configure_toplevel(win, title=win.title(), minsize=(900, 580))
            except Exception:
                win.geometry("1280x780")
                win.minsize(900, 580)

            body = core.ttk.Frame(win, padding=12)
            body.pack(fill="both", expand=True)
            core.ttk.Label(body, text="Відомість по власному транспорту", style="Title.TLabel").pack(anchor="w")
            core.ttk.Label(
                body,
                text=(
                    statement.FORM_REFERENCE + ". До відомості потрапляють тільки ТЗ, для яких явно "
                    "встановлено «Власний / балансовий парк». Для кожного такого ТЗ перед друком потрібно "
                    "явно закріпити водія / працівника для ТЦК на дату відомості. "
                    "Наряд або статус «визначено» для цього не потрібні."
                ),
                wraplength=1200, justify="left",
            ).pack(anchor="w", pady=(3, 8))

            top = core.ttk.Frame(body)
            top.pack(fill="x", pady=(0, 8))
            core.ttk.Label(top, text="Станом на:").pack(side="left")
            date_var = core.tk.StringVar(value=date.today().strftime("%d.%m.%Y"))
            core.ttk.Entry(top, textvariable=date_var, width=14).pack(side="left", padx=(6, 12))
            summary_var = core.tk.StringVar(value="")
            core.ttk.Label(top, textvariable=summary_var, style="Muted.TLabel").pack(side="left")

            table = core.ttk.Frame(body)
            table.pack(fill="both", expand=True)
            table.rowconfigure(0, weight=1)
            table.columnconfigure(0, weight=1)
            cols = ("plate", "name", "scope", "type", "condition", "value", "workers")
            tree = core.ttk.Treeview(table, columns=cols, show="headings", selectmode="browse")
            for key, label, width in (
                ("plate", "Держ. номер", 110),
                ("name", "ТЗ", 220),
                ("scope", "Власний парк", 200),
                ("type", "Тип", 150),
                ("condition", "Технічний стан", 170),
                ("value", "Балансова вартість, тис. грн", 180),
                ("workers", "Водій / працівник для ТЦК", 280),
            ):
                tree.heading(key, text=label)
                tree.column(key, width=width, anchor="w")
            sy = core.ttk.Scrollbar(table, orient="vertical", command=tree.yview)
            sx = core.ttk.Scrollbar(table, orient="horizontal", command=tree.xview)
            tree.configure(yscrollcommand=sy.set, xscrollcommand=sx.set)
            tree.grid(row=0, column=0, sticky="nsew")
            sy.grid(row=0, column=1, sticky="ns")
            sx.grid(row=1, column=0, sticky="ew")
            tree.tag_configure("unknown", foreground="#7A5B00")
            tree.tag_configure("own", foreground="#0B5D1E")

            buttons = core.ttk.Frame(body)
            buttons.pack(fill="x", pady=(8, 0))
            rows_by_id = {}

            def report_date():
                return _parse_day(date_var.get())

            def refresh():
                try:
                    day = report_date()
                except Exception as exc:
                    core.messagebox.showerror("Відомість", str(exc), parent=win)
                    return
                for iid in tree.get_children():
                    tree.delete(iid)
                rows_by_id.clear()
                con = core.db()
                try:
                    rows = statement.statement_overview(con, day)
                finally:
                    con.close()
                counts = {statement.SCOPE_UNKNOWN: 0, statement.SCOPE_OWN: 0, statement.SCOPE_EXCLUDED: 0}
                for row in rows:
                    counts[row["report_scope"]] = counts.get(row["report_scope"], 0) + 1
                    iid = str(row["vehicle_id"])
                    rows_by_id[iid] = row
                    tree.insert(
                        "", "end", iid=iid,
                        values=(
                            row["plate"] or "—", row["name"], row["scope_label"],
                            row["vehicle_type"] or "—", row["technical_condition"] or "—",
                            row["residual_value"] or "—", row["worker_names"] or "—",
                        ),
                        tags=(row["report_scope"],),
                    )
                summary_var.set(
                    "власних: %d · не включати: %d · потрібно визначити: %d"
                    % (
                        counts.get(statement.SCOPE_OWN, 0),
                        counts.get(statement.SCOPE_EXCLUDED, 0),
                        counts.get(statement.SCOPE_UNKNOWN, 0),
                    )
                )

            def selected_row():
                sel = tree.selection()
                if not sel:
                    core.messagebox.showinfo("Відомість", "Виберіть транспортний засіб.", parent=win)
                    return None, None
                iid = sel[0]
                return int(iid), rows_by_id.get(iid)

            def edit():
                vehicle_id, row = selected_row()
                if vehicle_id is None:
                    return
                data = _edit_dialog(core, win, row)
                if not data:
                    return
                con = core.db()
                try:
                    statement.set_vehicle_statement_data(con, vehicle_id, **data)
                    con.commit()
                except Exception as exc:
                    con.rollback()
                    core.messagebox.showerror("Відомість", str(exc), parent=win)
                    return
                finally:
                    con.close()
                refresh()
                if str(vehicle_id) in tree.get_children():
                    tree.selection_set(str(vehicle_id))
                    tree.see(str(vehicle_id))

            def edit_tcc_workers():
                vehicle_id, row = selected_row()
                if vehicle_id is None:
                    return
                try:
                    day = report_date()
                except Exception as exc:
                    core.messagebox.showerror("Відомість", str(exc), parent=win)
                    return

                def changed():
                    refresh()
                    if str(vehicle_id) in tree.get_children():
                        tree.selection_set(str(vehicle_id))
                        tree.see(str(vehicle_id))

                _worker_assignment_dialog(
                    core, win, vehicle_id, row, day, changed
                )

            def set_scope(scope):
                vehicle_id, row = selected_row()
                if vehicle_id is None:
                    return
                con = core.db()
                try:
                    current = statement.get_vehicle_statement_data(con, vehicle_id)
                    statement.set_vehicle_statement_data(
                        con,
                        vehicle_id,
                        report_scope=scope,
                        vehicle_type=(current["vehicle_type"] if current else row.get("vehicle_type", "")),
                        technical_condition=(current["technical_condition"] if current else row.get("technical_condition", "")),
                        residual_book_value_thousand_uah=(current["residual_book_value_thousand_uah"] if current else row.get("residual_value", "")),
                        note=(current["note"] if current else row.get("statement_note", "")),
                    )
                    con.commit()
                finally:
                    con.close()
                refresh()

            def export(kind):
                try:
                    day = report_date()
                except Exception as exc:
                    core.messagebox.showerror("Відомість", str(exc), parent=win)
                    return
                con = core.db()
                try:
                    overview = statement.statement_overview(con, day)
                    rows = statement.collect_statement_rows(con, day)
                    issues = statement.statement_issues(con, day)
                    company = statement.company_details(con)
                finally:
                    con.close()
                missing_tcc_workers = [
                    row for row in overview
                    if row["report_scope"] == statement.SCOPE_OWN
                    and int(row["worker_count"] or 0) == 0
                ]
                if not rows:
                    core.messagebox.showinfo(
                        "Відомість",
                        "Немає жодного ТЗ, явно позначеного як «Власний / балансовий парк».",
                        parent=win,
                    )
                    return
                if missing_tcc_workers:
                    first = missing_tcc_workers[0]
                    iid = str(first["vehicle_id"])
                    if iid in tree.get_children():
                        tree.selection_set(iid)
                        tree.focus(iid)
                        tree.see(iid)
                    labels = [
                        (row["plate"] or row["name"] or ("ТЗ #%s" % row["vehicle_id"]))
                        for row in missing_tcc_workers
                    ]
                    preview = ", ".join(labels[:5])
                    if len(labels) > 5:
                        preview += " та ще %d" % (len(labels) - 5)
                    if core.messagebox.askyesno(
                        "Немає водія для ТЦК",
                        (
                            "Сформувати відомість без закріпленого водія / працівника "
                            "для власного ТЗ не можна.\n\n"
                            "Без закріплення: %s.\n\n"
                            "Перейти до закріплення для першого ТЗ зараз?"
                        ) % preview,
                        parent=win,
                    ):
                        edit_tcc_workers()
                    return
                if issues:
                    preview = "\n".join("• " + item for item in issues[:12])
                    if len(issues) > 12:
                        preview += "\n• … ще %d" % (len(issues) - 12)
                    if not core.messagebox.askyesno(
                        "Неповні дані",
                        "У відомості є незаповнені або невизначені дані:\n\n%s\n\nСформувати документ з порожніми полями?" % preview,
                        parent=win,
                    ):
                        return
                stamp = day
                out_dir = core.OUTPUT_DIR
                out_dir.mkdir(parents=True, exist_ok=True)
                if kind == "xlsx":
                    path = out_dir / ("Відомість_ВТО_додаток_1_%s.xlsx" % stamp)
                    try:
                        statement.export_statement_xlsx(path, day, company, rows)
                    except Exception as exc:
                        core.messagebox.showerror("Відомість XLSX", str(exc), parent=win)
                        return
                else:
                    path = out_dir / ("Відомість_ВТО_додаток_1_%s.pdf" % stamp)
                    font_path = next((p for p in core.report_font_candidates() if core.Path(p).exists()), None)
                    try:
                        statement.export_statement_pdf(path, day, company, rows, font_path=font_path)
                    except Exception as exc:
                        core.messagebox.showerror("Відомість PDF", str(exc), parent=win)
                        return
                core.messagebox.showinfo("Відомість", "Сформовано:\n%s" % path, parent=win)
                try:
                    core.open_external(path)
                except Exception:
                    pass

            core.ttk.Button(buttons, text="Редагувати реквізити", style="Accent.TButton", command=edit).pack(side="left")
            core.ttk.Button(buttons, text="Водій для ТЦК…", command=edit_tcc_workers).pack(side="left", padx=5)
            core.ttk.Button(buttons, text="Власний / балансовий", command=lambda: set_scope(statement.SCOPE_OWN)).pack(side="left", padx=5)
            core.ttk.Button(buttons, text="Не включати", command=lambda: set_scope(statement.SCOPE_EXCLUDED)).pack(side="left", padx=5)
            core.ttk.Button(buttons, text="Оновити", command=refresh).pack(side="left", padx=5)
            core.ttk.Button(buttons, text="XLSX", command=lambda: export("xlsx")).pack(side="right")
            core.ttk.Button(buttons, text="PDF", command=lambda: export("pdf")).pack(side="right", padx=(0, 6))
            core.ttk.Label(
                body,
                text=(
                    "Формування документа не означає, що його подано. Факт подання й вихідний реквізит "
                    "фіксуються окремо у вкладці «Відомості 20.06 / 20.12»."
                ),
                style="Muted.TLabel", wraplength=1200, justify="left",
            ).pack(anchor="w", pady=(8, 0))
            tree.bind("<Double-1>", lambda _event: edit())
            refresh()
            win.transient(self)

    core._TAXO_1051_STATEMENT_UI_INSTALLED = True
    core.App = MilitaryTransportStatementApp
    return MilitaryTransportStatementApp
