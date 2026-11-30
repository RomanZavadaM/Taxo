# -*- coding: utf-8 -*-
"""СТОІР: цілісний робочий цикл технічної готовності, ТО, ремонтів і заявок."""
from __future__ import annotations

from datetime import date, datetime

import vehicle_maintenance as maint
import stoir_documents as stoir_docs
from vehicle_documents import best_current_document, document_status, display_date
from table_sorting import configure_sortable_tree, restore_tree_selection
from workspace import load_workspace_root

MAINTENANCE_STATUS_LABELS = {
    "unknown": "немає базового ТО",
    "overdue": "прострочено",
    "due_soon": "наближається",
    "ok": "у нормі",
}

PROFILE_SOURCE_LABELS = {
    "regulation_102": "Базове Положення №102",
    "manufacturer": "Документація виробника",
    "local": "Локально затверджено",
}

MAINTENANCE_EVENT_LABELS = {
    maint.MAINTENANCE_TO1: "ТО-1",
    maint.MAINTENANCE_TO2: "ТО-2",
    maint.MAINTENANCE_SEASONAL: "Сезонне ТО",
    maint.MAINTENANCE_REPAIR: "Ремонт",
}

ODOMETER_SOURCE_LABELS = {
    "manual": "Ручний запис",
    "waybill": "Шляховий лист",
    "waybill_start": "Шляховий лист — виїзд",
    "waybill_end": "Шляховий лист — повернення",
    "import": "Імпорт",
    "tachograph": "Тахограф",
}


def _maintenance_status_label(value):
    return MAINTENANCE_STATUS_LABELS.get(str(value or ""), str(value or "—"))


def _maintenance_event_label(value):
    raw = str(value or "").strip()
    if not raw:
        return "—"
    return MAINTENANCE_EVENT_LABELS.get(raw, f"Інший запис ({raw})")


def _odometer_source_label(value):
    raw = str(value or "").strip()
    if not raw:
        return "—"
    return ODOMETER_SOURCE_LABELS.get(raw, f"Інше джерело ({raw})")


def _display_day(value):
    raw = str(value or "").strip()
    if not raw:
        return "—"
    if "." in raw and len(raw) >= 10:
        return raw[:10]
    try:
        return date.fromisoformat(raw[:10]).strftime("%d.%m.%Y")
    except (TypeError, ValueError):
        return raw


def _display_timestamp(value):
    raw = str(value or "").strip()
    if not raw:
        return "—"
    if "." in raw and len(raw) >= 10:
        return raw
    try:
        parsed = datetime.fromisoformat(raw.replace("Z", "+00:00"))
        return parsed.strftime("%d.%m.%Y %H:%M")
    except (TypeError, ValueError):
        return _display_day(raw)


def _vehicle_rows(con):
    return con.execute(
        """SELECT id,name,plate,make_model,COALESCE(active,1) AS active
             FROM vehicles ORDER BY COALESCE(active,1) DESC,COALESCE(plate,''),COALESCE(name,'')"""
    ).fetchall()


def _vehicle_label(row):
    bits = [str(row["plate"] or "").strip(), str(row["name"] or row["make_model"] or "").strip()]
    return " — ".join(x for x in bits if x) or f"ТЗ #{row['id']}"


def _tree_with_scrollbars(core, parent, columns, specs, *, height=15):
    frame = core.ttk.Frame(parent)
    frame.pack(fill="both", expand=True)
    tree = core.ttk.Treeview(frame, columns=columns, show="headings", height=height)
    ybar = core.ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    xbar = core.ttk.Scrollbar(frame, orient="horizontal", command=tree.xview)
    tree.configure(yscrollcommand=ybar.set, xscrollcommand=xbar.set)
    tree.grid(row=0, column=0, sticky="nsew")
    ybar.grid(row=0, column=1, sticky="ns")
    xbar.grid(row=1, column=0, sticky="ew")
    frame.rowconfigure(0, weight=1); frame.columnconfigure(0, weight=1)
    for key, label, width in specs:
        tree.heading(key, text=label)
        tree.column(key, width=width, minwidth=70, anchor="w", stretch=(key == columns[-1]))
    return tree


