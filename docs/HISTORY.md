# Історія розвитку Taxo

Починаючи з Taxo 9.0, гілка `main` використовується як **експлуатаційна stable-гілка продукту**.

Історична розробка 8.x збережена в:
[`history/development-v8`](https://github.com/RomanZavadaM/Taxo/tree/history/development-v8)

## Stable 9.x

- **9.0** — базова експлуатаційна версія;
- **9.0.1** — hotfix версії в інтерфейсі та чистого START-пакета.

## Candidate line 9.1

Розвиток 9.1 проходив через PR #29 та immutable pre-releases:
`v9.1-r5` … `v9.1-r9.8`.

Ключові етапи:
- r7 — hardening планування;
- r8 — єдиний стан дня;
- r9 — канонічні exact intervals і union overlap;
- r9.3 — П-5, архів бланків, місячний контроль;
- r9.4 — «Аудит графіків…»;
- r9.5/r9.6 — START package і Windows CMD compatibility;
- r9.7 — «Відкрити деталізацію» у місячному графіку;
- r9.8 — один duty staff slot за role + date + shift.

r1–r4 лишилися проміжними Git-станами й навмисно не оформлювалися окремими GitHub Releases.

## Taxo 10.1

**21.09.2026** — лінію 10.1-r1…r5 завершено після multi-platform regression gate і ручної Windows-перевірки UI/navigation. Користувач підтвердив merge у main та stable release 10.1.

Ключові зміни: driver-role persistence fix, новий application shell, затверджений text-free логотип, KPI реєстру персоналу, звіти в головному workspace, single-instance детальний табель без рекурсивного дублювання повного вікна.

## Taxo 10.0

**19.09.2026** — candidate line 9.1 завершена після manual operational gate і промотована в **stable Taxo 10.0**. Release target: `91c0d6365a40eb09fe40f97a2965da40b314bc15`; Windows/macOS/START stable packages опубліковані.

10.0 включає:
- Personnel / regimes / P-5;
- canonical time intervals;
- technical schedule audit + separate №340 control;
- monthly schedule/detail workflows;
- waybill duty-staff consistency;
- Windows-safe START;
- full Windows/macOS stable packaging.

## Що використовувати зараз

У вересні 2026 року попередньою стабільною версією була 9.0.1.

## Taxo 10.29-r9 — 16.12.2026

[Стабільна версія 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9) містить зміни у звітах, перегляді наказів і захисті введених даних. Для повернення доступна 10.29-r8.

Повний індекс: [releases/RELEASE_INDEX.md](releases/RELEASE_INDEX.md).
