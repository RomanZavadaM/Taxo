# PROJECT_STATE — Taxo

**Підтверджено GitHub 29.11.2026 після публікації v10.26-r1 Test.**

## Поточні випуски
- **Stable/Latest:** v10.25-r10 — exact source `020d507ba40f565eb2e225d8dcb538188a3909a0`, 8 assets, prerelease=false, GitHub Latest.
- **Current Test:** v10.26-r1 — exact source `38bee1cfe3ff18172a634bb972384cc89cc1c24e`, 8 assets, prerelease=true.
- **Previous Stable / rollback:** v10.24-r9 — exact source `e3770aa72b0744eee192979a2e569651bac4f257`.

## 10.26-r1
- Пряма дія «Працівники для ТЦК…» у контексті вибраного транспортного засобу.
- Використовується те саме explicit TCC employee↔vehicle storage/dialog, що у відомості ТЦК.
- Operational driver не підставляється автоматично.
- «Взяти робоче закріплення» — тільки явна дія користувача.
- PR #696 merged → exact product source `38bee1cfe3ff18172a634bb972384cc89cc1c24e`.
- START #46291940290 — 1776 PASS.
- Windows #46291940374, Win7 #46291940350, macOS #46291940315 — SUCCESS; Defender/integrity PASS.
- Release-trigger PR #697 merged `d6b3f579ec7684955043c632276e954d1059423d`; published release keeps target `38bee1cfe3ff18172a634bb972384cc89cc1c24e`.

## Next
Issue #237 remains OPEN until manual owner UI acceptance of 10.26-r1. Do not start a new product revision before that acceptance.

**Unified document storage remains NOT STARTED.**

Історична контрольна точка Taxo 10.3 / `v10.3`: `7d2044d2cad00acdd7d6fccdad2ffc037dc2bf60`.
