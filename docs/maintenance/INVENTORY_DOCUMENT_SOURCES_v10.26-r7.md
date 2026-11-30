# Taxo 10.26-r7 — inventory файлових/документних доменів

**Дата:** 30.11.2026  
**Issue:** #289  
**Stable/Latest:** 10.26-r4 — без змін  
**Base:** main `554c79252c81c0ad9e99343a87e198ada6844b33`

## Правило

Єдиний каталог є індексом над чинними доменами. Він не створює другу фізичну базу документів, не переносить, не перейменовує, не видаляє і не дублює source-файли. Нове джерело допускається тільки після перевірки фізичного файла, власника metadata, stable ID, відсутності дублювання через PaperDocuments/DocumentVault, точного переходу до source-запису та штатного backup/restore.

## Inventory

| Кандидат | Де живуть bytes | Власник metadata / stable ID | Уже в каталозі? | Точний source | Backup/restore | Рішення r7 |
|---|---|---|---|---|---|---|
| Тахографічні скани | `Data/TachographScans` | `Data/tachograph_test.sqlite3`, `discs.id` | Ні | вкладка «Тахограф» → exact `discs.id` | тахо-БД завжди через SQLite backup; bytes — штатна опція `include_tacho_scans` повної копії | **Додати read-only adapter + exact navigation** |
| Тахографічні контрольні протоколи | окремих файлів немає | `control_protocols.id`, зв'язок `disc_id` | Ні, але це DB-історія, не file-bearing source | через відповідну тахокарту | тахо-БД входить у backup | окремим файловим source не додавати |
| Інструктажі / інструкції / стажування | готові DOCX у `Data/PaperDocuments` | PaperDocuments document ID + planning/session registries | **Так, через paper**, за потреби також vault | чинний PaperDocuments/планувальний зв'язок | PaperDocuments і planning data входять у workspace backup | не дублювати |
| Підготовлені результати бібліотеки шаблонів | контрольований DOCX реєструється у `PaperDocuments`; immutable snapshot metadata — `Data/PreparedDocuments` | prepared snapshot ID / PaperDocuments document ID | **Так, через paper/vault** | чинний prepared/PaperDocuments flow | штатний workspace backup | не дублювати snapshot як другий документ |
| СТОІР | окремого керованого file tree у STOIR немає; event має лише `document_ref` | `vehicle_maintenance_events.id`, `vehicle_repair_requests.id` | власних bytes немає | штатний STOIR UI | основна БД входить у backup | не вигадувати окреме файлове джерело |
| Шляхові листи | друковані/export bytes лежать у `Output/Waybills` | домен має stable DB IDs, але exact persistent file↔row ownership для каталогу потребує окремого доказу | Ні як окремий source | штатне вікно шляхівок | `Output` — штатна опція backup | **відкласти**, не індексувати лише за filename/date |
| Накази | printable outputs можуть бути в Output, але сам домен наказу вже має source row | **Так, order** | Так | exact order callback | DB/Output за чинними правилами | не дублювати |
| Кореспонденція | `Data/Correspondence` | correspondence/attachment stable IDs | **Так, correspondence** | exact correspondence_id | входить у Data backup | без змін |
| Документи працівників | `Data/EmployeeDocuments` | `employee_documents.id` | **Так** | exact document ID, включно з архівом | входить у backup | без змін |
| Документи ТЗ | `Data/VehicleDocuments` | `vehicle_documents.id` + vehicle_id, size/SHA256 | **Так** | exact vehicle + document ID | штатна опція повної копії + materialization/validation | без змін |

## Межа r7

r7 додає **тільки тахографічні скани**. Adapter читає існуючу тахографічну БД у SQLite read-only mode, перевіряє, що `source_path` лишається всередині `Data/TachographScans`, обчислює поточний size/SHA256 для відображення, але не записує їх назад і не копіює bytes. Каталожний ключ — `tachograph_scan:<discs.id>`.

«Відкрити вибране» відкриває той самий Taxo-owned scan. «Перейти до джерела» відкриває вкладку «Тахограф» і фокусує exact `discs.id`. Перехід з каталогу навмисно не запускає legacy auto-recognition, тому сама навігація не змінює intervals/status.

Штатна семантика backup не змінюється: тахографічна SQLite БД резервується як раніше; bytes `Data/TachographScans` входять до повної копії, коли вибрана штатна опція тахографічних сканів. Restore відновлює workspace-relative `source_path` без пересортування файлів.
