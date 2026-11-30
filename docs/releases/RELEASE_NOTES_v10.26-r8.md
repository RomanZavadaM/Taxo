# Taxo v10.26-r8 — Test

> Candidate product slice for Issue #289. Stable/Latest remains **v10.26-r4**.

## СТОІР: реальні документи факту ТО/ремонту

Перед кодом виконано fresh inventory file-bearing доменів. Generated/export files з `Output` не індексуються як окремі документи лише через факт існування файла.

r8 додає один source-owned домен для **файлів, які користувач реально прикріплює до вже записаного факту ТО/ремонту**:

- акт ТО/ремонту;
- протокол / висновок;
- рахунок / накладна;
- фото робіт / стану;
- інший документ СТОІР.

Metadata зберігається в існуючій основній SQLite-базі; окрема база документів не створюється. Bytes зберігаються в `Data/STOIRDocuments` усередині workspace. Початковий файл користувача не переноситься й не видаляється.

Кожен документ має stable Taxo ID, зв'язок із `vehicle_maintenance_events.id`, vehicle ID, size та SHA-256. Відкриття перевіряє, що файл лишається в керованому дереві та не був підмінений.

## Єдиний каталог

До каталогу додається **одне** read-only джерело `stoir_document`:

- каталог не копіює, не переносить, не перейменовує і не видаляє STOIR bytes;
- «Відкрити вибране» відкриває існуючий перевірений файл;
- «Перейти до джерела» відкриває СТОІР, вибирає потрібне ТЗ і exact факт ТО/ремонту;
- «Мої папки» зберігають тільки логічний ключ `stoir_document:<id>`;
- generated waybill/attestation/report/schedule files з `Output` не стають source family.

## Backup / restore

`Data/STOIRDocuments` входить у штатну робочу копію разом з основною БД. Перед створенням backup і після restore перевіряються всі зареєстровані STOIR files за stable metadata, size та SHA-256. Пошкоджена або відсутня копія не маскується.

## Межі r8

- заявки на несправність та їхні майбутні вкладення/фото в цей slice не входять;
- протокол ОТК лишається документом ТЗ і не дублюється;
- тахографічні control protocols лишаються DB-history, не file source;
- шляхові листи, бланки підтвердження діяльності та інші generated forms не перетворюються на catalog source;
- OCR/AI APPLY, automatic duplicate merge і physical resort не ввімкнені.

OCR/AI boundary лишається: **ANALYZE → PROPOSE → REVIEW → explicit APPLY**.

## Stable

Stable/Latest **v10.26-r4 не змінюється**.
