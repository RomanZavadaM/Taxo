# HANDOFF_CURRENT — Taxo

**01.12.2026 — Stable/Latest = 10.26-r4; Current Test = v10.26-r10 (prerelease=true, 8 canonical assets, exact target `8fd14f9a1fea053176e7d71422e79eb95cea7b90`).**

## Підтверджена база

- **Stable/Latest:** [v10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), exact immutable product source `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [v10.26-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r10), exact immutable product/tag target `8fd14f9a1fea053176e7d71422e79eb95cea7b90`, prerelease=true, 8 canonical assets.
- Product PR #756 merged as exact product source `8fd14f9a1fea053176e7d71422e79eb95cea7b90`.
- Guarded publisher PR #757 merged as `9e1180218a9f28bbacf4fdff0fdfa82fa5a10e5a`; publisher #46639423269 — SUCCESS.
- Exact-source r10 checks: START #46637419029 — **1835/1835 PASS**; Windows #46637419044 — SUCCESS; Win7 #46637418941 — SUCCESS; macOS Intel/ARM #46637418969 — SUCCESS; Defender/integrity PASS.
- Release markers: `.release/stable-current = 10.26-r4`; `.release/full-current = 10.26-r10`.
- Issue #289 is **CLOSED / completed** after fresh post-r9 inventory.
- Issue #290 remains OPEN and owns the modularization line.

## Що завершено у 10.26-r10

r10 — перший behavior-preserving architecture slice після завершення Issue #289.

- `main.py` зменшено з **15 738** до **15 617** рядків.
- Окремий модуль `src/taxo/waybill_odometer.py` тепер володіє:
  - парсингом необов'язкових показників одометра;
  - плановим пробігом і прогнозом кінцевого показника;
  - відображенням фактичного/планового пробігу;
  - неблокувальними consistency warnings;
  - записом/читанням показників шляхівки.
- Старі `main.<function>` лишилися доступними через import/re-export для сумісності.
- Новий модуль не імпортує Tk і не залежить від `main`.
- Додано regression guard, який доводить ownership нового модуля та фіксує post-extraction no-growth budget для `main.py`.
- Бізнес-логіка, schema, plan/fact, user files та Stable не змінювались.

## Незмінні межі

- generated `Output` forms (waybills, activity attestations, reports, schedules, exports) не стають source families лише через існування файла;
- document catalog лишається read-only індексом над source-owned доменами;
- OCR/AI: **ANALYZE → PROPOSE → REVIEW → explicit APPLY**;
- Stable/Latest не рухається без прямої команди власника;
- великі рефакторинги одним PR заборонені; extraction робляться малими перевіреними slices.

## Recovery r10 — OPEN

- Product/release checkpoint уже завершений.
- Public multilingual documentation синхронізується окремо від immutable product source.
- Після public docs треба оновити private `profile/taxo`.
- Потім створити новий Google Drive recovery checkpoint з **рівно 10 стандартними документами**, виконати read-back і лише після цього позначити recovery CLOSED / COMPLETE.
- До повного closeout **не починати 10.27-r1**.

## Одна наступна дія

Завершити public docs → private profile → Drive 10-document checkpoint/read-back → final public/private recovery closeout. Після цього наступна вільна кодова ревізія — **10.27-r1**, продовження Issue #290 після fresh architecture inventory.
