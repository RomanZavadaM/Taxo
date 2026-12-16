"""Спільне закриття змінених форм без запису до бази."""
from copy import deepcopy
from tkinter import messagebox

from localization import tr


def guard_form_close(window, *variables, draft=None):
    """Bind X and return the same callback for Cancel. Save bypasses this guard."""
    def snapshot():
        values = tuple(var.get() for var in variables)
        return values, draft() if draft is not None else None

    initial = deepcopy(snapshot())

    def request_close():
        if snapshot() != initial and not messagebox.askyesno(
            tr("Незбережені зміни"),
            tr("Закрити форму без збереження введених даних?"),
            parent=window, default=messagebox.NO,
        ):
            return
        window.destroy()

    window.protocol("WM_DELETE_WINDOW", request_close)
    return request_close
