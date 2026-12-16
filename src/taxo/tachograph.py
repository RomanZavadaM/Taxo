# -*- coding: utf-8 -*-
"""Контрольний модуль аналогових тахографічних шайб.

Окрема SQLite-БД. Модуль НІКОЛИ не змінює основний графік,
табель або worklog. Результат вибіркової перевірки фіксується
тільки у протоколі контролю тахокарти.
"""
import math
import os
import shutil
import sqlite3
import subprocess
import sys
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from form_close import guard_form_close
from workspace import (
    ensure_workspace,
    load_workspace_root,
    normalize_database_paths,
    normalize_root,
    paths_for,
    resolved_path,
    stored_path,
)
from table_sorting import configure_sortable_tree, restore_tree_selection
from localization import tr as _tr

try:
    import cv2
    import numpy as np
except ImportError:
    cv2 = None
    np = None

try:
    from PIL import Image, ImageTk, ImageDraw
except ImportError:
    Image = ImageTk = ImageDraw = None


DATA_ROOT = load_workspace_root()
_PATHS = paths_for(DATA_ROOT)
TACHO_DB = _PATHS["tacho_db"]
SCAN_DIR = _PATHS["tacho_scans"]


def configure_workspace(root):
    global DATA_ROOT,TACHO_DB,SCAN_DIR
    DATA_ROOT=normalize_root(root)
    p=paths_for(DATA_ROOT)
    TACHO_DB=p["tacho_db"]
    SCAN_DIR=p["tacho_scans"]


def scan_path(value):
    return resolved_path(value,DATA_ROOT)


def stored_scan_path(path):
    return stored_path(path,DATA_ROOT)


def open_external(path):
    """Open a scan with the platform's default image viewer."""
    target = str(path)
    if os.name == "nt":
        os.startfile(target)
    elif sys.platform == "darwin":
        subprocess.Popen(["open", target])
    else:
        subprocess.Popen(["xdg-open", target])


def fit_window_to_screen(win, width, height, min_width=420, min_height=260):
    """Вміщує допоміжне вікно в робочу область невеликого екрана."""
    win.update_idletasks()
    screen_w=max(640, int(win.winfo_screenwidth()))
    screen_h=max(480, int(win.winfo_screenheight()))
    final_w=max(420, min(int(width), max(520, screen_w-80)))
    final_h=max(260, min(int(height), max(360, screen_h-120)))
    win.geometry(f"{final_w}x{final_h}")
    win.minsize(min(int(min_width),final_w), min(int(min_height),final_h))
    win.resizable(True,True)


def preview_dimensions(image_width, image_height, canvas_width, canvas_height, fit=True):
    """Return a readable preview size without enlarging the source image."""
    image_width=max(1,int(image_width))
    image_height=max(1,int(image_height))
    if not fit:
        return image_width,image_height,1.0
    available_width=max(120,int(canvas_width)-20)
    available_height=max(100,int(canvas_height)-20)
    scale=min(1.0,available_width/image_width,available_height/image_height)
    return max(1,round(image_width*scale)),max(1,round(image_height*scale)),scale


def tdb():
    con = sqlite3.connect(TACHO_DB,timeout=30)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys=ON")
    con.execute("PRAGMA busy_timeout=30000")
    con.execute("PRAGMA journal_mode=DELETE")
    con.execute("PRAGMA synchronous=FULL")
    return con


def ensure_control_protocol_history_guard(con):
    """Prevent a source disc deletion from cascading into saved control history."""
    con.execute(
        """
        CREATE TRIGGER IF NOT EXISTS trg_tachograph_control_protocol_history
        BEFORE DELETE ON discs
        FOR EACH ROW
        WHEN EXISTS (
            SELECT 1 FROM control_protocols WHERE disc_id=OLD.id
        )
        BEGIN
            SELECT RAISE(
                ABORT,
                'Збережений протокол контролю тахокарти забороняє видалення джерела'
            );
        END
        """
    )


def delete_disc_preserving_control_history(con, disc_id):
    """Delete only an unprotected disc; saved control protocols are immutable history."""
    count=int(
        con.execute(
            "SELECT COUNT(*) FROM control_protocols WHERE disc_id=?",
            (int(disc_id),),
        ).fetchone()[0]
    )
    if count:
        raise ValueError(
            "Для цієї тахокарти вже збережено контрольний протокол. "
            "Тахокарту не можна видалити, бо це видалило б історію контролю."
        )
    con.execute("DELETE FROM discs WHERE id=?",(int(disc_id),))
    return True


def init_tacho_db():
    ensure_workspace(DATA_ROOT)
    con = tdb()
    con.executescript("""
    CREATE TABLE IF NOT EXISTS discs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        source_path TEXT NOT NULL,
        scan_name TEXT NOT NULL,
        disc_no INTEGER DEFAULT 1,
        driver_id INTEGER,
        vehicle_id INTEGER,
        disc_date TEXT DEFAULT '',
        cx REAL DEFAULT 0,
        cy REAL DEFAULT 0,
        radius REAL DEFAULT 0,
        rotation_deg REAL DEFAULT 0,
        status TEXT DEFAULT 'Новий',
        notes TEXT DEFAULT '',
        created_at TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS intervals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        disc_id INTEGER NOT NULL REFERENCES discs(id) ON DELETE CASCADE,
        start_min INTEGER NOT NULL,
        end_min INTEGER NOT NULL,
        activity TEXT NOT NULL,
        confidence REAL DEFAULT 0,
        source TEXT DEFAULT 'auto',
        note TEXT DEFAULT ''
    );
    CREATE INDEX IF NOT EXISTS idx_intervals_disc ON intervals(disc_id);

    CREATE TABLE IF NOT EXISTS control_protocols (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        disc_id INTEGER NOT NULL REFERENCES discs(id) ON DELETE CASCADE,
        driver_id INTEGER,
        vehicle_id INTEGER,
        disc_date TEXT DEFAULT '',
        scan_name TEXT DEFAULT '',
        interval_count INTEGER DEFAULT 0,
        driving_min INTEGER DEFAULT 0,
        other_work_min INTEGER DEFAULT 0,
        rest_min INTEGER DEFAULT 0,
        availability_min INTEGER DEFAULT 0,
        undefined_min INTEGER DEFAULT 0,
        max_speed_est INTEGER,
        status TEXT DEFAULT 'Контрольний протокол',
        snapshot_text TEXT DEFAULT '',
        created_at TEXT NOT NULL
    );
    CREATE INDEX IF NOT EXISTS idx_control_protocols_disc
        ON control_protocols(disc_id);
    """)
    ensure_control_protocol_history_guard(con)
    con.commit(); con.close()
    normalize_database_paths(TACHO_DB,DATA_ROOT,{"discs":("source_path",)})


def detect_discs(path):
    """Швидке визначення круглих шайб. Результат — кандидати (x,y,r)."""
    if cv2 is None:
        return []
    img = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)
    if img is None:
        return []
    h, w = img.shape[:2]
    scale = 0.4 if max(h, w) > 1600 else 0.6
    small = cv2.resize(img, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    small = cv2.medianBlur(small, 5)
    min_r = int(min(h, w) * 0.17 * scale)
    max_r = int(min(h, w) * 0.30 * scale)
    circles = cv2.HoughCircles(small, cv2.HOUGH_GRADIENT, dp=1.4, minDist=max(120, int(min(h,w)*0.16*scale)),
                               param1=120, param2=45, minRadius=min_r, maxRadius=max_r)
    if circles is None:
        return []
    cand = []
    for x, y, r in np.round(circles[0]).astype(int):
        cand.append((x/scale, y/scale, r/scale))
    # Відсіюємо дублікати/хибні кола та залишаємо найбільш реалістичні розміри.
    cand.sort(key=lambda z: abs(z[2] - min(h,w)*0.285))
    selected=[]
    for c in cand:
        if c[2] < min(h,w)*0.20 or c[2] > min(h,w)*0.32:
            continue
        if any(math.hypot(c[0]-s[0], c[1]-s[1]) < min(c[2],s[2])*1.25 for s in selected):
            continue
        selected.append(c)
    return selected


def _polar_signal(path, cx, cy, radius, rotation_deg=0):
    """Чернеткова оцінка темних слідів у внутрішній зоні шайби.
    Не є юридичною автоматичною інтерпретацією: повертає кандидати для перевірки людиною.
    """
    img = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)
    if img is None: return []
    n = 1440
    angles = np.linspace(0, 2*np.pi, n, endpoint=False)
    # Беремо кілька вузьких радіальних кілець у зоні записів активності.
    rs = np.linspace(radius*0.42, radius*0.63, 24)
    xx=[]; yy=[]
    for rr in rs:
        a = angles + math.radians(rotation_deg)
        xx.append(cx + rr*np.cos(a)); yy.append(cy + rr*np.sin(a))
    mapx=np.array(xx,dtype=np.float32); mapy=np.array(yy,dtype=np.float32)
    vals=cv2.remap(img,mapx,mapy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=255)
    # Для кожного кута рахуємо частку темних пікселів; приглушуємо паперову сітку.
    darkness=(vals<135).mean(axis=0)
    smooth=cv2.GaussianBlur(darkness.reshape(1,-1),(1,0),0).ravel()
    # Порогова кластеризація. Це лише кандидати.
    mask=smooth>max(0.13, float(np.percentile(smooth,72))*0.78)
    runs=[]; start=None
    for i,v in enumerate(np.r_[mask,mask[:1]]):
        if v and start is None: start=i
        if not v and start is not None:
            end=i
            if end-start>=8: runs.append((start,end))
            start=None
    if runs and runs[0][0]==0 and runs[-1][1]>=n:
        runs=[(runs[-1][0], runs[0][1]+n)]
    out=[]
    for a,b in runs:
        if b-a>500: continue
        sm=(a/n*1440 + rotation_deg/360*1440) % 1440
        em=(b/n*1440 + rotation_deg/360*1440) % 1440
        # Чернеткове віднесення: темніший/щільніший слід в цій зоні позначаємо як "Керування".
        # Інші періоди користувач підтверджує/змінює вручну.
        if em <= sm: em += 1440
        out.append((int(sm)%1440, int(em)%1440, "Керування", round(float(smooth[a:b].mean()),2)))
    return out


