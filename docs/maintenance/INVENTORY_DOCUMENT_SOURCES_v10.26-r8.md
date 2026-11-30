# Inventory реальних document/file-bearing доменів перед 10.26-r8

База перевірки: public `main 884df5fab29c78d9b6edb5cdddc881000d9bd2a4`, private `profile/taxo 53c76192db52d2f1f9177f130ad57cf41af23cdf`.

Цей inventory застосовує рішення власника: generated/export files у `Output` не стають джерелом єдиного каталогу лише через факт існування файла. Кандидатом є лише source-owned документ із власними bytes, metadata і stable Taxo ID.

| Перевірений напрям | Де реально живуть bytes до r8 | Metadata / stable ID | Чи вже в каталозі | Exact source | Backup/restore | Висновок |
|---|---|---|---|---|---|---|
| СТОІР — факти ТО/ремонту | **Власних bytes немає.** У `vehicle_maintenance_events` є тільки текстове `document_ref` | `driver_worktime.sqlite3 / vehicle_maintenance_events.id` | Немає file-source, бо нема source bytes | штатний центр СТОІР | основна БД входить у backup | не створювати adapter над текстом або Output |
| СТОІР — заявки на ремонт / несправність | **Власних bytes немає**, полів файла/фото немає | `vehicle_repair_requests.id` | Ні | штатний центр СТОІР | основна БД | не змішувати з першим r8-slice |
| Протокол ОТК | `Data/VehicleDocuments` | `vehicle_documents.id` + `vehicle_id` | **Так: vehicle_document** | exact vehicle + document ID | штатний vehicle-document backup/restore | не дублювати в СТОІР |
| Тахографічні контрольні протоколи | окремого файла немає | `control_protocols.id`, зв'язок із `disc_id` | не file-bearing source | тахографічний запис | тахографічна БД | не додавати файловий source |
| Акти / рахунки / ремонтні документи / фото ремонту | окремого загального managed storage до r8 не знайдено | stable file ID відсутній | Ні | немає exact source file record | немає окремого file-domain | не вгадувати за filename/date |
| Повернуті / підписані скани готових документів | `Data/DocumentVault/attachments/objects/...` | stable `attachment_id` + `vault_id`, history ID | **Так через vault-backed row і scan state** | exact DocumentVault record | звичайний workspace backup | не створювати другий source |
| Кореспонденція та вкладення | `Data/CorrespondenceAttachments` або stable document ref | correspondence/attachment stable IDs | **Так: correspondence** | exact correspondence ID | workspace backup | не дублювати attachment-family |
| Документи працівників | `Data/EmployeeDocuments` | `employee_documents.id` | **Так** | exact document ID | завжди у full backup | без змін |
| Документи ТЗ | `Data/VehicleDocuments` | `vehicle_documents.id` | **Так** | vehicle ID + document ID | опція vehicle documents | без змін |
| Тахографічні скани | `Data/TachographScans` | `discs.id` | **Так з r7** | exact disc ID | tacho DB + scan option | без змін |
| Інструктажі / стажування / prepared output | `Data/PaperDocuments`; vault за чинним flow | Paper/Vault IDs + planning links | **Так: paper/vault** | чинний Paper/Vault flow | workspace backup | не дублювати |
| Шляхові листи, бланки підтвердження діяльності, звіти, графіки та інші generated форми | `Output/...` | domain record може існувати, але exact persisted file ownership не є підставою автоматично | **Не додавати як file-source** | штатна бізнес-функція | Output може входити у вибрані backup/clone сценарії | це результат формування/друку, не новий catalog source |

## Результат inventory

На current main після r7 **немає ще одного вже існуючого, але не представленого в каталозі, source-owned file-bearing домену**, який можна безпечно додати простим read-only adapter.

Тому `10.26-r8` не індексує `Output` і не трактує `document_ref` як файл.

## Обраний один r8-slice

**СТОІР: реальні документи записаного факту ТО/ремонту.**

Спочатку створюється source-owned механізм для файла, який користувач реально додає до вже існуючого `vehicle_maintenance_events.id`:

- акт ТО/ремонту;
- протокол / висновок;
- рахунок / накладна;
- фото робіт / стану;
- інший документ СТОІР.

Metadata лишається у **наявній основній БД**, bytes — у workspace-owned `Data/STOIRDocuments`; другий SQLite/центральний архів не створюється. Після цього каталог отримує **один** read-only source `stoir_document` зі stable document ID, integrity size/SHA256, vehicle link і exact navigation до відповідного факту ТО/ремонту.

Заявки на несправність та їхні майбутні фото/вкладення не включаються в r8, щоб не змішувати два workflows.

OCR/AI межа не змінюється: `ANALYZE → PROPOSE → REVIEW → explicit APPLY`.