def open_maintenance_center(
    app, core, focus_vehicle_id=None, focus_event_id=None,
):
    existing = getattr(app, "_maintenance_center_window", None)
    try:
        if existing is not None and existing.winfo_exists():
            focus = getattr(existing, "_taxo_focus_stoir_event", None)
            if callable(focus) and (focus_vehicle_id is not None or focus_event_id is not None):
                focus(focus_vehicle_id, focus_event_id)
            existing.lift(); existing.focus_force(); return existing
    except Exception:
        pass

    maint.ensure_schema(core)
    win = core.tk.Toplevel(app)
    app._maintenance_center_window = win
    try:
        core.configure_toplevel(win, title="СТОІР — технічне обслуговування і ремонт", minsize=(920, 600))
        core.fit_window_to_screen(win, 1260, 780, 920, 600)
    except Exception:
        win.geometry("1260x780")

    body = core.ttk.Frame(win, padding=12); body.pack(fill="both", expand=True)
    header = core.ttk.Frame(body)
    header.pack(fill="x")
    core.ttk.Label(
        header, text="СТОІР — експлуатація та технічна готовність",
        style="HeroTitle.TLabel",
    ).pack(side="left")
    core.ttk.Button(
        header, text="Закрити", command=win.destroy,
    ).pack(side="right", padx=(8, 0))
    core.ttk.Label(
        body,
        text=("Робочий порядок: спочатку перегляньте стан автопарку, потім оберіть ТЗ. "
              "Для нього можна налаштувати періодичність ТО, внести факт ТО/ремонту, "
              "зареєструвати несправність і закрити її з результатом. Прогноз не підмінює факт."),
        style="Muted.TLabel", wraplength=1180, justify="left",
    ).pack(anchor="w", pady=(2, 8))

    selector = core.ttk.Frame(body); selector.pack(fill="x", pady=(0, 8))
    core.ttk.Label(selector, text="Транспортний засіб:").pack(side="left")
    con = core.db()
    try:
        vehicles = _vehicle_rows(con)
    finally:
        con.close()
    labels = {_vehicle_label(row): int(row["id"]) for row in vehicles}
    vehicle_label_by_id = {vehicle_id: label for label, vehicle_id in labels.items()}
    vehicle_var = core.tk.StringVar(value=(next(iter(labels)) if labels else ""))
    box = core.ttk.Combobox(selector, textvariable=vehicle_var, values=list(labels), state="readonly", width=48)
    box.pack(side="left", padx=(8, 8))

    book = core.ttk.Notebook(body); book.pack(fill="both", expand=True)
    overview = core.ttk.Frame(book); mileage = core.ttk.Frame(book); service = core.ttk.Frame(book)
    requests = core.ttk.Frame(book); report = core.ttk.Frame(book); inspection = core.ttk.Frame(book)
    book.add(report, text="Стан автопарку")
    book.add(overview, text="Огляд ТЗ / прогноз")
    book.add(service, text="ТО і ремонти")
    book.add(requests, text="Заявки на несправності")
    book.add(mileage, text="Пробіг / одометр")
    book.add(inspection, text="Технічний контроль (ОТК)")

    overview_box = core.ttk.Frame(overview, padding=14); overview_box.pack(fill="both", expand=True)
    overview_text = core.tk.Text(overview_box, wrap="word", height=12, state="disabled")
    overview_text.pack(fill="both", expand=True)

    mileage_frame = core.ttk.Frame(mileage, padding=10); mileage_frame.pack(fill="both", expand=True)
    mileage_tree = _tree_with_scrollbars(
        core, mileage_frame, ("at", "km", "source", "note"),
        (("at", "Дата / час", 180), ("km", "Одометр, км", 120), ("source", "Джерело", 150), ("note", "Примітка", 500)),
    )

    service_top = core.ttk.Frame(service, padding=10); service_top.pack(fill="x")
    service_frame = core.ttk.Frame(service, padding=(10, 0, 10, 10)); service_frame.pack(fill="both", expand=True)
    service_tree = _tree_with_scrollbars(
        core, service_frame,
        ("date", "type", "km", "description", "performer", "document", "note"),
        (("date", "Дата", 100), ("type", "Подія", 110), ("km", "Одометр", 110),
         ("description", "Роботи / опис", 360), ("performer", "Виконавець", 180),
         ("document", "Документ", 200), ("note", "Примітка", 260)),
    )

    request_top = core.ttk.Frame(requests, padding=10); request_top.pack(fill="x")
    request_frame = core.ttk.Frame(requests, padding=(10, 0, 10, 10)); request_frame.pack(fill="both", expand=True)
    request_tree = _tree_with_scrollbars(
        core, request_frame, ("id", "reported", "priority", "status", "defect", "assignee", "resolution"),
        (("id", "№", 60), ("reported", "Зареєстровано", 150), ("priority", "Пріоритет", 100),
         ("status", "Статус", 100), ("defect", "Несправність / заявка", 330),
         ("assignee", "Виконавець", 150), ("resolution", "Результат", 260)),
    )

    report_actions = core.ttk.Frame(report, padding=(10, 10, 10, 4))
    report_actions.pack(fill="x")
    core.ttk.Label(
        report_actions,
        text="Виберіть транспортний засіб у таблиці та відкрийте його робочий огляд.",
        style="Muted.TLabel",
    ).pack(side="left")

    report_frame = core.ttk.Frame(report, padding=(10, 0, 10, 10)); report_frame.pack(fill="both", expand=True)
    report_tree = _tree_with_scrollbars(
        core, report_frame, ("vehicle", "odometer", "avg", "to1", "to2", "requests"),
        (("vehicle", "ТЗ", 220), ("odometer", "Одометр", 110), ("avg", "Сер. км/день", 110),
         ("to1", "ТО-1", 230), ("to2", "ТО-2", 230), ("requests", "Відкриті заявки", 120)),
    )

    sort_state = {}
    apply_mileage_sort = configure_sortable_tree(
        mileage_tree,
        (
            ("at", "Дата / час", "datetime", None),
            ("km", "Одометр, км", "number", None),
            ("source", "Джерело", "text", None),
            ("note", "Примітка", "text", None),
        ),
        sort_state,
        "mileage",
    )
    apply_service_sort = configure_sortable_tree(
        service_tree,
        (
            ("date", "Дата", "date", None),
            ("type", "Подія", "text", None),
            ("km", "Одометр", "number", None),
            ("description", "Роботи / опис", "text", None),
            ("performer", "Виконавець", "text", None),
            ("document", "Документ", "text", None),
            ("note", "Примітка", "text", None),
        ),
        sort_state,
        "service",
    )
    apply_request_sort = configure_sortable_tree(
        request_tree,
        (
            ("id", "№", "number", None),
            ("reported", "Зареєстровано", "datetime", None),
            ("priority", "Пріоритет", "status", tuple(maint.REQUEST_PRIORITY_LABELS[key] for key in maint.REQUEST_PRIORITIES)),
            ("status", "Статус", "status", tuple(maint.REQUEST_STATUS_LABELS[key] for key in maint.REQUEST_STATUSES)),
            ("defect", "Несправність / заявка", "text", None),
            ("assignee", "Виконавець", "text", None),
            ("resolution", "Результат", "text", None),
        ),
        sort_state,
        "requests",
    )
    apply_report_sort = configure_sortable_tree(
        report_tree,
        (
            ("vehicle", "ТЗ", "text", None),
            ("odometer", "Одометр", "number", None),
            ("avg", "Сер. км/день", "number", None),
            ("to1", "ТО-1", "text", None),
            ("to2", "ТО-2", "text", None),
            ("requests", "Відкриті заявки", "number", None),
        ),
        sort_state,
        "fleet",
    )

    inspection_box = core.ttk.Frame(inspection, padding=14); inspection_box.pack(fill="both", expand=True)
    inspection_status = core.tk.StringVar(value="")
    core.ttk.Label(inspection_box, textvariable=inspection_status, justify="left", wraplength=1000).pack(anchor="w")
    core.ttk.Label(
        inspection_box,
        text=("Копія протоколу зберігається в «Документи ТЗ». Тут показується лише експлуатаційний контроль його чинності. "
              "ОТК не є ТО-1/ТО-2."),
        style="Muted.TLabel", justify="left", wraplength=1000,
    ).pack(anchor="w", pady=(12, 0))

    def selected_vehicle_id():
        return labels.get(vehicle_var.get())

    def edit_profile():
        vehicle_id = selected_vehicle_id()
        if not vehicle_id:
            core.messagebox.showinfo("СТОІР", "Спочатку виберіть транспортний засіб.", parent=win)
            return
        con2 = core.db()
        try:
            profile = maint.get_profile(con2, vehicle_id)
        finally:
            con2.close()

        dialog = core.tk.Toplevel(win)
        dialog.title("Періодичність ТО")
        frm = core.ttk.Frame(dialog, padding=14)
        frm.pack(fill="both", expand=True)
        frm.columnconfigure(1, weight=1)

        profile_labels = list(maint.PROFILE_LABELS.values())
        profile_by_label = {label: key for key, label in maint.PROFILE_LABELS.items()}
        profile_var = core.tk.StringVar(
            value=maint.PROFILE_LABELS.get(
                profile["profile_kind"], maint.PROFILE_LABELS[maint.PROFILE_CUSTOM]
            )
        )
        to1_var = core.tk.StringVar(value=str(profile["to1_interval_km"] or ""))
        to2_var = core.tk.StringVar(value=str(profile["to2_interval_km"] or ""))
        warning_var = core.tk.StringVar(value=str(profile["warning_km"] or 0))
        source_kind = str(profile["source_kind"] or "local")
        source_labels = list(PROFILE_SOURCE_LABELS.values())
        current_source_label = PROFILE_SOURCE_LABELS.get(source_kind, source_kind)
        if current_source_label not in source_labels:
            source_labels.append(current_source_label)
        source_by_label = {label: key for key, label in PROFILE_SOURCE_LABELS.items()}
        source_var = core.tk.StringVar(value=current_source_label)
        note_var = core.tk.StringVar(value=str(profile["source_note"] or ""))

        core.ttk.Label(frm, text="Профіль ТЗ").grid(
            row=0, column=0, sticky="w", padx=(0, 8), pady=5
        )
        profile_box = core.ttk.Combobox(
            frm, textvariable=profile_var, values=profile_labels, state="readonly"
        )
        profile_box.grid(row=0, column=1, sticky="ew", pady=5)

        for row, (label, var) in enumerate((
            ("ТО-1, км", to1_var),
            ("ТО-2, км", to2_var),
            ("Попереджати за, км", warning_var),
        ), start=1):
            core.ttk.Label(frm, text=label).grid(
                row=row, column=0, sticky="w", padx=(0, 8), pady=5
            )
            core.ttk.Entry(frm, textvariable=var).grid(
                row=row, column=1, sticky="ew", pady=5
            )
        core.ttk.Label(frm, text="Джерело профілю").grid(
            row=4, column=0, sticky="w", padx=(0, 8), pady=5
        )
        core.ttk.Combobox(
            frm, textvariable=source_var, values=source_labels, state="readonly"
        ).grid(row=4, column=1, sticky="ew", pady=5)
        core.ttk.Label(frm, text="Примітка / документ виробника").grid(
            row=5, column=0, sticky="w", padx=(0, 8), pady=5
        )
        core.ttk.Entry(frm, textvariable=note_var).grid(
            row=5, column=1, sticky="ew", pady=5
        )

        core.ttk.Label(
            frm,
            text=("Базові інтервали можна замінити індивідуальним профілем за документацією виробника. "
                  "Зміна профілю впливає лише на прогноз майбутнього ТО і не переписує історію виконаних робіт."),
            style="Muted.TLabel", wraplength=650, justify="left",
        ).grid(row=6, column=0, columnspan=2, sticky="ew", pady=(8, 4))

        def sync_profile(_event=None):
            key = profile_by_label.get(profile_var.get(), maint.PROFILE_CUSTOM)
            defaults = maint.DEFAULT_INTERVALS_KM.get(key)
            if defaults:
                to1_var.set(str(defaults["to1"]))
                to2_var.set(str(defaults["to2"]))
                source_var.set(PROFILE_SOURCE_LABELS["regulation_102"])

        profile_box.bind("<<ComboboxSelected>>", sync_profile)

        def save_profile():
            key = profile_by_label.get(profile_var.get(), maint.PROFILE_CUSTOM)
            try:
                to1 = int(to1_var.get().strip())
                to2 = int(to2_var.get().strip())
                warning = int(warning_var.get().strip() or "0")
            except ValueError:
                core.messagebox.showerror(
                    "Періодичність ТО",
                    "Пробіг має бути вказаний цілим числом кілометрів.",
                    parent=dialog,
                )
                return
            con3 = core.db()
            try:
                maint.save_profile(
                    con3, vehicle_id, profile_kind=key,
                    to1_interval_km=to1, to2_interval_km=to2,
                    source_kind=source_by_label.get(
                        source_var.get(), source_var.get().strip() or "local"
                    ),
                    source_note=note_var.get().strip(), warning_km=warning,
                )
                con3.commit()
            except Exception as exc:
                con3.rollback()
                core.messagebox.showerror("Періодичність ТО", str(exc), parent=dialog)
                return
            finally:
                con3.close()
            dialog.destroy()
            refresh()

        bar = core.ttk.Frame(frm)
        bar.grid(row=7, column=0, columnspan=2, sticky="ew", pady=(10, 0))
        core.ttk.Button(bar, text="Скасувати", command=dialog.destroy).pack(side="right")
        core.ttk.Button(
            bar, text="Зберегти профіль", style="Accent.TButton", command=save_profile
        ).pack(side="right", padx=(0, 6))

    overview_actions = core.ttk.Frame(overview_box)
    overview_actions.pack(fill="x", pady=(0, 8))
    core.ttk.Button(
        overview_actions, text="Налаштувати періодичність ТО…", command=edit_profile
    ).pack(side="left")

    def add_event(event_type):
        vehicle_id = selected_vehicle_id()
        if not vehicle_id:
            return
        dialog = core.tk.Toplevel(win); dialog.title("Запис ТО / ремонту")
        frm = core.ttk.Frame(dialog, padding=12); frm.pack(fill="both", expand=True); frm.columnconfigure(1, weight=1)
        date_var = core.tk.StringVar(value=date.today().strftime("%d.%m.%Y"))
        con0 = core.db()
        try:
            current_plan = maint.vehicle_plan(con0, vehicle_id)
            current_km = current_plan.get("current_odometer_km")
        finally:
            con0.close()
        km_var = core.tk.StringVar(value="" if current_km is None else str(current_km))
        desc_var = core.tk.StringVar()
        performer_var = core.tk.StringVar()
        doc_var = core.tk.StringVar()
        notes_var = core.tk.StringVar()
        for row, (label, var) in enumerate((
            ("Дата", date_var),
            ("Одометр, км", km_var),
            ("Опис робіт", desc_var),
            ("Виконавець", performer_var),
            ("Документ / наряд", doc_var),
            ("Примітка", notes_var),
        )):
            core.ttk.Label(frm, text=label).grid(row=row, column=0, sticky="w", padx=(0, 8), pady=5)
            core.ttk.Entry(frm, textvariable=var).grid(row=row, column=1, sticky="ew", pady=5)
        def save():
            con2 = core.db()
            try:
                maint.record_event(
                    con2, vehicle_id, event_type, date_var.get(),
                    odometer_km=km_var.get(), description=desc_var.get(),
                    performer=performer_var.get(), document_ref=doc_var.get(),
                    notes=notes_var.get(),
                )
                con2.commit()
            except Exception as exc:
                con2.rollback(); core.messagebox.showerror("СТОІР", str(exc), parent=dialog); return
            finally:
                con2.close()
            dialog.destroy(); refresh()
        actions = core.ttk.Frame(frm)
        actions.grid(row=6, column=1, sticky="e", pady=(10, 0))
        core.ttk.Button(
            actions, text="Скасувати", command=dialog.destroy
        ).pack(side="left", padx=(0, 8))
        core.ttk.Button(
            actions, text="Зберегти", style="Accent.TButton", command=save
        ).pack(side="left")

    for text, event in (("Додати ТО-1", maint.MAINTENANCE_TO1), ("Додати ТО-2", maint.MAINTENANCE_TO2),
                        ("Сезонне ТО", maint.MAINTENANCE_SEASONAL), ("Ремонт", maint.MAINTENANCE_REPAIR)):
        core.ttk.Button(service_top, text=text, command=lambda e=event: add_event(e)).pack(side="left", padx=(0, 6))

    def selected_event_id(show_message=True):
        selected = service_tree.selection()
        if not selected:
            if show_message:
                core.messagebox.showinfo(
                    "Документи СТОІР",
                    "Виберіть запис ТО або ремонту у таблиці.",
                    parent=win,
                )
            return None
        try:
            return int(selected[0])
        except (TypeError, ValueError):
            return None

    def manage_event_documents():
        event_id = selected_event_id()
        if event_id is None:
            return
        workspace_root = load_workspace_root()
        dialog = core.tk.Toplevel(win)
        dialog.title("Документи факту ТО / ремонту")
        try:
            core.fit_window_to_screen(dialog, 900, 540, 700, 420)
        except Exception:
            dialog.geometry("900x540")

        body2 = core.ttk.Frame(dialog, padding=12)
        body2.pack(fill="both", expand=True)
        core.ttk.Label(
            body2,
            text="Файли зберігаються у робочому сховищі Taxo і прив'язані до цього факту ТО/ремонту.",
            style="Muted.TLabel",
            wraplength=820,
            justify="left",
        ).pack(anchor="w", pady=(0, 8))
        frame2 = core.ttk.Frame(body2)
        frame2.pack(fill="both", expand=True)
        docs_tree = _tree_with_scrollbars(
            core, frame2,
            ("kind", "title", "file", "created"),
            (
                ("kind", "Вид", 170),
                ("title", "Назва", 220),
                ("file", "Файл", 300),
                ("created", "Додано", 150),
            ),
        )

        def reload_documents():
            for iid in docs_tree.get_children():
                docs_tree.delete(iid)
            try:
                records = stoir_docs.list_event_documents(workspace_root, event_id)
            except Exception as exc:
                core.messagebox.showerror("Документи СТОІР", str(exc), parent=dialog)
                return
            for item in records:
                docs_tree.insert(
                    "", "end", iid=str(item.document_id),
                    values=(
                        stoir_docs.DOCUMENT_KINDS.get(item.document_kind, item.document_kind),
                        item.title,
                        item.original_name,
                        _display_timestamp(item.created_at),
                    ),
                )

        def add_document():
            chooser = core.tk.Toplevel(dialog)
            chooser.title("Додати документ СТОІР")
            frm2 = core.ttk.Frame(chooser, padding=12)
            frm2.pack(fill="both", expand=True)
            frm2.columnconfigure(1, weight=1)
            path_var = core.tk.StringVar()
            kind_labels = list(stoir_docs.DOCUMENT_KINDS.values())
            kind_by_label = {label: key for key, label in stoir_docs.DOCUMENT_KINDS.items()}
            kind_var = core.tk.StringVar(value=stoir_docs.DOCUMENT_KINDS["other"])
            title_var = core.tk.StringVar()

            core.ttk.Label(frm2, text="Файл").grid(row=0, column=0, sticky="w", padx=(0, 8), pady=5)
            core.ttk.Entry(frm2, textvariable=path_var, state="readonly").grid(row=0, column=1, sticky="ew", pady=5)

            def choose_file():
                selected = core.filedialog.askopenfilename(
                    parent=chooser,
                    title="Виберіть документ або фото",
                    filetypes=(
                        ("Документи / фото", "*.pdf *.docx *.jpg *.jpeg *.png *.tif *.tiff"),
                        ("Усі файли", "*.*"),
                    ),
                )
                if selected:
                    path_var.set(selected)

            core.ttk.Button(frm2, text="Вибрати…", command=choose_file).grid(
                row=0, column=2, padx=(8, 0), pady=5
            )
            core.ttk.Label(frm2, text="Вид").grid(row=1, column=0, sticky="w", padx=(0, 8), pady=5)
            core.ttk.Combobox(
                frm2, textvariable=kind_var, values=kind_labels, state="readonly"
            ).grid(row=1, column=1, columnspan=2, sticky="ew", pady=5)
            core.ttk.Label(frm2, text="Назва / примітка").grid(
                row=2, column=0, sticky="w", padx=(0, 8), pady=5
            )
            core.ttk.Entry(frm2, textvariable=title_var).grid(
                row=2, column=1, columnspan=2, sticky="ew", pady=5
            )

            def save_document():
                source = path_var.get().strip()
                if not source:
                    core.messagebox.showinfo(
                        "Документи СТОІР", "Спочатку виберіть файл.", parent=chooser
                    )
                    return
                try:
                    stoir_docs.add_event_document(
                        workspace_root,
                        event_id,
                        source,
                        document_kind=kind_by_label.get(kind_var.get(), "other"),
                        title=title_var.get().strip(),
                    )
                except Exception as exc:
                    core.messagebox.showerror("Документи СТОІР", str(exc), parent=chooser)
                    return
                chooser.destroy()
                reload_documents()

            buttons2 = core.ttk.Frame(frm2)
            buttons2.grid(row=3, column=0, columnspan=3, sticky="e", pady=(10, 0))
            core.ttk.Button(buttons2, text="Скасувати", command=chooser.destroy).pack(side="left")
            core.ttk.Button(
                buttons2, text="Додати файл", style="Accent.TButton", command=save_document
            ).pack(side="left", padx=(8, 0))

        def open_document():
            selected = docs_tree.selection()
            if not selected:
                core.messagebox.showinfo(
                    "Документи СТОІР", "Виберіть файл у списку.", parent=dialog
                )
                return
            try:
                loaded = stoir_docs.load_event_document(
                    workspace_root, int(selected[0])
                )
                core.open_external(loaded.path)
            except Exception as exc:
                core.messagebox.showerror("Документи СТОІР", str(exc), parent=dialog)

        actions2 = core.ttk.Frame(body2)
        actions2.pack(fill="x", pady=(8, 0))
        core.ttk.Button(actions2, text="Додати файл…", command=add_document).pack(side="left")
        core.ttk.Button(actions2, text="Відкрити вибране", command=open_document).pack(
            side="left", padx=(8, 0)
        )
        core.ttk.Button(actions2, text="Закрити", command=dialog.destroy).pack(side="right")
        docs_tree.bind("<Double-1>", open_document)
        reload_documents()

    core.ttk.Button(
        service_top, text="Документи події…", command=manage_event_documents
    ).pack(side="right")

    def add_request():
        vehicle_id = selected_vehicle_id()
        if not vehicle_id:
            return
        dialog = core.tk.Toplevel(win); dialog.title("Нова заявка на несправність / ремонт")
        frm = core.ttk.Frame(dialog, padding=12); frm.pack(fill="both", expand=True); frm.columnconfigure(1, weight=1)
        defect = core.tk.StringVar()
        priority_by_label = {
            label: key for key, label in maint.REQUEST_PRIORITY_LABELS.items()
        }
        priority = core.tk.StringVar(value=maint.REQUEST_PRIORITY_LABELS["normal"])
        reporter = core.tk.StringVar()
        assignee = core.tk.StringVar()
        core.ttk.Label(frm, text="Несправність / що потрібно зробити").grid(row=0, column=0, sticky="w", padx=(0,8), pady=5)
        core.ttk.Entry(frm, textvariable=defect, width=58).grid(row=0, column=1, sticky="ew", pady=5)
        core.ttk.Label(frm, text="Пріоритет").grid(row=1, column=0, sticky="w", pady=5)
        core.ttk.Combobox(
            frm, textvariable=priority,
            values=list(maint.REQUEST_PRIORITY_LABELS.values()), state="readonly"
        ).grid(row=1, column=1, sticky="ew", pady=5)
        core.ttk.Label(frm, text="Хто повідомив").grid(row=2, column=0, sticky="w", pady=5)
        core.ttk.Entry(frm, textvariable=reporter).grid(row=2, column=1, sticky="ew", pady=5)
        core.ttk.Label(frm, text="Виконавець").grid(row=3, column=0, sticky="w", pady=5)
        core.ttk.Entry(frm, textvariable=assignee).grid(row=3, column=1, sticky="ew", pady=5)
        def save():
            con2 = core.db()
            try:
                maint.create_repair_request(
                    con2, vehicle_id, defect.get(),
                    priority=priority_by_label.get(priority.get(), "normal"),
                    reporter=reporter.get(), assignee=assignee.get(),
                )
                con2.commit()
            except Exception as exc:
                con2.rollback(); core.messagebox.showerror("СТОІР", str(exc), parent=dialog); return
            finally:
                con2.close()
            dialog.destroy(); refresh()
        actions = core.ttk.Frame(frm)
        actions.grid(row=4, column=1, sticky="e", pady=(10, 0))
        core.ttk.Button(
            actions, text="Скасувати", command=dialog.destroy
        ).pack(side="left", padx=(0, 8))
        core.ttk.Button(
            actions, text="Створити заявку", style="Accent.TButton", command=save
        ).pack(side="left")

    def selected_request_row():
        selected = request_tree.selection()
        if not selected:
            core.messagebox.showinfo(
                "Заявки СТОІР", "Виберіть заявку у таблиці.", parent=win
            )
            return None
        values = request_tree.item(selected[0], "values")
        if not values:
            return None
        con2 = core.db()
        try:
            return con2.execute(
                "SELECT * FROM vehicle_repair_requests WHERE id=?", (int(values[0]),)
            ).fetchone()
        finally:
            con2.close()

    def request_update_dialog(target_status):
        row = selected_request_row()
        if row is None:
            return
        closing = target_status == maint.REQUEST_CLOSED
        dialog = core.tk.Toplevel(win)
        dialog.title(
            "Закрити заявку з результатом" if closing else "Взяти заявку в роботу"
        )
        frm = core.ttk.Frame(dialog, padding=12)
        frm.pack(fill="both", expand=True)
        frm.columnconfigure(1, weight=1)
        assignee_var = core.tk.StringVar(value=str(row["assignee"] or ""))
        resolution_var = core.tk.StringVar(value=str(row["resolution"] or ""))

        core.ttk.Label(frm, text="Заявка").grid(
            row=0, column=0, sticky="nw", padx=(0, 8), pady=5
        )
        core.ttk.Label(
            frm, text=str(row["defect"] or ""), wraplength=520, justify="left"
        ).grid(row=0, column=1, sticky="ew", pady=5)
        core.ttk.Label(frm, text="Виконавець").grid(
            row=1, column=0, sticky="w", padx=(0, 8), pady=5
        )
        core.ttk.Entry(frm, textvariable=assignee_var).grid(
            row=1, column=1, sticky="ew", pady=5
        )
        if closing:
            core.ttk.Label(frm, text="Результат / що зроблено").grid(
                row=2, column=0, sticky="w", padx=(0, 8), pady=5
            )
            core.ttk.Entry(frm, textvariable=resolution_var).grid(
                row=2, column=1, sticky="ew", pady=5
            )

        def save_request():
            resolution = resolution_var.get().strip()
            if closing and not resolution:
                core.messagebox.showerror(
                    "Заявки СТОІР",
                    "Щоб закрити заявку, коротко вкажіть результат або виконані роботи.",
                    parent=dialog,
                )
                return
            con3 = core.db()
            try:
                maint.update_repair_request(
                    con3, int(row["id"]), status=target_status,
                    assignee=assignee_var.get().strip(),
                    resolution=resolution if closing else None,
                )
                con3.commit()
            except Exception as exc:
                con3.rollback()
                core.messagebox.showerror("Заявки СТОІР", str(exc), parent=dialog)
                return
            finally:
                con3.close()
            dialog.destroy()
            refresh()

        action_row = 3 if closing else 2
        actions = core.ttk.Frame(frm)
        actions.grid(row=action_row, column=1, sticky="e", pady=(10, 0))
        core.ttk.Button(
            actions, text="Скасувати", command=dialog.destroy
        ).pack(side="left", padx=(0, 8))
        core.ttk.Button(
            actions,
            text="Закрити заявку" if closing else "Взяти в роботу",
            style="Accent.TButton", command=save_request,
        ).pack(side="left")

    core.ttk.Button(
        request_top, text="Нова заявка…", style="Accent.TButton", command=add_request
    ).pack(side="left", padx=(0, 6))
    core.ttk.Button(
        request_top, text="Взяти в роботу…",
        command=lambda: request_update_dialog(maint.REQUEST_IN_PROGRESS)
    ).pack(side="left", padx=(0, 6))
    core.ttk.Button(
        request_top, text="Закрити з результатом…",
        command=lambda: request_update_dialog(maint.REQUEST_CLOSED)
    ).pack(side="left", padx=(0, 6))
    core.ttk.Label(
        request_top,
        text="Виберіть заявку: призначте виконавця, після роботи закрийте її з результатом.",
        style="Muted.TLabel",
    ).pack(side="left", padx=(12, 0))

    def _due_text(item):
        due = item.get("due")
        if not due:
            return "немає базового ТО"
        forecast = item.get("forecast_date")
        tail = f"; ≈ {forecast.strftime('%d.%m.%Y')}" if forecast else ""
        return f"{due['remaining_km']} км ({_maintenance_status_label(item['status'])}){tail}"

    def refresh():
        vid = selected_vehicle_id()
        if not vid:
            return
        selected_rows = {
            "mileage": tuple(mileage_tree.selection()),
            "service": tuple(service_tree.selection()),
            "requests": tuple(request_tree.selection()),
            "fleet": tuple(report_tree.selection()),
        }
        con2 = core.db()
        try:
            plan = maint.vehicle_plan(con2, vid)
            rows = con2.execute("""SELECT id,reading_at,reading_km,source_type,COALESCE(notes,'') AS notes
                                  FROM vehicle_odometer_readings WHERE vehicle_id=? ORDER BY reading_at DESC,id DESC LIMIT 500""", (vid,)).fetchall()
            events = con2.execute("SELECT * FROM vehicle_maintenance_events WHERE vehicle_id=? ORDER BY event_date DESC,id DESC", (vid,)).fetchall()
            reqs = maint.repair_requests(con2, vid, include_closed=True)
            fleet = maint.fleet_maintenance_report(con2)
            otk = best_current_document(con2, vid, "inspection")
        finally:
            con2.close()

        avg = plan.get("average_daily_km")
        lines = [f"Поточний підтверджений одометр: {plan['current_odometer_km'] if plan['current_odometer_km'] is not None else 'немає даних'} км"]
        lines.append(f"Середній фактичний пробіг за останні 60 днів: {avg:.1f} км/день" if avg else "Середній пробіг: недостатньо фактичних показників для прогнозу")
        profile = plan["profile"]
        lines.append(f"Профіль ТО: ТО-1 кожні {profile['to1_interval_km']} км; ТО-2 кожні {profile['to2_interval_km']} км")
        lines.append(f"ТО-1: {_due_text(plan['to1'])}")
        lines.append(f"ТО-2: {_due_text(plan['to2'])}")
        lines.append("Прогнозована дата змінюється разом із фактичним середнім пробігом і не є записом про виконане ТО.")
        overview_text.configure(state="normal"); overview_text.delete("1.0", "end"); overview_text.insert("1.0", "\n".join(lines)); overview_text.configure(state="disabled")

        for tree in (mileage_tree, service_tree, request_tree, report_tree):
            for iid in tree.get_children():
                tree.delete(iid)
        for row in rows:
            mileage_tree.insert(
                "", "end", iid=str(row["id"]),
                values=(
                    _display_timestamp(row["reading_at"]),
                    row["reading_km"],
                    _odometer_source_label(row["source_type"]),
                    row["notes"],
                ),
            )
        for row in events:
            service_tree.insert(
                "", "end", iid=str(row["id"]),
                values=(
                    _display_day(row["event_date"]),
                    _maintenance_event_label(row["event_type"]),
                    row["odometer_km"] or "",
                    row["description"], row["performer"], row["document_ref"], row["notes"],
                ),
            )
        for row in reqs:
            request_tree.insert(
                "", "end", iid=str(row["id"]),
                values=(
                    row["id"],
                    _display_timestamp(row["reported_at"]),
                    maint.REQUEST_PRIORITY_LABELS.get(row["priority"], row["priority"]),
                    maint.REQUEST_STATUS_LABELS.get(row["status"], row["status"]),
                    row["defect"], row["assignee"], row["resolution"],
                ),
            )
        for item in fleet:
            vehicle = item["vehicle"]; fplan = item["plan"]
            label = " — ".join(x for x in (str(vehicle["plate"] or "").strip(), str(vehicle["name"] or vehicle["make_model"] or "").strip()) if x)
            favg = fplan.get("average_daily_km")
            report_tree.insert("", "end", iid=str(vehicle["id"]), values=(label or f"ТЗ #{vehicle['id']}", fplan["current_odometer_km"] or "", f"{favg:.1f}" if favg else "",
                                                    _due_text(fplan["to1"]), _due_text(fplan["to2"]), item["open_requests"]))

        apply_mileage_sort()
        apply_service_sort()
        apply_request_sort()
        apply_report_sort()
        restore_tree_selection(mileage_tree, selected_rows["mileage"])
        restore_tree_selection(service_tree, selected_rows["service"])
        restore_tree_selection(request_tree, selected_rows["requests"])
        restore_tree_selection(report_tree, selected_rows["fleet"])

        if otk is None:
            inspection_status.set("Протокол ОТК: відсутній у реєстрі документів ТЗ.")
        else:
            status = document_status("inspection", otk["valid_until"])
            inspection_status.set("Протокол ОТК / перевірки технічного стану\n"
                                  f"№ {otk['document_no'] or '—'}\nчинний до: {display_date(otk['valid_until']) or 'дата не зазначена'}\n"
                                  f"статус: {status}\nвиконавець/видавець: {otk['issuer'] or '—'}")

    def open_fleet_vehicle(_event=None):
        selected = report_tree.selection()
        if not selected:
            return
        try:
            vehicle_id = int(selected[0])
        except (TypeError, ValueError):
            return
        label = vehicle_label_by_id.get(vehicle_id)
        if not label:
            return
        vehicle_var.set(label)
        book.select(overview)
        refresh()

    report_tree.bind("<Double-1>", open_fleet_vehicle)
    core.ttk.Button(
        report_actions,
        text="Відкрити вибране ТЗ",
        style="Accent.TButton",
        command=open_fleet_vehicle,
    ).pack(side="right")

    def open_vehicle_documents():
        callback = getattr(app, "vehicle_document_control", None)
        if callable(callback):
            callback()
        else:
            core.messagebox.showinfo(
                "Документи ТЗ",
                "Контроль документів ТЗ недоступний у поточній конфігурації.",
                parent=win,
            )

    core.ttk.Button(
        inspection_box, text="Відкрити документи ТЗ…", command=open_vehicle_documents
    ).pack(anchor="w", pady=(12, 0))

    def focus_stoir_event(vehicle_id=None, event_id=None):
        if vehicle_id is not None:
            label = vehicle_label_by_id.get(int(vehicle_id))
            if label:
                vehicle_var.set(label)
        book.select(service)
        refresh()
        if event_id is not None:
            iid = str(int(event_id))
            if service_tree.exists(iid):
                service_tree.selection_set(iid)
                service_tree.focus(iid)
                service_tree.see(iid)
        return True

    win._taxo_focus_stoir_event = focus_stoir_event
    box.bind("<<ComboboxSelected>>", lambda _e: refresh())
    core.ttk.Button(selector, text="Оновити", command=refresh).pack(side="left")
    if focus_vehicle_id is not None or focus_event_id is not None:
        focus_stoir_event(focus_vehicle_id, focus_event_id)
    else:
        refresh()
    return win
