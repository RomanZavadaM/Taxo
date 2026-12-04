# Taxo v10.27-r10 — людська назва копії DOCX для редагування

> Candidate / Current Test line. Stable/Latest залишається **v10.27-r4** до окремого прямого рішення власника.

## Що змінено

У **Документи** для підготовленого DOCX команда створення окремої копії для редагування більше не пропонує технічне англомовне `_edit` або fallback `Taxo_document_edit.docx`.

Новий suggested filename:
- якщо відомий файл-джерело: `<назва-оригіналу>_копія-для-редагування.docx`;
- якщо шлях джерела недоступний: `Підготовлений_документ_копія-для-редагування.docx`.

## Межі зміни

- Це filename-only UX slice Issue #164.
- Не змінюються сам DOCX, snapshot, каталог документів, реєстрація документа, workspace/storage або backup/restore.
- Не змінюються DB/schema, plan/fact або офіційні українські вихідні форми.
- Логіка імені винесена в малий `src/taxo/document_copy_filename.py`; нової функціональної логіки в `main.py` немає.
- Stable/Latest лишається `v10.27-r4`.

## Regression

- відомий `Наказ №30.docx` → `Наказ №30_копія-для-редагування.docx`;
- fallback не містить `_edit` або `Taxo_document`;
- catalog UI використовує спільний helper;
- START package guard вимагає новий helper;
- candidate identity = `10.27-r10`, stable marker = `10.27-r4`.
