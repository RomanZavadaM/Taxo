# HANDOFF_CURRENT — Taxo

**01.12.2026 — Stable/Latest = 10.26-r4; Current Test = v10.26-r10 (prerelease=true, 8 canonical assets, exact target `8fd14f9a1fea053176e7d71422e79eb95cea7b90`).**

## Підтверджена база

- **Stable/Latest:** [v10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), exact immutable product source `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [v10.26-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r10), exact immutable product/tag target `8fd14f9a1fea053176e7d71422e79eb95cea7b90`, prerelease=true, 8 canonical assets.
- Product PR #756 merged as exact product source `8fd14f9a1fea053176e7d71422e79eb95cea7b90`.
- Guarded publisher PR #757 merged as `9e1180218a9f28bbacf4fdff0fdfa82fa5a10e5a`; publisher #46639423269 — SUCCESS.
- Exact-source r10 checks: START #46638430057 — **1835/1835 PASS**; Windows #46638429997 — SUCCESS; Win7 #46638429939 — SUCCESS; macOS Intel/ARM #46638429926 — SUCCESS; Defender/integrity PASS.
- Release markers: `.release/stable-current = 10.26-r4`; `.release/full-current = 10.26-r10`.
- Issue #289 — **CLOSED / completed** after fresh post-r9 inventory found no additional honest file-bearing catalog domain.
- Issue #290 remains OPEN for incremental architecture work.

## Що завершено у 10.26-r10

r10 — перший окремий architecture-only slice #290. Нової бізнес-функції немає.

- блок одометра / пробігу шляхівки винесено з `main.py` у `src/taxo/waybill_odometer.py`;
- `main.py` зменшився з 15 738 до 15 617 рядків;
- parsing, plan/forecast/display, consistency warnings та save/read показників тепер мають окремого owner;
- старі `main.<function>` залишені через import/re-export, тому зовнішня поведінка та історичний API не змінені;
- новий модуль не імпортує Tk і не залежить від `main`;
- regression фіксує ownership і post-extraction no-growth budget для `main.py`.

## Незмінні межі

- schema БД, plan/fact, user data та document storage не змінені;
- unified document catalog лишається з джерелами r5–r9 без нового synthetic source;
- generated `Output` (шляхівки, бланки підтвердження діяльності, звіти, графіки, експорти) не стає source family лише через існування файла;
- TCC flexible many-to-many Stable r4 acceptance не змінена;
- OCR/AI: **ANALYZE → PROPOSE → REVIEW → explicit APPLY**;
- Stable/Latest не змінюється без прямої команди власника.

## Recovery r10 — OPEN

- Product/release checkpoint уже завершений і перевірений.
- Public docs/recovery sync виконується зараз.
- Private `profile/taxo` ще треба синхронізувати.
- Новий Drive checkpoint із рівно 10 standard recovery documents ще треба створити й повністю прочитати назад.
- GitHub лишається canonical; Drive — лише docs/recovery mirror.
- **Не починати 10.27-r1 до Recovery r10 CLOSED / COMPLETE.**

## Одна наступна дія

Завершити public docs → private profile → новий Drive checkpoint 10/10 → full read-back → фінальний public/private recovery closeout.
