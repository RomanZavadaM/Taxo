# -*- coding: utf-8 -*-
"""Dialogs for source-owned STOIR event/request documents.

Kept outside the main maintenance window so file workflows do not grow the
already-large vehicle_maintenance_ui module.
"""
from __future__ import annotations

from datetime import datetime

import stoir_documents
import stoir_request_documents


def _display_timestamp(value):
    text = str(value or "").strip()
    if not text:
        return ""
    try:
        parsed = datetime.fromisoformat(text.replace("Z", "+00:00"))
        return parsed.strftime("%d.%m.%Y %H:%M")
    except ValueError:
        return text


def _open_documents_dialog(
    core,
    parent,
    workspace_root,
    owner_id,
    *,
    title,
    intro,
    kinds,
    list_documents,
    add_document,
    load_document,
):
    dialog = core.tk.Toplevel(parent)
    dialog.title(title)
    try:
        core.fit_window_to_screen(dialog, 900, 540, 700, 420)
    except Exception:
        dialog.geometry("900x540")

    body = core.ttk.Frame(dialog, padding=12)
    body.pack(fill="both", expand=True)
    core.ttk.Label(
        body,
        text=intro,
        style="Muted.TLabel",
        wraplength=820,
        justify="left",
    ).pack(anchor="w", pady=(0, 8))

    frame = core.ttk.Frame(body)
    frame.pack(fill="both", expand=True)
    columns = ("kind", "title", "file", "created")
    tree = core.ttk.Treeview(frame, columns=columns, show="headings", selectmode="browse")
    vertical = core.ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    horizontal = core.ttk.Scrollbar(frame, orient="horizontal", command=tree.xview)
    tree.configure(yscrollcommand=vertical.set, xscrollcommand=horizontal.set)
    tree.grid(row=0, column=0, sticky="nsew")
    vertical.grid(row=0, column=1, sticky="ns")
    horizontal.grid(row=1, column=0, sticky="ew")
    frame.rowconfigure(0, weight=1)
    frame.columnconfigure(0, weight=1)
    for key, heading, width in (
        ("kind", "Вид", 190),
        ("title", "Назва / примітка", 230),
        ("file", "Файл", 300),
        ("created", "Додано", 150),
    ):
        tree.heading(key, text=heading)
        tree.column(key, width=width, minwidth=90, anchor="w")

    def reload_documents():
        for iid in tree.get_children():
            tree.delete(iid)
        try:
            records = list_documents(workspace_root, owner_id)
        except Exception as exc:
            core.messagebox.showerror("Документи СТОІР", str(exc), parent=dialog)
            return
        for item in records:
            tree.insert(
                "", "end", iid=str(item.document_id),
                values=(
                    kinds.get(item.document_kind, item.document_kind),
                    item.title,
                    item.original_name,
                    _display_timestamp(item.created_at),
                ),
            )

    def choose_and_add():
        chooser = core.tk.Toplevel(dialog)
        chooser.title("Додати документ СТОІР")
        frm = core.ttk.Frame(chooser, padding=12)
        frm.pack(fill="both", expand=True)
        frm.columnconfigure(1, weight=1)

        path_var = core.tk.StringVar()
        kind_labels = list(kinds.values())
        kind_by_label = {label: key for key, label in kinds.items()}
        kind_var = core.tk.StringVar(value=kind_labels[-1] if kind_labels else "")
        title_var = core.tk.StringVar()

        core.ttk.Label(frm, text="Файл").grid(
            row=0, column=0, sticky="w", padx=(0, 8), pady=5
        )
        core.ttk.Entry(frm, textvariable=path_var, state="readonly").grid(
            row=0, column=1, sticky="ew", pady=5
        )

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

        core.ttk.Button(frm, text="Вибрати…", command=choose_file).grid(
            row=0, column=2, padx=(8, 0), pady=5
        )
        core.ttk.Label(frm, text="Вид").grid(
            row=1, column=0, sticky="w", padx=(0, 8), pady=5
        )
        core.ttk.Combobox(
            frm, textvariable=kind_var, values=kind_labels, state="readonly"
        ).grid(row=1, column=1, columnspan=2, sticky="ew", pady=5)
        core.ttk.Label(frm, text="Назва / примітка").grid(
            row=2, column=0, sticky="w", padx=(0, 8), pady=5
        )
        core.ttk.Entry(frm, textvariable=title_var).grid(
            row=2, column=1, columnspan=2, sticky="ew", pady=5
        )

        def save():
            source = path_var.get().strip()
            if not source:
                core.messagebox.showinfo(
                    "Документи СТОІР", "Спочатку виберіть файл.", parent=chooser
                )
                return
            try:
                add_document(
                    workspace_root,
                    owner_id,
                    source,
                    document_kind=kind_by_label.get(kind_var.get(), "other"),
                    title=title_var.get().strip(),
                )
            except Exception as exc:
                core.messagebox.showerror("Документи СТОІР", str(exc), parent=chooser)
                return
            chooser.destroy()
            reload_documents()

        buttons = core.ttk.Frame(frm)
        buttons.grid(row=3, column=0, columnspan=3, sticky="e", pady=(10, 0))
        core.ttk.Button(buttons, text="Скасувати", command=chooser.destroy).pack(
            side="left"
        )
        core.ttk.Button(
            buttons, text="Додати файл", style="Accent.TButton", command=save
        ).pack(side="left", padx=(8, 0))

    def open_selected(_event=None):
        selected = tree.selection()
        if not selected:
            core.messagebox.showinfo(
                "Документи СТОІР", "Виберіть файл у списку.", parent=dialog
            )
            return
        try:
            loaded = load_document(workspace_root, int(selected[0]))
            core.open_external(loaded.path)
        except Exception as exc:
            core.messagebox.showerror("Документи СТОІР", str(exc), parent=dialog)

    actions = core.ttk.Frame(body)
    actions.pack(fill="x", pady=(8, 0))
    core.ttk.Button(actions, text="Додати файл…", command=choose_and_add).pack(
        side="left"
    )
    core.ttk.Button(actions, text="Відкрити вибране", command=open_selected).pack(
        side="left", padx=(8, 0)
    )
    core.ttk.Button(actions, text="Закрити", command=dialog.destroy).pack(side="right")
    tree.bind("<Double-1>", open_selected)
    reload_documents()
    return dialog


def open_event_documents_dialog(core, parent, workspace_root, event_id):
    return _open_documents_dialog(
        core,
        parent,
        workspace_root,
        int(event_id),
        title="Документи факту ТО / ремонту",
        intro=(
            "Файли зберігаються у робочому сховищі Taxo і прив'язані "
            "до цього факту ТО/ремонту."
        ),
        kinds=stoir_documents.DOCUMENT_KINDS,
        list_documents=stoir_documents.list_event_documents,
        add_document=stoir_documents.add_event_document,
        load_document=stoir_documents.load_event_document,
    )


def open_request_documents_dialog(core, parent, workspace_root, request_id):
    return _open_documents_dialog(
        core,
        parent,
        workspace_root,
        int(request_id),
        title="Документи заявки на несправність / ремонт",
        intro=(
            "Фото та документи зберігаються у робочому сховищі Taxo і "
            "прив'язані саме до вибраної заявки."
        ),
        kinds=stoir_request_documents.DOCUMENT_KINDS,
        list_documents=stoir_request_documents.list_request_documents,
        add_document=stoir_request_documents.add_request_document,
        load_document=stoir_request_documents.load_request_document,
    )
