# Taxo v10.26-r9 — Test

> Candidate product slice for Issue #289. Stable/Latest remains **v10.26-r4**.

## СТОІР: фото та документи exact заявки на несправність / ремонт

Fresh inventory перед кодом підтвердив: після r8 реальний залишковий gap — заявки `vehicle_repair_requests`, які мають stable ID, але не мали власних file attachments.

r9 додає source-owned документи до конкретної заявки:

- фото несправності / пошкодження;
- акт / дефектна відомість;
- діагностика / висновок;
- кошторис / рахунок;
- інший документ заявки.

Metadata зберігається у **наявній основній SQLite-БД** в таблиці `vehicle_repair_request_documents`. Bytes зберігаються у `Data/STOIRDocuments/request_<request_id>/...`. Друга база документів не створюється.

Початковий файл користувача копіюється у Taxo workspace, але не переноситься і не видаляється. Для копії зберігаються stable document ID, exact `request_id + vehicle_id`, size та SHA-256; перед відкриттям перевіряються type/content, managed-path boundary та integrity.

## Єдиний каталог

Додається одне нове read-only джерело `stoir_request_document`:

- «Відкрити вибране» відкриває перевірений existing file;
- «Перейти до джерела» відкриває СТОІР → exact ТЗ → exact заявку;
- «Мої папки» використовують stable logical key `stoir_request_document:<id>`;
- каталог не копіює, не переносить, не перейменовує і не видаляє source bytes.

## Backup / restore

Штатний workspace backup/restore включає request documents разом з metadata і перевіряє їхню кількість та integrity. Пошкоджена або відсутня копія не маскується.

## Модульність

r9 не додає бізнес-логіку в монолітний `main.py` — там змінюється лише номер версії.

- file/storage domain: `stoir_request_documents.py`;
- document dialogs: `stoir_documents_ui.py`;
- великий `vehicle_maintenance_ui.py` скорочено: existing r8 event-file dialog також винесено у цей UI-модуль;
- feature connection: окремий `v1026_r9_stoir_request_documents.py`.

## Межі

- документи виконаного ТО/ремонту лишаються r8 source `stoir_document`;
- ОТК лишається `vehicle_document`;
- returned/signed paper scans лишаються DocumentVault;
- tachograph scans лишаються `tachograph_scan`;
- generated waybills, activity-attestation forms, reports, schedules та інші `Output` files **не стають source family**;
- OCR/AI boundary: **ANALYZE → PROPOSE → REVIEW → explicit APPLY**;
- automatic APPLY, duplicate merge і physical file resort не ввімкнені.

## Stable

Stable/Latest **v10.26-r4 не змінюється**.