def estimate_max_speed(path, cx, cy, radius, rotation_deg=0):
    """Технічна приблизна оцінка максимальної швидкості зі сліду.
    Це не юридичний висновок; значення потребує перевірки оператором.
    """
    if cv2 is None or radius <= 0:
        return None
    img=cv2.imread(str(path),cv2.IMREAD_GRAYSCALE)
    if img is None:
        return None
    rings=np.linspace(radius*0.60, radius*0.88, 60)
    angles=np.linspace(0, 2*np.pi, 720, endpoint=False) + math.radians(rotation_deg)
    best=None
    for rr in rings:
        x=(cx+rr*np.cos(angles)).astype(np.float32)
        y=(cy+rr*np.sin(angles)).astype(np.float32)
        vals=cv2.remap(img,x.reshape(1,-1),y.reshape(1,-1),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=255).ravel()
        score=float((vals<110).mean())
        if best is None or score>best[0]:
            best=(score,rr)
    if best is None or best[0] < 0.025:
        return None
    kmh=(best[1]/radius-0.60)/(0.88-0.60)*125.0
    return int(round(max(0.0,min(125.0,kmh))))


class TachographModule:
    def __init__(self, parent, drivers_provider=None, vehicles_provider=None, send_callback=None):
        self.parent=parent
        self.drivers_provider=drivers_provider
        self.vehicles_provider=vehicles_provider
        # send_callback лишено тільки для сумісності старого виклику.
        # Навіть якщо його передадуть, модуль v8.53 його не викликає.
        self.send_callback=None
        self.driver_map={}
        self.vehicle_map={}
        # parent вже є вкладкою Notebook; будуємо інтерфейс безпосередньо в ній.
        self.tab=parent
        self.current_id=None
        self.photo=None
        self.preview_image=None
        self.preview_zoom_mode="fit"
        self.preview_expanded=False
        self._preview_resize_after=None
        self.catalog_collapsed=False
        self._catalog_sash_pos=260
        self.table_sort_state={}
        init_tacho_db()
        self.build()
        self.load()

    def build(self):
        top=ttk.Frame(self.tab); top.pack(fill="x",padx=10,pady=(8,3))
        # r10: короткі постійні панелі керування. Основна вертикальна економія
        # досягається не стисканням кнопок, а двома окремими підвкладками справа.
        actions1=ttk.Frame(top); actions1.pack(fill="x")
        actions2=ttk.Frame(top); actions2.pack(fill="x",pady=(3,0))
        ttk.Button(actions1,text="Імпортувати скан",command=self.import_scan).pack(side="left",padx=3)
        ttk.Button(actions1,text="Розпізнати шайбу",command=self.recognize_selected).pack(side="left",padx=3)
        ttk.Button(actions1,text="Відкрити скан",command=self.open_scan).pack(side="left",padx=3)
        ttk.Button(actions2,text="Розпізнати всі",command=self.recognize_all).pack(side="left",padx=3)
        ttk.Button(actions2,text="Видалити тахокарту",command=self.delete_selected).pack(side="left",padx=3)
        ttk.Button(actions2,text="Оновити",command=self.load).pack(side="left",padx=3)
        ttk.Label(
            top,
            text="КОНТРОЛЬНИЙ режим: тахокарта не змінює графік/табель",
            foreground="gray"
        ).pack(anchor="w",padx=3,pady=(4,0))
        ttk.Label(
            self.tab,
            text="Тестовий модуль аналогових шайб. Оберіть запис зліва або імпортуйте свій скан.",
            foreground="gray"
        ).pack_forget()

        pan=ttk.Panedwindow(self.tab,orient="horizontal")
        pan.pack(fill="both",expand=True,padx=10,pady=5)
        self.main_paned=pan
        left=ttk.Frame(pan)
        right=ttk.Frame(pan)
        pan.add(left,weight=1)
        pan.add(right,weight=3)
        self.catalog_pane=left
        self.detail_pane=right
        self.catalog_button=ttk.Button(actions2,text="Сховати каталог",command=self.toggle_catalog)
        self.catalog_button.pack(side="left",padx=3)

        # Каталог лишається спільним для обох підвкладок.
        cols=("id","name","disc","date","status")
        self.tree=ttk.Treeview(left,columns=cols,show="headings",selectmode="browse")
        for c in cols:
            self.tree.column(c,width=80 if c in ("id","disc") else 150)
        self.apply_disc_sort=configure_sortable_tree(
            self.tree,
            (
                ("id","ID","number",None),
                ("name","Скан","text",None),
                ("disc","Шайба","number",None),
                ("date","Дата","date",None),
                ("status","Стан","text",None),
            ),
            self.table_sort_state,
            "discs",
        )
        left_y=ttk.Scrollbar(left,orient="vertical",command=self.tree.yview)
        left_x=ttk.Scrollbar(left,orient="horizontal",command=self.tree.xview)
        self.tree.configure(yscrollcommand=left_y.set,xscrollcommand=left_x.set)
        left_y.pack(side="right",fill="y")
        left_x.pack(side="bottom",fill="x")
        self.tree.pack(side="left",fill="both",expand=True)
        self.tree.bind("<<TreeviewSelect>>",lambda _event:self.select())
        self.tree.bind("<Double-1>",lambda _event:self.open_scan())
        self.tree.bind("<Return>",lambda _event:self.open_scan())

        # r10: замість вертикального PanedWindow (де нижні кнопки могли бути
        # фізично недосяжними) маємо дві незалежні підвкладки.
        self.tacho_pages=ttk.Notebook(right)
        self.tacho_pages.pack(fill="both",expand=True)

        def make_scrollable_page(title):
            page=ttk.Frame(self.tacho_pages)
            self.tacho_pages.add(page,text=title)
            canvas=tk.Canvas(page,highlightthickness=0,borderwidth=0)
            vbar=ttk.Scrollbar(page,orient="vertical",command=canvas.yview)
            canvas.configure(yscrollcommand=vbar.set)
            vbar.pack(side="right",fill="y")
            canvas.pack(side="left",fill="both",expand=True)
            content=ttk.Frame(canvas)
            window_id=canvas.create_window((0,0),window=content,anchor="nw")

            def sync_region(_event=None):
                try:
                    canvas.configure(scrollregion=canvas.bbox("all"))
                except tk.TclError:
                    pass

            def sync_width(event):
                try:
                    canvas.itemconfigure(window_id,width=max(1,event.width))
                    sync_region()
                except tk.TclError:
                    pass

            content.bind("<Configure>",sync_region,add="+")
            canvas.bind("<Configure>",sync_width,add="+")
            return page,content,canvas,vbar

        self.preview_page,self.preview_content,self.preview_page_canvas,self.preview_page_vbar = make_scrollable_page("Перегляд")
        self.results_page,self.results_content,self.results_page_canvas,self.results_page_vbar = make_scrollable_page("Результати")

        # ---- ПЕРЕГЛЯД -------------------------------------------------
        meta=ttk.LabelFrame(self.preview_content,text="Дані шайби")
        meta.pack(fill="x",padx=(2,6),pady=(4,5))
        self.v_driver=tk.StringVar(); self.v_vehicle=tk.StringVar(); self.v_date=tk.StringVar(); self.v_rot=tk.StringVar(value="0")
        ttk.Label(meta,text="Водій").grid(row=0,column=0,sticky="w",padx=6,pady=4)
        self.driver_cb=ttk.Combobox(meta,textvariable=self.v_driver,state="readonly",width=20)
        self.driver_cb.grid(row=0,column=1,sticky="ew",padx=6,pady=4)
        ttk.Label(meta,text="Автомобіль").grid(row=0,column=2,sticky="w",padx=(8,4),pady=4)
        self.vehicle_cb=ttk.Combobox(meta,textvariable=self.v_vehicle,state="readonly",width=20)
        self.vehicle_cb.grid(row=0,column=3,sticky="ew",padx=4,pady=4)
        ttk.Label(meta,text="Дата").grid(row=1,column=0,sticky="w",padx=6,pady=4)
        ttk.Entry(meta,textvariable=self.v_date,width=13).grid(row=1,column=1,sticky="ew",padx=6,pady=4)
        ttk.Label(meta,text="Поворот, °").grid(row=1,column=2,sticky="e",padx=(8,4),pady=4)
        rot_wrap=ttk.Frame(meta)
        rot_wrap.grid(row=1,column=3,sticky="ew",padx=4,pady=4)
        ttk.Entry(rot_wrap,textvariable=self.v_rot,width=7).pack(side="left")
        ttk.Button(rot_wrap,text="Зберегти",command=self.save_meta).pack(side="left",padx=(6,0))
        meta.columnconfigure(1,weight=1)
        meta.columnconfigure(3,weight=1)
        self.refresh_catalogs()

        timeline_box=ttk.LabelFrame(self.preview_content,text="Шкала дня — 24 години")
        timeline_box.pack(fill="x",padx=(2,6),pady=(0,5))
        self.timeline_box=timeline_box
        self.timeline_canvas=tk.Canvas(timeline_box,height=78,background="white",highlightthickness=1)
        self.timeline_canvas.pack(fill="x",padx=4,pady=4)
        self.timeline_canvas.bind("<Button-1>",self._timeline_click)
        self.timeline_canvas.bind("<Double-1>",self._timeline_double_click)
        self.timeline_hint=tk.StringVar(value=_tr("Оберіть шайбу"))
        ttk.Label(timeline_box,textvariable=self.timeline_hint,foreground="gray").pack(anchor="w",padx=6,pady=(0,4))

        image_frame=ttk.LabelFrame(
            self.preview_content,text="Перегляд тахокарти — подвійний клік відкриває велике вікно"
        )
        image_frame.pack(fill="both",expand=True,padx=(2,6),pady=(0,6))
        preview_bar=ttk.Frame(image_frame)
        preview_bar.pack(fill="x",padx=4,pady=(3,2))
        preview_controls=ttk.Frame(preview_bar)
        preview_controls.pack(fill="x")
        ttk.Button(preview_controls,text="Вмістити",command=lambda:self.set_preview_zoom("fit")).pack(side="left",padx=2)
        ttk.Button(preview_controls,text="100%",command=lambda:self.set_preview_zoom("actual")).pack(side="left",padx=2)
        ttk.Button(preview_controls,text="Відкрити велике вікно",command=self.open_scan).pack(side="left",padx=2)
        ttk.Button(
            preview_controls,text="До результатів →",
            command=lambda:self.tacho_pages.select(self.results_page)
        ).pack(side="left",padx=2)
        self.preview_status=tk.StringVar(value=_tr("Оберіть скан"))
        ttk.Label(preview_bar,textvariable=self.preview_status,foreground="gray").pack(anchor="w",padx=4,pady=(2,0))

        # Внутрішній Canvas зображення має власні X/Y scrollbar. Висота
        # свідомо достатня; якщо всьому блоку бракує місця, працює зовнішня
        # вертикальна прокрутка підвкладки «Перегляд».
        image_wrap=ttk.Frame(image_frame,height=390)
        image_wrap.pack(fill="both",expand=True)
        image_wrap.pack_propagate(False)
        self.image_canvas=tk.Canvas(image_wrap,background="white",highlightthickness=1)
        self.image_vbar=ttk.Scrollbar(image_wrap,orient="vertical",command=self.image_canvas.yview)
        self.image_hbar=ttk.Scrollbar(image_wrap,orient="horizontal",command=self.image_canvas.xview)
        self.image_canvas.configure(yscrollcommand=self.image_vbar.set,xscrollcommand=self.image_hbar.set)
        self.image_vbar.pack(side="right",fill="y")
        self.image_hbar.pack(side="bottom",fill="x")
        self.image_canvas.pack(side="left",fill="both",expand=True)
        self.image_canvas.create_text(20,20,anchor="nw",text="Оберіть скан",fill="gray")
        self.image_canvas.bind("<Double-1>",lambda _event:self.open_scan())
        self.image_canvas.bind("<Configure>",self._schedule_preview_render)
        self.image_canvas.bind("<MouseWheel>",self._preview_mousewheel,add="+")
        self.image_canvas.bind("<Shift-MouseWheel>",self._preview_shift_mousewheel,add="+")
        self.image_canvas.bind("<Button-4>",self._preview_mousewheel,add="+")
        self.image_canvas.bind("<Button-5>",self._preview_mousewheel,add="+")

        # ---- РЕЗУЛЬТАТИ -----------------------------------------------
        result_frame=ttk.LabelFrame(self.results_content,text="Результати розпізнавання та контроль")
        result_frame.pack(fill="both",expand=True,padx=(2,6),pady=(4,6))

        nav_bar=ttk.Frame(result_frame)
        nav_bar.pack(fill="x",pady=(2,3))
        ttk.Button(
            nav_bar,text="← До перегляду",
            command=lambda:self.tacho_pages.select(self.preview_page)
        ).pack(side="left",padx=2)
        self.candidate_var=tk.StringVar(value=_tr("Кандидатів: 0"))
        ttk.Label(nav_bar,textvariable=self.candidate_var,foreground="gray").pack(side="left",padx=(8,3))

        ib=ttk.Frame(result_frame)
        ib.pack(fill="x",pady=(2,0))
        ttk.Button(ib,text="Розпізнати / оновити",command=self.recognize_selected).pack(side="left",padx=2)
        ttk.Button(ib,text="Додати",command=self.add_interval).pack(side="left",padx=2)
        ttk.Button(ib,text="Редагувати",command=self.edit_interval).pack(side="left",padx=2)
        ttk.Button(ib,text="Видалити",command=self.delete_interval).pack(side="left",padx=2)

        protocol_bar=ttk.Frame(result_frame)
        protocol_bar.pack(fill="x",pady=(5,0))
        ttk.Button(protocol_bar,text="Підсумкова статистика",command=self.show_stats_popup).pack(side="left",padx=2)
        ttk.Button(protocol_bar,text="Протоколи контролю",command=self.show_control_protocols).pack(side="left",padx=2)
        ttk.Button(protocol_bar,text="Зберегти протокол",command=self.save_control_protocol).pack(side="left",padx=2)

        icols=("id","start","end","activity","confidence","source")
        itree_wrap=ttk.Frame(result_frame,height=330)
        itree_wrap.pack(fill="both",expand=True,pady=6)
        itree_wrap.pack_propagate(False)
        self.itree=ttk.Treeview(itree_wrap,columns=icols,show="headings",height=12)
        for c in icols:
            self.itree.column(c,width=85 if c in ("id","confidence") else 120)
        self.apply_interval_sort=configure_sortable_tree(
            self.itree,
            (
                ("id","ID","number",None),
                ("start","Початок","duration",None),
                ("end","Кінець","duration",None),
                ("activity","Активність","text",None),
                ("confidence","Впевненість","number",None),
                ("source","Джерело","text",None),
            ),
            self.table_sort_state,
            "intervals",
        )
        itree_y=ttk.Scrollbar(itree_wrap,orient="vertical",command=self.itree.yview)
        itree_x=ttk.Scrollbar(itree_wrap,orient="horizontal",command=self.itree.xview)
        self.itree.configure(yscrollcommand=itree_y.set,xscrollcommand=itree_x.set)
        self.itree.grid(row=0,column=0,sticky="nsew")
        self.itree.bind("<Double-1>",lambda _event:self.edit_interval())
        itree_y.grid(row=0,column=1,sticky="ns")
        itree_x.grid(row=1,column=0,sticky="ew")
        itree_wrap.rowconfigure(0,weight=1)
        itree_wrap.columnconfigure(0,weight=1)
        ttk.Label(
            result_frame,
            text=(
                "Автоматичне розпізнавання — лише чернетка. Перевірте/відредагуйте інтервали "
                "і збережіть «Протокол контролю». Основний графік та табель не змінюються."
            ),
            foreground="gray",wraplength=760
        ).pack(anchor="w",padx=3,pady=(0,6))
        self.stats_var=tk.StringVar(value=_tr("Оберіть шайбу"))

        # Коли користувач повертається до Перегляду, перемальовуємо fit-image
        # вже за реальними розмірами видимої підвкладки.
        def on_tacho_page_changed(_event=None):
            try:
                if self.tacho_pages.select()==str(self.preview_page):
                    self.parent.after_idle(self._render_image_preview)
            except tk.TclError:
                pass
        self.tacho_pages.bind("<<NotebookTabChanged>>",on_tacho_page_changed,add="+")

        self._initial_sashes_done=False
        def set_readable_sashes():
            try:
                if self._initial_sashes_done or not pan.winfo_ismapped():
                    return
                pan.update_idletasks()
                total_w=pan.winfo_width()
                if total_w<500:
                    return
                # Каталог близько 28%, дві робочі підвкладки отримують решту.
                pan.sashpos(0,max(180,min(320,int(total_w*0.28))))
                self._initial_sashes_done=True
            except tk.TclError:
                pass
        self._set_readable_sashes=set_readable_sashes
        pan.bind("<Map>",lambda _event:self.parent.after_idle(set_readable_sashes),add="+")
        pan.bind("<Configure>",lambda _event:self.parent.after_idle(set_readable_sashes),add="+")
        right.bind("<Configure>",lambda _event:self.parent.after_idle(set_readable_sashes),add="+")
        self.parent.after_idle(set_readable_sashes)

    def toggle_catalog(self):
        """Ховає/повертає каталог сканів, звільняючи максимум місця для прев'ю."""
        try:
            if not self.catalog_collapsed:
                try:
                    self._catalog_sash_pos=max(150,self.main_paned.sashpos(0))
                except tk.TclError:
                    pass
                self.main_paned.forget(self.catalog_pane)
                self.catalog_collapsed=True
                self.catalog_button.configure(text="Показати каталог")
            else:
                self.main_paned.insert(0,self.catalog_pane,weight=1)
                self.catalog_collapsed=False
                self.catalog_button.configure(text="Сховати каталог")
                self.parent.after_idle(
                    lambda: self.main_paned.sashpos(0,self._catalog_sash_pos)
                )
        except tk.TclError:
            pass

    def _preview_mousewheel(self,event):
        try:
            delta=getattr(event,"delta",0)
            if delta:
                step=int(-delta/120) or (-1 if delta>0 else 1)
            else:
                step=-1 if getattr(event,"num",None)==4 else 1
            self.image_canvas.yview_scroll(step,"units")
            return "break"
        except tk.TclError:
            return None

    def _preview_shift_mousewheel(self,event):
        try:
            delta=getattr(event,"delta",0)
            if delta:
                step=int(-delta/120) or (-1 if delta>0 else 1)
                self.image_canvas.xview_scroll(step,"units")
                return "break"
        except tk.TclError:
            pass
        return None

    def refresh_catalogs(self):
        if self.drivers_provider:
            self.driver_map={}
            vals=[]
            for r in self.drivers_provider() or []:
                name=" ".join(x for x in (r["last_name"],r["first_name"],r["middle_name"]) if x)
                self.driver_map[name]=r["id"]; vals.append(name)
            self.driver_cb["values"]=vals
        if self.vehicles_provider:
            self.vehicle_map={}
            vals=[]
            for r in self.vehicles_provider() or []:
                name=r["name"] if not r["plate"] else f"{r['name']} [{r['plate']}]"
                self.vehicle_map[name]=r["id"]; vals.append(name)
            self.vehicle_cb["values"]=vals

    def _selected(self):
        s=self.tree.selection()
        if not s: return None
        return tdb().execute("SELECT * FROM discs WHERE id=?",(self.tree.item(s[0],"values")[0],)).fetchone()

    def load(self):
        selected_ids=tuple(self.tree.selection())
        for x in self.tree.get_children(): self.tree.delete(x)
        con=tdb(); rows=con.execute("SELECT * FROM discs ORDER BY id DESC").fetchall(); con.close()
        for r in rows:
            self.tree.insert(
                "","end",iid=str(r["id"]),
                values=(r["id"],r["scan_name"],r["disc_no"],r["disc_date"],_tr(str(r["status"])))
            )
        self.apply_disc_sort()
        restore_tree_selection(self.tree,selected_ids)

    def focus_disc(self, disc_id):
        """Focus one existing tachograph record without triggering recognition."""
        try:
            target = int(disc_id)
        except (TypeError, ValueError):
            raise ValueError("Некоректний ID тахокарти.")
        self.load()
        iid = str(target)
        if not self.tree.exists(iid):
            raise ValueError("Тахокарту Taxo #%d не знайдено." % target)
        if getattr(self, "catalog_collapsed", False):
            self.toggle_catalog()
        self.tree.selection_set(iid)
        self.tree.focus(iid)
        self.tree.see(iid)
        self.select(allow_legacy_recognition=False)
        return True

    def select(self, allow_legacy_recognition=True):
        r=self._selected()
        if not r:return
        self.current_id=r["id"]; self.v_date.set(self.fdate(r["disc_date"] or "")); self.v_rot.set(str(r["rotation_deg"] or 0))
        self.refresh_catalogs()
        did=r["driver_id"]; vid=r["vehicle_id"]
        self.v_driver.set(next((k for k,v in self.driver_map.items() if str(v)==str(did)), ""))
        self.v_vehicle.set(next((k for k,v in self.vehicle_map.items() if str(v)==str(vid)), ""))
        self.show_image(r)
        self.load_intervals()
        # Старі тестові записи могли мати статус «Розпізнано», але не містити
        # рядків інтервалів. У такому разі одразу добудовуємо кандидати.
        if allow_legacy_recognition and r["radius"] and not self.itree.get_children():
            try:
                items=_polar_signal(scan_path(r["source_path"]),r["cx"],r["cy"],r["radius"],float(r["rotation_deg"] or 0))
                con=tdb(); con.execute("DELETE FROM intervals WHERE disc_id=?",(r["id"],))
                for a,b,act,conf in items:
                    con.execute("INSERT INTO intervals(disc_id,start_min,end_min,activity,confidence,source) VALUES(?,?,?,?,?,?)",(r["id"],a,b,act,conf,"auto"))
                con.execute("UPDATE discs SET status=? WHERE id=?",(f"Розпізнано — {len(items)} кандидатів",r["id"]))
                con.commit(); con.close()
                self.load_intervals()
            except Exception:
                pass
        self.candidate_var.set(f"Кандидатів: {len(self.itree.get_children())}")
        if hasattr(self,"stats_var"): self.update_stats()

    def _schedule_preview_render(self,_event=None):
        if self.preview_zoom_mode!="fit" or self.preview_image is None:
            return
        if self._preview_resize_after is not None:
            try:self.parent.after_cancel(self._preview_resize_after)
            except tk.TclError:pass
        self._preview_resize_after=self.parent.after(120,self._render_image_preview)

    def set_preview_zoom(self,mode):
        self.preview_zoom_mode="actual" if mode=="actual" else "fit"
        self._render_image_preview()

    def toggle_preview_space(self):
        """Legacy compatibility: r10 switches between Preview and Results tabs."""
        try:
            current=self.tacho_pages.select()
            if current==str(self.preview_page):
                self.tacho_pages.select(self.results_page)
            else:
                self.tacho_pages.select(self.preview_page)
                self.parent.after_idle(self._render_image_preview)
        except tk.TclError:
            pass

    def _render_image_preview(self):
        self._preview_resize_after=None
        if self.preview_image is None:
            return
        canvas_width=self.image_canvas.winfo_width()
        canvas_height=self.image_canvas.winfo_height()
        if self.preview_zoom_mode=="fit" and (canvas_width<40 or canvas_height<40):
            self._schedule_preview_render()
            return
        fit=self.preview_zoom_mode=="fit"
        width,height,scale=preview_dimensions(
            self.preview_image.width,self.preview_image.height,
            canvas_width,canvas_height,fit=fit
        )
        shown=self.preview_image
        if (width,height)!=(shown.width,shown.height):
            shown=shown.resize((width,height),Image.Resampling.LANCZOS)
        self.photo=ImageTk.PhotoImage(shown)
        self.image_canvas.delete("all")
        x=0 if not fit else max(0,(canvas_width-width)//2)
        y=0 if not fit else max(0,(canvas_height-height)//2)
        self.image_canvas.create_image(x,y,anchor="nw",image=self.photo)
        self.image_canvas.configure(scrollregion=(0,0,max(width,canvas_width),max(height,canvas_height)))
        self.image_canvas.xview_moveto(0)
        self.image_canvas.yview_moveto(0)
        self.preview_status.set(
            _tr("100% — доступна прокрутка") if not fit else f"{_tr('Вміщено у вікно')} — {round(scale*100)}%"
        )

    def show_image(self,r):
        if Image is None:
            self.preview_status.set(_tr("Перегляд недоступний: не встановлено Pillow"))
            return
        try:
            im=Image.open(scan_path(r["source_path"])).convert("RGB")
            draw=ImageDraw.Draw(im)
            if r["cx"] and r["radius"]:
                draw.ellipse((r["cx"]-r["radius"],r["cy"]-r["radius"],
                              r["cx"]+r["radius"],r["cy"]+r["radius"]),
                             outline=(220,30,30),width=max(3,int(r["radius"]*0.01)))
            self.preview_image=im
            self.preview_zoom_mode="fit"
            self.preview_status.set(_tr("Завантаження перегляду…"))
            self.parent.after_idle(self._render_image_preview)
        except Exception as e:
            self.preview_image=None
            self.preview_status.set(_tr("Не вдалося відкрити скан"))
            self.image_canvas.delete("all")
            self.image_canvas.create_text(20,20,anchor="nw",text=str(e),fill="red")

    def import_scan(self):
        paths=filedialog.askopenfilenames(parent=self.parent,title="Виберіть скани шайб",filetypes=[("Зображення","*.jpg *.jpeg *.png *.bmp"),("Усі файли","*.*")])
        if not paths:return
        for p in paths:
            self._import_one(Path(p))
        self.load()
        self.recognize_unprocessed(silent=True)

    def _import_one(self,p):
        dest=SCAN_DIR/f"{datetime.now().strftime('%Y%m%d_%H%M%S_%f')}_{p.name}"
        shutil.copy2(p,dest)
        circles=detect_discs(dest)
        detected_circle=bool(circles)
        con=tdb()
        if not detected_circle: circles=[(0,0,0)]
        for i,(cx,cy,r) in enumerate(circles,1):
            con.execute("INSERT INTO discs(source_path,scan_name,disc_no,cx,cy,radius,created_at) VALUES(?,?,?,?,?,?,?)",(stored_scan_path(dest),p.name,i,cx,cy,r,datetime.now().isoformat(timespec="seconds")))
        con.commit();con.close()
        if not detected_circle:
            messagebox.showwarning(
                "Шайба",
                f"Не вдалося автоматично знайти коло у {p.name}. Її можна буде налаштувати вручну.",
                parent=self.parent,
            )

    def recognize_unprocessed(self, silent=False):
        """Розпізнає лише шайби без інтервалів; вже перевірені дані не замінює."""
        read_con=tdb()
        try:
            rows=read_con.execute(
                """
                SELECT d.*
                FROM discs d
                WHERE d.radius IS NOT NULL
                  AND d.radius>0
                  AND NOT EXISTS (
                      SELECT 1 FROM intervals i WHERE i.disc_id=d.id
                  )
                ORDER BY d.id
                """
            ).fetchall()
        finally:
            read_con.close()
        if not rows:
            if not silent:
                messagebox.showinfo(
                    "Розпізнавання",
                    "Немає нерозпізнаних тахокарт без інтервалів.",
                    parent=self.parent,
                )
            return 0

        total=0
        con=tdb()
        for r in rows:
            rot=float(r["rotation_deg"] or 0)
            items=_polar_signal(
                scan_path(r["source_path"]),r["cx"],r["cy"],r["radius"],rot
            )
            for a,b,act,conf in items:
                con.execute(
                    "INSERT INTO intervals(disc_id,start_min,end_min,activity,confidence,source) "
                    "VALUES(?,?,?,?,?,?)",
                    (r["id"],a,b,act,conf,"auto"),
                )
            con.execute(
                "UPDATE discs SET status=? WHERE id=?",
                (f"Розпізнано — {len(items)} кандидатів",r["id"]),
            )
            total += len(items)
        con.commit()
        con.close()
        self.load()
        if not silent:
            messagebox.showinfo(
                "Розпізнавання",
                f"Оброблено нових/порожніх тахокарт: {len(rows)}. "
                f"Створено кандидатів інтервалів: {total}.",
                parent=self.parent,
            )
        return len(rows)

    def recognize_all(self, silent=False):
        read_con=tdb()
        try:
            rows=read_con.execute(
                "SELECT * FROM discs WHERE radius IS NOT NULL AND radius>0 ORDER BY id"
            ).fetchall()
            existing_count=read_con.execute(
                """
                SELECT COUNT(*)
                FROM intervals i
                JOIN discs d ON d.id=i.disc_id
                WHERE d.radius IS NOT NULL AND d.radius>0
                """
            ).fetchone()[0]
        finally:
            read_con.close()
        if not rows:
            messagebox.showwarning("Розпізнавання","Немає шайб із знайденим колом.",parent=self.parent); return
        if existing_count and not silent:
            if not messagebox.askyesno(
                "Повторне розпізнавання",
                "Повторне розпізнавання всіх тахокарт замінить усі поточні інтервали "
                "(у тому числі відредаговані вручну).\n\nПродовжити?",
                parent=self.parent,
            ):
                return
        total=0
        con=tdb()
        for r in rows:
            rot=float(r["rotation_deg"] or 0)
            items=_polar_signal(scan_path(r["source_path"]),r["cx"],r["cy"],r["radius"],rot)
            con.execute("DELETE FROM intervals WHERE disc_id=?",(r["id"],))
            for a,b,act,conf in items:
                con.execute("INSERT INTO intervals(disc_id,start_min,end_min,activity,confidence,source) VALUES(?,?,?,?,?,?)",(r["id"],a,b,act,conf,"auto"))
            con.execute("UPDATE discs SET status=? WHERE id=?",(f"Розпізнано — {len(items)} кандидатів",r["id"]))
            total += len(items)
        con.commit(); con.close(); self.load();
        if not silent:
            messagebox.showinfo("Розпізнавання",f"Оброблено шайб: {len(rows)}. Створено кандидатів інтервалів: {total}.\n\nЦе попереднє розпізнавання: результати потрібно перевірити по зображенню.",parent=self.parent)

    def recognize_selected(self):
        r=self._selected()
        if not r:return
        if not r["radius"]: messagebox.showwarning("Розпізнавання","Для цієї шайби не знайдено коло.",parent=self.parent);return
        check_con=tdb()
        try:
            existing_count=check_con.execute(
                "SELECT COUNT(*) FROM intervals WHERE disc_id=?",
                (r["id"],),
            ).fetchone()[0]
        finally:
            check_con.close()
        if existing_count:
            if not messagebox.askyesno(
                "Повторне розпізнавання",
                "Ця дія замінить усі поточні інтервали тахокарти, "
                "включно з ручними правками.\n\nПродовжити?",
                parent=self.parent,
            ):
                return
        try: rot=float(self.v_rot.get().replace(",","."))
        except: rot=0
        items=_polar_signal(scan_path(r["source_path"]),r["cx"],r["cy"],r["radius"],rot)
        con=tdb(); con.execute("DELETE FROM intervals WHERE disc_id=?",(r["id"],))
        for a,b,act,conf in items: con.execute("INSERT INTO intervals(disc_id,start_min,end_min,activity,confidence,source) VALUES(?,?,?,?,?,?)",(r["id"],a,b,act,conf,"auto"))
        con.execute("UPDATE discs SET rotation_deg=?,status=? WHERE id=?",(rot,"Розпізнано — перевірити",r["id"])); con.commit();con.close()
        self.select()
        messagebox.showinfo("Розпізнавання",f"Створено кандидатів інтервалів: {len(items)}. Це чернетка, її потрібно перевірити по зображенню.",parent=self.parent)

    def save_meta(self):
        if not self.current_id:return
        try: rot=float(self.v_rot.get().replace(",","."))
        except: messagebox.showerror("Помилка","Поворот має бути числом.",parent=self.parent);return
        did=self.driver_map.get(self.v_driver.get()) or None; vid=self.vehicle_map.get(self.v_vehicle.get()) or None
        try: disc_date=self.pdate(self.v_date.get()) if self.v_date.get().strip() else ""
        except ValueError:
            messagebox.showerror("Помилка","Дата шайби має бути у форматі ДД.ММ.РРРР.",parent=self.parent); return
        con=tdb(); con.execute("UPDATE discs SET driver_id=?,vehicle_id=?,disc_date=?,rotation_deg=? WHERE id=?",(did,vid,disc_date,rot,self.current_id)); con.commit();con.close();self.load();self.select()

    def load_intervals(self):
        selected_ids=tuple(self.itree.selection())
        for x in self.itree.get_children(): self.itree.delete(x)
        if not self.current_id:return
        con=tdb(); rows=con.execute("SELECT * FROM intervals WHERE disc_id=? ORDER BY start_min",(self.current_id,)).fetchall(); con.close()
        for r in rows:
            self.itree.insert(
                "","end",iid=str(r["id"]),
                values=(r["id"],self.fm(r["start_min"]),self.fm(r["end_min"]),r["activity"],r["confidence"],r["source"])
            )
        self.apply_interval_sort()
        restore_tree_selection(self.itree,selected_ids)
        if hasattr(self,"candidate_var"):
            self.candidate_var.set(f"Кандидатів: {len(rows)}")
        if hasattr(self,"stats_var"): self.update_stats()
        self.draw_timeline(rows)

    @staticmethod
    def fm(m): return f"{(int(m)%1440)//60:02d}:{int(m)%60:02d}"

    @staticmethod
    def fdate(s):
        if not s: return ""
        try: return datetime.strptime(s, "%Y-%m-%d").strftime("%d.%m.%Y")
        except ValueError: return s

    @staticmethod
    def pdate(s):
        return datetime.strptime(s.strip(), "%d.%m.%Y").date().isoformat()
    @staticmethod
    def parse(t):
        parts=t.strip().split(":")
        if len(parts)!=2:
            raise ValueError("Час має містити години і хвилини")
        h,m=map(int,parts)
        if not (0<=h<24 and 0<=m<60):
            raise ValueError("Час поза межами доби")
        return h*60+m


    def update_stats(self):
        if not hasattr(self,"stats_var"):
            return _tr("Оберіть шайбу")
        if not self.current_id:
            self.stats_var.set(_tr("Оберіть шайбу"))
            return "Оберіть шайбу"
        r=self._selected()
        if not r:
            self.stats_var.set(_tr("Оберіть шайбу"))
            return "Оберіть шайбу"
        rows=tdb().execute("SELECT * FROM intervals WHERE disc_id=? ORDER BY start_min",(self.current_id,)).fetchall()
        totals={"Керування":0,"Інша робота":0,"Відпочинок":0,"Готовність":0,"Невизначено":0}
        for x in rows:
            dur=(int(x["end_min"])-int(x["start_min"]))%1440
            totals[x["activity"]]=totals.get(x["activity"],0)+dur
        def hh(mm): return f"{mm//60} {_tr('год')} {mm%60:02d} {_tr('хв')}"
        max_speed=estimate_max_speed(scan_path(r["source_path"]),r["cx"],r["cy"],r["radius"],float(r["rotation_deg"] or 0)) if r["radius"] else None
        max_txt=f"{max_speed} {_tr('км/год (орієнтовно)')}" if max_speed is not None else _tr("не визначено")
        msg=(f"{_tr('Кандидатів/інтервалів')}: {len(rows)}\n"
             f"{_tr('Час керування')}: {hh(totals.get('Керування',0))}\n"
             f"{_tr('Інша робота')}: {hh(totals.get('Інша робота',0))}\n"
             f"{_tr('Відпочинок')}: {hh(totals.get('Відпочинок',0))}\n"
             f"{_tr('Готовність')}: {hh(totals.get('Готовність',0))}\n"
             f"{_tr('Невизначено')}: {hh(totals.get('Невизначено',0))}\n"
             f"{_tr('Максимальна швидкість')}: {max_txt}\n"
             f"{_tr('Стан шайби')}: {_tr(str(r['status']))}")
        self.stats_var.set(msg)
        return msg

    def show_stats_popup(self):
        msg = self.update_stats()
        win = tk.Toplevel(self.parent)
        win.title("Підсумкова статистика тахокарти")
        fit_window_to_screen(win,560,390,500,340)
        win.transient(self.parent)

        frame = ttk.Frame(win, padding=12)
        frame.pack(fill="both", expand=True)
        ttk.Label(
            frame,
            text="Підсумкова статистика шайби",
            font=("TkDefaultFont", 11, "bold")
        ).pack(anchor="w", pady=(0, 10))

        txt = tk.Text(frame, wrap="word", height=14, width=60)
        txt.pack(fill="both", expand=True)
        txt.insert("1.0", str(msg or "Немає даних для статистики."))
        txt.configure(state="disabled")

        ttk.Button(frame, text="Закрити", command=win.destroy).pack(
            anchor="e", pady=(10, 0)
        )

    @staticmethod
    def _activity_style(activity):
        # Візуальні позначення лише для орієнтації оператора.
        return {
            "Керування": ("#d9ecff", "#1f4e79"),
            "Інша робота": ("#fff0c2", "#7a5200"),
            "Відпочинок": ("#dff3df", "#2f6b2f"),
            "Готовність": ("#eadcf8", "#5d3f7d"),
            "Невизначено": ("#f0f0f0", "#555555"),
        }.get(activity, ("#ececec", "#555555"))

    def draw_timeline(self, rows=None):
        if not hasattr(self, "timeline_canvas"):
            return
        c=self.timeline_canvas
        c.delete("all")
        width=max(720, c.winfo_width())
        if width < 100:
            width=900
        height=115
        left=42
        right=16
        top=24
        bottom=26
        usable=max(100,width-left-right)
        axis_y=top+32
        c.create_text(left, 10, anchor="w", text="00:00")
        for h in range(25):
            x=left + usable*h/24
            c.create_line(x, axis_y-8, x, axis_y+8, fill="#888888")
            if h < 24:
                label=f"{h:02d}"
                c.create_text(x, axis_y+18, anchor="n", text=label, fill="#555555")
        c.create_line(left,axis_y,left+usable,axis_y,fill="#555555",width=2)

        if rows is None and getattr(self,"current_id",None):
            rows=tdb().execute(
                "SELECT * FROM intervals WHERE disc_id=? ORDER BY start_min",
                (self.current_id,)
            ).fetchall()
        rows=rows or []

        if not self.current_id:
            c.create_text(width/2, 66, text="Оберіть шайбу", fill="#888888")
            self.timeline_hint.set(_tr("Оберіть шайбу"))
            return

        # Two visual lanes: the first for activity, the second for overlaps/conflicts.
        lane_top=axis_y-3
        lane_h=18
        drawn=0
        for r in rows:
            start=int(r["start_min"]) % 1440
            end=int(r["end_min"]) % 1440
            if end == start:
                end = start + 1
            segments=[(start,min(end,1440))]
            if end > 1440:
                segments.append((0,end-1440))
            fill, outline=self._activity_style(r["activity"])
            for a,b in segments:
                x1=left + usable*a/1440
                x2=left + usable*b/1440
                if x2-x1 < 2:
                    x2=x1+2
                c.create_rectangle(x1,lane_top,x2,lane_top+lane_h,fill=fill,outline=outline)
                if x2-x1 >= 42:
                    c.create_text((x1+x2)/2,lane_top+lane_h/2,text=r["activity"],fill=outline,font=("TkDefaultFont",8))
            drawn += 1

        legend_y=94
        x=left
        seen=[]
        for r in rows:
            act=r["activity"]
            if act in seen: continue
            seen.append(act)
            fill, outline=self._activity_style(act)
            c.create_rectangle(x,legend_y,x+14,legend_y+12,fill=fill,outline=outline)
            c.create_text(x+18,legend_y+6,anchor="w",text=act,fill=outline,font=("TkDefaultFont",8))
            x += 110 + len(act)*3
            if x > width-120: break

        self.timeline_hint.set(
            f"Періодів: {len(rows)}. Подвійний клік по шкалі — відкрити редактор інтервалу."
        )

    def _timeline_interval_at(self, event):
        if not self.current_id:
            return None
        rows=tdb().execute(
            "SELECT * FROM intervals WHERE disc_id=? ORDER BY start_min",
            (self.current_id,)
        ).fetchall()
        if not rows:
            return None
        width=max(720, self.timeline_canvas.winfo_width())
        left=42
        right=16
        usable=max(100,width-left-right)
        minute=int(round((event.x-left)*1440/usable))
        minute=max(0,min(1439,minute))
        chosen=None
        for r in rows:
            s=int(r["start_min"])%1440
            e=int(r["end_min"])%1440
            if e <= s: e += 1440
            m=minute if minute >= s else minute+1440
            if s <= m <= e:
                return r
        return None

    def _select_interval_row(self, interval_id):
        for item in self.itree.get_children():
            values=self.itree.item(item,"values")
            if values and str(values[0])==str(interval_id):
                self.itree.selection_set(item)
                self.itree.focus(item)
                self.itree.see(item)
                return True
        return False

    def _timeline_click(self, event):
        chosen=self._timeline_interval_at(event)
        if chosen:
            self._select_interval_row(chosen["id"])
            self.timeline_hint.set(
                f"Вибрано {self.fm(chosen['start_min'])}–{self.fm(chosen['end_min'])}: {chosen['activity']}. "
                "Подвійний клік — редагувати."
            )

    def _timeline_double_click(self, event):
        chosen=self._timeline_interval_at(event)
        if chosen:
            self._select_interval_row(chosen["id"])
            self.interval_form(chosen)

    def add_interval(self): self.interval_form()
    def edit_interval(self):
        s=self.itree.selection()
        if s:
            rid=int(self.itree.item(s[0],"values")[0]); con=tdb();r=con.execute("SELECT * FROM intervals WHERE id=?",(rid,)).fetchone();con.close();self.interval_form(r)
    def interval_form(self,r=None):
        if not self.current_id:return
        w=tk.Toplevel(self.parent);w.title("Інтервал шайби");fit_window_to_screen(w,460,300,430,280);w.transient(self.parent);w.grab_set()
        sv=tk.StringVar(value=self.fm(r["start_min"]) if r else "08:00");ev=tk.StringVar(value=self.fm(r["end_min"]) if r else "17:00");av=tk.StringVar(value=r["activity"] if r else "Керування");nv=tk.StringVar(value=r["note"] if r else "")
        for i,(lab,var) in enumerate((("Початок",sv),("Кінець",ev),("Активність",av),("Примітка",nv))):
            ttk.Label(w,text=lab).grid(row=i,column=0,sticky="w",padx=10,pady=8)
            if lab=="Активність": ttk.Combobox(w,textvariable=var,state="readonly",values=("Керування","Інша робота","Відпочинок","Готовність","Невизначено"),width=28).grid(row=i,column=1,padx=10,pady=8)
            else: ttk.Entry(w,textvariable=var,width=32).grid(row=i,column=1,padx=10,pady=8)
        def save():
            try:a=self.parse(sv.get());b=self.parse(ev.get())
            except ValueError:
                messagebox.showerror("Помилка","Час у форматі ГГ:ХХ, від 00:00 до 23:59.",parent=w)
                return
            if r:
                rid=r["id"];con=tdb();con.execute("UPDATE intervals SET start_min=?,end_min=?,activity=?,source='manual',note=? WHERE id=?",(a,b,av.get(),nv.get(),rid))
            else:
                con=tdb();con.execute("INSERT INTO intervals(disc_id,start_min,end_min,activity,confidence,source,note) VALUES(?,?,?,?,?,?,?)",(self.current_id,a,b,av.get(),1.0,"manual",nv.get()))
            con.commit();con.close();w.destroy();self.load_intervals()
        actions=ttk.Frame(w)
        actions.grid(row=5,column=0,columnspan=2,sticky="e",padx=10,pady=12)
        cancel = guard_form_close(w, sv, ev, av, nv)
        ttk.Button(actions,text="Скасувати",command=cancel).pack(side="left",padx=(0,8))
        ttk.Button(actions,text="Зберегти",command=save).pack(side="left")

    def delete_interval(self):
        s=self.itree.selection()
        if not s:return
        values=self.itree.item(s[0],"values")
        rid=int(values[0])
        description=""
        if len(values)>=4:
            description=f" {values[1]}–{values[2]} ({_tr(str(values[3]))})"
        if not messagebox.askyesno(
            "Видалення інтервалу",
            f"{_tr('Видалити інтервал')}{description}?\n\n{_tr('Цю дію не можна скасувати.')}",
            parent=self.parent,
        ):
            return
        con=tdb();con.execute("DELETE FROM intervals WHERE id=?",(rid,));con.commit();con.close();self.load_intervals()

    def delete_selected(self):
        r=self._selected()
        if not r:return
        if not messagebox.askyesno(
            "Підтвердження",
            "Видалити цю тахокарту?\n\n"
            "Якщо для неї вже збережено контрольний протокол, Taxo збереже історію "
            "і не дозволить видалення.",
            parent=self.parent,
        ):
            return
        con=tdb()
        try:
            delete_disc_preserving_control_history(con,r["id"])
            con.commit()
        except ValueError as exc:
            con.rollback()
            messagebox.showwarning(
                "Історія контролю захищена",
                str(exc),
                parent=self.parent,
            )
            return
        except sqlite3.IntegrityError as exc:
            con.rollback()
            messagebox.showerror(
                "Історія контролю захищена",
                "Taxo зупинив видалення, щоб не втратити збережений протокол контролю.\n\n"
                f"{exc}",
                parent=self.parent,
            )
            return
        finally:
            con.close()
        self.current_id=None
        self.load()

    def open_scan(self):
        """Відкрити скан в окремому вікні, не замінюючи поле розпізнавання."""
        r=self._selected()
        if not r:return
        if Image is None:
            try: open_external(scan_path(r["source_path"]))
            except Exception: pass
            return
        try:
            win=tk.Toplevel(self.parent)
            win.title(f"Скан шайби — {r['scan_name']} №{r['disc_no']}")
            fit_window_to_screen(win,1000,800,700,500)
            win.transient(self.parent)
            toolbar=ttk.Frame(win)
            toolbar.pack(fill="x",padx=8,pady=(8,2))
            view_mode=tk.StringVar(value="fit")
            view_status=tk.StringVar(value=_tr("Завантаження…"))

            outer=ttk.Frame(win)
            outer.pack(fill="both",expand=True,padx=8,pady=(2,6))
            canvas=tk.Canvas(outer,background="white",highlightthickness=1)
            vs=ttk.Scrollbar(outer,orient="vertical",command=canvas.yview)
            hs=ttk.Scrollbar(outer,orient="horizontal",command=canvas.xview)
            canvas.configure(yscrollcommand=vs.set,xscrollcommand=hs.set)
            vs.pack(side="right",fill="y"); hs.pack(side="bottom",fill="x"); canvas.pack(side="left",fill="both",expand=True)
            im=Image.open(scan_path(r["source_path"])).convert("RGB")
            draw=ImageDraw.Draw(im)
            if r["cx"] and r["radius"]:
                draw.ellipse((r["cx"]-r["radius"],r["cy"]-r["radius"],r["cx"]+r["radius"],r["cy"]+r["radius"]),outline=(220,30,30),width=max(3,int(r["radius"]*0.01)))
            render_after={"id":None}

            def render():
                render_after["id"]=None
                fit=view_mode.get()=="fit"
                cw=max(120,canvas.winfo_width())
                ch=max(100,canvas.winfo_height())
                width,height,scale=preview_dimensions(im.width,im.height,cw,ch,fit=fit)
                shown=im if (width,height)==(im.width,im.height) else im.resize(
                    (width,height),Image.Resampling.LANCZOS
                )
                photo=ImageTk.PhotoImage(shown)
                canvas.delete("all")
                x=0 if not fit else max(0,(cw-width)//2)
                y=0 if not fit else max(0,(ch-height)//2)
                canvas.create_image(x,y,anchor="nw",image=photo)
                canvas.configure(scrollregion=(0,0,max(width,cw),max(height,ch)))
                canvas.xview_moveto(0); canvas.yview_moveto(0)
                canvas.image=photo
                view_status.set(
                    "100% — використовуйте прокрутку" if not fit
                    else f"Вміщено повністю — {round(scale*100)}%"
                )

            def schedule_render(_event=None):
                if view_mode.get()!="fit":
                    return
                if render_after["id"] is not None:
                    try:win.after_cancel(render_after["id"])
                    except tk.TclError:pass
                render_after["id"]=win.after(100,render)

            def set_mode(mode):
                view_mode.set(mode)
                render()

            ttk.Button(toolbar,text="Вмістити повністю",command=lambda:set_mode("fit")).pack(side="left",padx=2)
            ttk.Button(toolbar,text="100%",command=lambda:set_mode("actual")).pack(side="left",padx=2)
            ttk.Label(toolbar,textvariable=view_status,foreground="gray").pack(side="left",padx=(12,2))
            canvas.bind("<Configure>",schedule_render)
            ttk.Button(win,text="Закрити",command=win.destroy).pack(pady=(0,6))
            win.after_idle(render)
        except Exception as e:
            messagebox.showerror("Скан",str(e),parent=self.parent)

    @staticmethod
    def _duration_minutes(row):
        start=int(row["start_min"])
        end=int(row["end_min"])
        dur=(end-start)%1440
        return dur if dur else 0

    def _protocol_snapshot(self, disc_row, rows):
        totals={
            "Керування":0,
            "Інша робота":0,
            "Відпочинок":0,
            "Готовність":0,
            "Невизначено":0,
        }
        lines=[]
        for x in rows:
            dur=self._duration_minutes(x)
            totals[x["activity"]]=totals.get(x["activity"],0)+dur
            lines.append(
                f"{self.fm(x['start_min'])}–{self.fm(x['end_min'])} | "
                f"{x['activity']} | {dur//60}:{dur%60:02d} | "
                f"джерело: {x['source']} | впевненість: {x['confidence']}"
            )

        max_speed=estimate_max_speed(
            scan_path(disc_row["source_path"]),disc_row["cx"],disc_row["cy"],
            disc_row["radius"],float(disc_row["rotation_deg"] or 0)
        ) if disc_row["radius"] else None

        driver_name=self.v_driver.get().strip()
        vehicle_name=self.v_vehicle.get().strip()
        disc_date=self.v_date.get().strip()

        header=[
            "ПРОТОКОЛ КОНТРОЛЮ ТАХОКАРТИ",
            f"Скан: {disc_row['scan_name']} / шайба №{disc_row['disc_no']}",
            f"Водій: {driver_name or 'не вказано'}",
            f"Автомобіль: {vehicle_name or 'не вказано'}",
            f"Дата тахокарти: {disc_date or 'не вказано'}",
            "",
            f"Інтервалів: {len(rows)}",
            f"Керування: {totals.get('Керування',0)//60}:{totals.get('Керування',0)%60:02d}",
            f"Інша робота: {totals.get('Інша робота',0)//60}:{totals.get('Інша робота',0)%60:02d}",
            f"Відпочинок: {totals.get('Відпочинок',0)//60}:{totals.get('Відпочинок',0)%60:02d}",
            f"Готовність: {totals.get('Готовність',0)//60}:{totals.get('Готовність',0)%60:02d}",
            f"Невизначено: {totals.get('Невизначено',0)//60}:{totals.get('Невизначено',0)%60:02d}",
            f"Максимальна швидкість: {max_speed if max_speed is not None else 'не визначено'}"
                + (" км/год (орієнтовно)" if max_speed is not None else ""),
            "",
            "ІНТЕРВАЛИ:",
        ]
        snapshot="\n".join(header+lines)
        return totals,max_speed,snapshot

    def save_control_protocol(self):
        """Зберігає контрольний знімок тахокарти. Основний графік не змінює."""
        if not self.current_id:
            messagebox.showwarning(
                "Протокол контролю","Оберіть тахокарту.",parent=self.parent
            )
            return

        disc=tdb().execute(
            "SELECT * FROM discs WHERE id=?",(self.current_id,)
        ).fetchone()
        rows=tdb().execute(
            "SELECT * FROM intervals WHERE disc_id=? ORDER BY start_min",
            (self.current_id,)
        ).fetchall()

        if not rows:
            messagebox.showwarning(
                "Протокол контролю",
                "Спочатку створіть/перевірте інтервали тахокарти.",
                parent=self.parent
            )
            return

        did=self.driver_map.get(self.v_driver.get()) or None
        vid=self.vehicle_map.get(self.v_vehicle.get()) or None

        if not did or not self.v_date.get().strip():
            messagebox.showwarning(
                "Протокол контролю",
                "Для протоколу виберіть водія та вкажіть дату тахокарти.",
                parent=self.parent
            )
            return

        # Спочатку зберігаємо метадані самої шайби.
        try:
            disc_date=self.pdate(self.v_date.get())
        except ValueError:
            messagebox.showerror(
                "Протокол контролю",
                "Дата тахокарти має бути у форматі ДД.ММ.РРРР.",
                parent=self.parent
            )
            return

        auto_count=sum(1 for x in rows if (x["source"] or "")=="auto")
        if auto_count:
            if not messagebox.askyesno(
                "Протокол контролю",
                f"У протоколі ще є автоматично розпізнані інтервали: {auto_count}.\n\n"
                "Вони є чернетковими. Зберегти контрольний протокол у такому вигляді?",
                parent=self.parent
            ):
                return

        totals,max_speed,snapshot=self._protocol_snapshot(disc,rows)

        con=tdb()
        try:
            con.execute(
                """UPDATE discs
                      SET driver_id=?,vehicle_id=?,disc_date=?,
                          status='Контрольний протокол збережено'
                    WHERE id=?""",
                (did,vid,disc_date,self.current_id)
            )
            cur=con.execute(
                """INSERT INTO control_protocols(
                    disc_id,driver_id,vehicle_id,disc_date,scan_name,
                    interval_count,driving_min,other_work_min,rest_min,
                    availability_min,undefined_min,max_speed_est,status,
                    snapshot_text,created_at
                ) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (
                    self.current_id,did,vid,disc_date,disc["scan_name"],
                    len(rows),
                    totals.get("Керування",0),
                    totals.get("Інша робота",0),
                    totals.get("Відпочинок",0),
                    totals.get("Готовність",0),
                    totals.get("Невизначено",0),
                    max_speed,
                    "Контрольний — без зміни графіка",
                    snapshot,
                    datetime.now().isoformat(timespec="seconds")
                )
            )
            protocol_id=cur.lastrowid
            con.commit()
        finally:
            con.close()

        self.load()
        messagebox.showinfo(
            "Протокол контролю",
            f"Протокол №{protocol_id} збережено.\n\n"
            "Основний графік і табель НЕ змінювалися.",
            parent=self.parent
        )

    def show_control_protocols(self):
        win=tk.Toplevel(self.parent)
        win.title("Протоколи контролю тахокарт")
        fit_window_to_screen(win,1000,560,760,460)
        win.transient(self.parent)
        win.resizable(True,True)

        outer=ttk.Frame(win,padding=8)
        outer.pack(fill="both",expand=True)

        cols=("id","created","date","scan","intervals","drive","speed","status")
        tree=ttk.Treeview(outer,columns=cols,show="headings",selectmode="browse")
        heads={
            "id":"№","created":"Створено","date":"Дата тахокарти","scan":"Скан",
            "intervals":"Інтервали","drive":"Керування","speed":"Max швидк.",
            "status":"Статус"
        }
        widths={
            "id":55,"created":145,"date":105,"scan":200,
            "intervals":80,"drive":90,"speed":100,"status":210
        }
        for c in cols:
            tree.heading(c,text=heads[c])
            tree.column(c,width=widths[c],anchor="w")

        y=ttk.Scrollbar(outer,orient="vertical",command=tree.yview)
        x=ttk.Scrollbar(outer,orient="horizontal",command=tree.xview)
        tree.configure(yscrollcommand=y.set,xscrollcommand=x.set)
        tree.grid(row=0,column=0,sticky="nsew")
        y.grid(row=0,column=1,sticky="ns")
        x.grid(row=1,column=0,sticky="ew")
        outer.rowconfigure(0,weight=2)
        outer.columnconfigure(0,weight=1)

        con=tdb()
        protocols=con.execute(
            "SELECT * FROM control_protocols ORDER BY id DESC"
        ).fetchall()
        con.close()

        by_id={}
        for p in protocols:
            by_id[str(p["id"])]=p
            created=(p["created_at"] or "").replace("T"," ")[:19]
            drive=f"{int(p['driving_min'] or 0)//60}:{int(p['driving_min'] or 0)%60:02d}"
            speed=(f"{p['max_speed_est']} км/год" if p["max_speed_est"] is not None else "")
            tree.insert(
                "","end",iid=str(p["id"]),
                values=(
                    p["id"],created,self.fdate(p["disc_date"] or ""),
                    p["scan_name"],p["interval_count"],drive,speed,_tr(str(p["status"]))
                )
            )

        detail=tk.Text(outer,wrap="word",height=11)
        detail.grid(row=2,column=0,columnspan=2,sticky="nsew",pady=(8,0))
        outer.rowconfigure(2,weight=1)

        def show_selected(event=None):
            sel=tree.selection()
            if not sel:
                return
            p=by_id.get(sel[0])
            detail.configure(state="normal")
            detail.delete("1.0","end")
            detail.insert(
                "1.0",
                (p["snapshot_text"] or "Немає тексту протоколу.")
                + "\n\nРезультат контрольний. Основний графік/табель не змінювався."
            )
            detail.configure(state="disabled")

        tree.bind("<<TreeviewSelect>>",show_selected)
        if protocols:
            tree.selection_set(str(protocols[0]["id"]))
            show_selected()

        ttk.Button(
            outer,text="Закрити",command=win.destroy
        ).grid(row=3,column=0,columnspan=2,sticky="e",pady=(8,0))


    def seed_examples(self, paths):
        """Додає лише наявні тестові скани, не дублюючи їх за ім'ям."""
        if not paths:return
        con=tdb(); existing={r[0] for r in con.execute("SELECT scan_name FROM discs").fetchall()}; con.close()
        for p in paths:
            p=Path(p)
            if p.exists() and p.name not in existing:self._import_one(p)
        self.load()
        # Тестові шайби одразу проходять первинне розпізнавання, щоб модуль не виглядав порожнім.
        self.recognize_unprocessed(silent=True)
