# Taxo v10.27-r5 — responsive order participant dialogs

> Candidate / Current Test line. Stable/Latest remains **v10.27-r4** until explicit owner acceptance.

## Що виправлено

У **Експлуатація → Накази → Учасники / ТЗ** два дочірні вікна більше не покладаються на фіксовану ширину переносу тексту:

- «Додати працівників / ТЗ» адаптує пояснення до фактичної ширини вікна;
- «Змінити роль / примітку» адаптує рядок з вибраним працівником/ТЗ до фактичної ширини форми.

Це прибирає ризик горизонтального виходу тексту за межі малого або HiDPI-вікна і залишає основні дії в доступній області.

## Регресійний захист

Live Tk-тести відкривають:
- picker при **760×520**;
- edit dialog при **520×240**;

і перевіряють, що wraplength перебудовується за реальною шириною, а «Додати вибрані» / «Зберегти зміни» лишаються mapped усередині вікна.

## Не змінюється

- БД/schema;
- plan/fact;
- role/note persistence semantics;
- frozen participant identity;
- preview/DOCX/PDF/JPG;
- backup/restore;
- persisted canonical values та офіційні українські вихідні форми;
- Stable/Latest **v10.27-r4**.
