# Taxo v10.27-r6 — narrow-window order participant UI

> Candidate / Current Test line. Stable/Latest remains **v10.27-r4** until a separate owner decision.

## Що виправлено

У **Експлуатація → Накази → Учасники / ТЗ** довгі підказки більше не тримають фіксовану ширину, яка могла тиснути на компонування у вузьких вікнах.

- підказка picker динамічно підлаштовує перенесення тексту під фактичну ширину;
- identity у «Змінити роль / примітку» робить те саме;
- основні кнопки picker/edit-dialog лишаються видимими у перевірених вузьких розмірах.

## Regression

Live Tk regression перевіряє:
- picker при 760×520;
- edit-dialog при 520×240;
- динамічний wraplength;
- «Додати вибрані» та «Зберегти зміни» mapped і не виходять за межі діалогу.

Pre-version head `a46a4e361132ddf6844e85d4120450cd746822ce` пройшов START/Windows/Win7/macOS SUCCESS.

## Межа зміни

- DB/schema/business logic не змінюються;
- add/search/edit/remove/reopen/preview/DOCX/PDF/JPG/backup→restore не переписуються;
- localization boundary не змінюється;
- офіційні українські вихідні форми не змінюються;
- нової логіки в `main.py` немає.

Stable/Latest: **v10.27-r4**.
