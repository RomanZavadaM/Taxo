# Inventory реальних document/file-bearing доменів перед 10.26-r9

База перевірки: public `main 5891e73991c3679304d2492a7ee355f0e5a722f0`, Stable/Latest `v10.26-r4`, Current Test `v10.26-r8`.

Правило власника збережено: generated/export files у `Output` не стають джерелом єдиного каталогу лише через факт існування файла.

| Перевірений напрям | Поточний стан | Каталог | Висновок |
|---|---|---|---|
| Кореспонденція / вкладення | managed attachment domain з stable IDs | `correspondence` | вже покрито |
| Документи працівників | `Data/EmployeeDocuments`, stable document ID | `employee_document` | вже покрито |
| Документи ТЗ / ОТК | `Data/VehicleDocuments`, stable document ID | `vehicle_document` | вже покрито |
| Тахографічні скани | `Data/TachographScans`, owner `discs.id` | `tachograph_scan` | вже покрито |
| Повернуті/підписані паперові скани | DocumentVault attachments | vault-backed row | не дублювати |
| Відредаговані prepared DOCX | контрольована редакція / DocumentVault | vault-backed flow | не дублювати |
| СТОІР — виконаний факт ТО/ремонту | `Data/STOIRDocuments/event_<id>`, stable `vehicle_maintenance_documents.id` | `stoir_document` | вже покрито r8 |
| Державні XLSX/CSV імпорти | вхідні файли імпорту/знімки даних | не самостійний document domain | не додавати |
| Generated Output: шляхівки, бланки підтвердження діяльності, звіти, графіки, експорти | результат формування/друку | не source | не додавати |
| СТОІР — заявки на несправність / ремонт | stable `vehicle_repair_requests.id`, але **немає managed files / attachment IDs** | відсутній | реальний наступний gap |

## Обраний один r9-slice

**Реальні файли, прикріплені до exact заявки на несправність / ремонт.**

Власник бізнес-запису вже існує: `vehicle_repair_requests.id` + `vehicle_id`. r9 створює source-owned attachment domain для:

- фото несправності / пошкодження;
- акта / дефектної відомості;
- діагностики / висновку;
- кошторису / рахунку;
- іншого документа заявки.

До появи цього домену не можна чесно створити read-only adapter, бо pre-r9 немає bytes, stable attachment ID і file backup contract.

## Архітектурна межа r9

- новий файловий код не додається в монолітний `main.py`;
- metadata лишається в наявній основній SQLite-БД;
- bytes зберігаються в Taxo workspace;
- окремої бази документів не створюється;
- UI документів СТОІР виноситься з великого `vehicle_maintenance_ui.py` у тематичний модуль;
- каталог лише індексує source read-only;
- exact navigation повертає до конкретної заявки;
- backup/restore перевіряє integrity;
- generated `Output` не індексується;
- OCR/AI: `ANALYZE → PROPOSE → REVIEW → explicit APPLY`.
