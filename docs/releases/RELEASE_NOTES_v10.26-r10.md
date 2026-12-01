# Taxo v10.26-r10 — candidate / Test

> Architecture-only slice for Issue #290. Stable/Latest remains **v10.26-r4**.

## Що змінюється

Перший post-r9 крок #290 не додає нової бізнес-функції. Він зменшує центральний `main.py` без зміни зовнішньої поведінки.

Окремий модуль `src/taxo/waybill_odometer.py` тепер володіє:
- перевіркою показників одометра;
- плановим пробігом і прогнозом;
- текстовим відображенням пробігу;
- неблокувальними consistency warnings;
- записом/читанням показників шляхівки.

Старі імена функцій залишаються доступними через `main`.

## Архітектурний захист

Новий regression доводить ownership нового модуля, відсутність Tk/`main`
dependency та фіксує post-extraction no-growth budget для `main.py`.

## Межі

- без зміни схеми БД, plan/fact і файлів користувача;
- без зміни Stable/Latest;
- без змішування з відкритими UX/business issues #553/#556/#562.

Публікація Test можлива лише після повного exact-source regression,
Windows/Win7/macOS та security/integrity gates.
