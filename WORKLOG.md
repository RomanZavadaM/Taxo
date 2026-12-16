## 30.11.2026 — 10.26-r6 recovery fully closed

- Final public recovery refresh PR #737 merged as `ad6fcb25a4d6114fd94f3d06c268835dadcbf2c2`; documentation-only validation #46447362458 SUCCESS, product build/security steps correctly skipped.
- The same Google Drive checkpoint `29_CURRENT_DOCS_2026-11-30_10.26-r6_TEST` (folder `1gJP3zYcQ_xsXZbqJu0pROn6T3GyV6Cml`) remains exactly 10 documents.
- After #737 merge, HANDOFF_CURRENT / PROJECT_STATE / CHECKPOINT_CURRENT / WORKLOG were refreshed from final public main and read back successfully.
- Private TAXO_PROFILE final closeout is synchronized; development log records the release, backup verification and final closeout.
- Obsolete parallel release-trigger PR #733 is closed without merge.
- Product/release state unchanged: Current Test v10.26-r6, exact target `f1ff1428b350f4b6d6879f94c94cfe1375531f63`, 8 assets, prerelease=true; Stable/Latest v10.26-r4.
- Stop-rule satisfied. Next product slice should start in a new chat after fresh live revision-number reconciliation and continue Issue #289.

## 30.11.2026 — 10.26-r6 documentation/recovery checkpoint verified

- Public multilingual docs/recovery PR #736 merged as `7adae5bf7ac96d70e807e4fa842bb1086a434aea`; final head `715a0c0a0a46baa4fd0fa69ad8fdcf97dc94b697`.
- #736 verification: START #46445044517 — 1808/1808 PASS; Windows #46445044493, Win7 #46445044247, macOS #46445044316 — SUCCESS; Defender/integrity PASS.
- Private profile/log synchronized for r6: profile `4f3d5f16f89940df73278432122e3a78fd93731c` then Drive verification `6371cbbcd5b529beb39ebfb428752fefd0613a1b`; development log `b1b1416e0e810615c13be9d82cc49fd8765c2fa7` then `e87b4b054f5e7a890be41d98ba0bdc85235ba243`.
- Google Drive checkpoint `29_CURRENT_DOCS_2026-11-30_10.26-r6_TEST`, folder `1gJP3zYcQ_xsXZbqJu0pROn6T3GyV6Cml`, contains exactly 10 recovery documents.
- First multi-document read-back attempt hit Google Docs quota 429 and was not counted as success. Subsequent read-back of README/HANDOFF/PROJECT_STATE/TAXO_PROFILE passed and confirmed r6, exact source `f1ff1428b350f4b6d6879f94c94cfe1375531f63`, publisher #46443441180 and Stable r4.
- Reconciliation found obsolete parallel release-trigger PR #733; it was closed without merge. Issued r6 release remains guarded PR #735 / publisher #46443441180.
- Stable/Latest remains v10.26-r4. No new product revision starts until this final recovery refresh is merged and mirrored back to the same Drive checkpoint.
- Next product action after final Drive refresh: continue Issue #289 from the next live free revision.

## 30.11.2026 — 10.26-r6 Current Test: точний перехід з єдиного каталогу до джерела

- Issue #289 продовжено другим логічним етапом: read-only каталог r5 збережено, додано окрему дію «Перейти до джерела».
- Переходи використовують stable Taxo ID: correspondence → exact letter; employee document → exact register row; vehicle document → exact vehicle + exact document row. Пошук за ПІБ/номером/датою не використовується.
- «Відкрити вибране» лишається дією для перевіреного файла; source navigation не копіює, не переносить, не перейменовує і не видаляє source bytes.
- Product candidate `b42c3049b354e82ed358c2de448e287e2c54ddd0`: START #46433311456 — 1808/1808 PASS; Windows #46433311809 SUCCESS; Win7 #46433311619 SUCCESS; macOS #46433311987 SUCCESS; Defender/integrity PASS.
- Product PR #730 merged as `52c132801b37e8fb2ea0b2545e1ce985f9eeb55f`.
- Release-notes checkpoint PR #732 merged as final immutable release source `f1ff1428b350f4b6d6879f94c94cfe1375531f63`.
- Final exact-source verification: START #46437287366, Windows #46437287484, Win7 #46437287340, macOS Intel/ARM #46437287470 — SUCCESS; Windows/Win7 Defender/integrity PASS.
- Guarded release-trigger PR #735 merged as `64ac63f56bf8e4986019d5265bf9600c6cc326cd`; publisher #46443441180 SUCCESS.
- Published Current Test `v10.26-r6`: prerelease=true, 8 canonical assets, exact target `f1ff1428b350f4b6d6879f94c94cfe1375531f63`. Stable/Latest remains `v10.26-r4`; `.release/stable-current=r4`, `.release/full-current=r6`.
- r6 does not change the accepted flexible TCC model, domain backup/restore, vehicle size/SHA256 checks or correspondence integrity. OCR/AI APPLY, automatic duplicate merge and physical file reorganization remain disabled.
- Living UA docs and README translations EN/DE/ES/FR/KO/JA are being synchronized in the r6 docs/recovery closeout; historical release notes/audits remain historical.
- Next: merge public docs/recovery closeout, synchronize private profile/log, create a new 10-document Drive checkpoint with read-back, then continue Issue #289 from the next free revision.

## 30.11.2026 — 10.26-r5 documentation/recovery fully closed

- Public multilingual docs/recovery PR #727 merged as `6ae582d6a2b6b07494d535048baa6b4a7deb2311`.
- Final #727 head `d1af48ac56ef28b67561cb493442848b3bc0cb1e`: START, Windows, Win7 and macOS Intel/ARM — SUCCESS; Defender/integrity PASS.
- Google Drive checkpoint `28_CURRENT_DOCS_2026-11-30_10.26-r5_TEST`, folder `1205QC3cszZEViV6D9oAatnaQmCOubVWQ`, exactly 10 recovery documents.
- Drive read-back of README/HANDOFF/PROJECT_STATE/TAXO_PROFILE confirmed r5, exact source `61cf2e6f7cbf28fe8673d02825f204b5d388586e`, publisher #46418443473 and no stale pending-status.
- Private profile/log synchronized; Stable/Latest remains v10.26-r4; Current Test remains v10.26-r5.
- Next product action: continue Issue #289 from the next live free revision.

## 30.11.2026 — 10.26-r5 integrated main + full documentation synchronization

- Issue #289 first slice integrated through PR #725; main merge `61cf2e6f7cbf28fe8673d02825f204b5d388586e`; runtime/version identity = 10.26-r5.
- Verified r5 product candidate `6b35349c4593e648d6ae089c8aacbb0468b701fb`: START #46413462984 — 1801/1801 PASS; Windows #46413462909 SUCCESS; Win7 #46413462953 SUCCESS; macOS Intel/ARM #46413463349 SUCCESS; Defender/integrity PASS.
- r5 adds read-only unified catalog sources for correspondence, employee documents and vehicle documents without moving/duplicating source files; stable Taxo IDs, vehicle size/SHA256 checks, correspondence integrity checks and logical «Мої папки» membership retained.
- Current Test `v10.26-r5` published: prerelease=true, 8 canonical assets, immutable target `61cf2e6f7cbf28fe8673d02825f204b5d388586e`; guarded trigger #726 merged as `f98808499e7ffd7ff00477f19044ad3cedaecb3b`; publisher #46418443473 SUCCESS. Stable/Latest remains v10.26-r4; `.release/stable-current=r4`, `.release/full-current=r5`.
- Living README/docs normalized to the actual split state: downloadable Stable r4 + integrated current main r5. UA/EN/DE/ES/FR/KO/JA public README translations now describe the same state and r5 scope.
- Quick Start corrected stale r2 Windows asset names to the actual r4 asset names.
- Historical release notes/audits remain immutable history; only current state/recovery/user documentation is updated.
- Next: complete docs/recovery PR checkpoint, synchronize private profile and Drive read-back for the already published r5 Test, then continue Issue #289 from the next free revision without changing Stable.

## 30.11.2026 — Stable 10.26-r4 final recovery checkpoint complete

- Public docs/recovery PR #723 merged as `df3a97b6b4ed5bc6ee36875d15b420bf2de5b467`; final head `47bad5ac4f65854ca9d22b91788bb16e10f7b84c`.
- #723 final matrix: START #46394821572 — 1795/1795 PASS; Windows #46394821378, Win7 #46394821508, macOS #46394821400 — SUCCESS; Defender/integrity PASS.
- Regression caught and restored the immutable Taxo 10.3 rollback anchor in PROJECT_STATE instead of weakening the historical guard.
- Issue #710 CLOSED / completed after owner acceptance.
- Private profile stable closeout commits: `f8ddf84b0dcb51d91d675cad11e16e45b0985dee`, Drive verification `56477d71a491b809fd32836d24722a596fb91505`.
- Private development log closeout: `2b9bd64780177e4904689476a1036fad08b1bc8c`, Drive verification `60569a575beeeef335806aeb7a86d6b3f2ef5b85`.
- Google Drive Stable checkpoint `27_STABLE_DOCS_2026-11-30_10.26-r4`, folder `1FH1Aq8PUVplrnHW6foTosRoIteS_43Bi`, exactly 10 recovery docs; read-back PASS.
- GitHub remains canonical; Drive mirrors docs/recovery only.
- Stable r4 line is fully closed. Next planned product line: Issue #289 unified document storage, after fresh recovery and revision-number check.

## 30.11.2026 — 10.26-r4 promoted to Stable/Latest + closeout audit

- Власник після ручної перевірки повідомив «вроді працює» і прямо наказав перевести r4 у Stable.
- Promotion PR #722 final head `9e0523fcaea85bbc2adf389f72f158db7d00c534`; START #46391783235 — 1795/1795 PASS; Windows #46391783290 SUCCESS; macOS #46391783287 SUCCESS.
- Win7 #46391783220 attempt 1: product regression/build/installer PASS, Defender signature update failed only with external timeout `0x80072ee2`; attempt 2 on the same exact head SUCCESS, Defender/integrity PASS.
- PR #722 merged as `0ac91fac569faafa41528295ac37495d5074ce8c`.
- Publisher #46393378846 SUCCESS in stable mode: existing v10.26-r4 reused; no rebuild; tag/source/assets unchanged.
- v10.26-r4 now prerelease=false / GitHub Latest; exact target `956f7804a34218f7264561a3c1e07a7965965cf0`; 8 canonical assets.
- Integrity audit r2→r4: no removed product module in src/taxo; feature-layer registry retains all previous layers and adds only the TCC layer; full regression = 1795 tests.
- Localization audit: application UI is Ukrainian only (no runtime language-switch/i18n mechanism); Windows installer has Ukrainian + English; public README/documentation summary has UA/EN/DE/ES/FR/KO/JA.
- Current guides/README are being normalized to Stable r4; historical release notes/WORKLOG entries remain historical.
- Next product line after complete docs/private/Drive closeout: unified document storage, Issue #289.

## 30.11.2026 — 10.26-r4 Current Test: гнучке ТЦК-закріплення

- Власник уточнив правильну модель: водіїв може бути менше, ніж ТЗ; один водій може бути закріплений за кількома автобусами; ТЗ може лишатися без водія, наприклад якщо несправне.
- Issue #710 оновлено: TCC relation many-to-many; 0/1/many workers per vehicle; zero workers is valid and does not exclude vehicle from statement/export.
- Виявлено, що DB-рівень уже дозволяв employee на різних vehicle; дефект був у r3 hard blocker та validation semantics.
- PR #719 прибрав hard blocker, прибрав missing-worker validation issue, додав «Без закріплення» в UI, зберіг explicit persisted worker source і operational separation.
- Додано regression: same employee → two vehicles same period; own vehicle with zero worker remains in statement; XLSX/PDF export with blank worker; no silent operational substitution.
- Candidate final head `d8c037af27ff3c70a17188b2296ab24f6cf993ca`: START 1795/1795 PASS; Windows/Win7/macOS SUCCESS; Defender/integrity PASS.
- PR #719 merged; final exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`.
- Exact-source main: START #46379830771 — 1795/1795 PASS; Windows #46379830692, Win7 #46379830588, macOS #46379830600 — SUCCESS; Defender/integrity PASS.
- Release-trigger PR #720 merged as `c6d918ca848913f8a7723f7421f44b01ac2375e6`; trigger checks all green.
- Publisher #46381757326 — SUCCESS.
- Published Test `v10.26-r4`: 8 canonical assets, prerelease=true, exact target `956f7804a34218f7264561a3c1e07a7965965cf0`.
- Stable/Latest лишається v10.26-r2.
- Issue #710 лишається OPEN до ручного owner acceptance. Unified document storage не стартує до recovery/acceptance checkpoint.

## 30.11.2026 — 10.26-r4 Current Test: гнучке ТЦК-закріплення

- Власник уточнив правильну модель: водіїв може бути менше ніж ТЗ; один водій може бути закріплений за кількома автобусами; власний/балансовий автобус може лишатися без водія, зокрема несправний.
- r3 hard blocker «немає водія → не формувати відомість» визнано неправильним і прибрано в r4.
- ТЗ без працівника лишається у відомості; поле працівника в PDF/XLSX може бути порожнім; це не validation issue.
- Overlap guard лишився тільки для дубля тієї самої пари employee + vehicle.
- PR #719 merged; exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`.
- Exact-source START #46379830771 — 1795/1795 PASS; Windows #46379830692, Win7 #46379830588, macOS #46379830600 — SUCCESS; Defender/integrity PASS.
- Release-trigger #720 merged as `c6d918ca848913f8a7723f7421f44b01ac2375e6`; publisher #46381757326 SUCCESS.
- Published Test `v10.26-r4`: 8 canonical assets, prerelease=true, exact target `956f7804a34218f7264561a3c1e07a7965965cf0`.
- Stable/Latest лишається v10.26-r2.
- Issue #710 лишається OPEN до ручного owner acceptance.

## 29.11.2026 — 10.26-r3 Current Test: завершено persisted водія ТЦК

- Власник уточнив ручний дефект: «вибраний» водій міг не бути фактично активним ТЦК-закріпленням на дату відомості, а PDF/XLSX дозволяли порожню графу.
- Issue #710 уточнено наскрізними критеріями; operational driver↔vehicle не підміняє TCC relation автоматично.
- PR #713 перевірив fix на candidate: exact `6b15abf1fbec60d916c51524aa75c2495a39fb01`; START 1790/1790, Windows/Win7/macOS SUCCESS, Defender/integrity PASS.
- Паралельний PR #711 встиг злити початковий r3 у main до #713; оскільки tag/release ще не існували, виправлення інтегровано в ту саму невидану r3 через PR #714.
- PR #714 merged; final exact product source `9bc49065483b26a58064ce6f632bc82751018504`.
- Exact-source main: START #46313632300 — 1790/1790 PASS; Windows #46313632171, Win7 #46313632186, macOS #46313632195 — SUCCESS; Defender/integrity PASS.
- Старий trigger #715 для неповного source `1590082...` закрито як superseded.
- Final trigger #716 merged as `507dafe6749f3667dbcc008ee32449c17c024f66`; publisher #46314751795 SUCCESS.
- Published Test `v10.26-r3`: 8 canonical assets, prerelease=true, exact target `9bc49065483b26a58064ce6f632bc82751018504`.
- Stable/Latest лишається v10.26-r2.
- Issue #710 лишається OPEN до ручного owner acceptance. Unified document storage не стартує до recovery/acceptance checkpoint.

## 29.11.2026 — Stable 10.26-r2 documentation closure

- Docs PR #707 merged as `b5b4fc368248d22512aef3497e23b2943891db46`.
- Final docs-head `4b271c59c691a57517da6e17390027e1d8b7d8a2`: START 1780/1780 PASS; Windows/Win7/macOS SUCCESS; Defender/integrity PASS.
- Public README now shows Stable/Latest 10.26-r2 first, direct stable download links and no newer Test; EN/DE/ES/FR/KO/JA match.
- Historical 10.3 rollback and proprietary-license anchors were intentionally retained because regression protects them.
- Next product work must start from updated START_HERE/HANDOFF; unified document storage remains separate.

## 29.11.2026 — 10.26-r2 → Stable/Latest + README normalization

- За прямим рішенням власника поточний перевірений `v10.26-r2` переведено з Test у **Stable/Latest**.
- Promotion PR #706: stable-current → 10.26-r2; regression guards синхронізовано; release notes оновлено. PR-head START — 1780/1780 PASS; Windows/Win7/macOS — SUCCESS; Defender/integrity PASS.
- PR #706 merged as `ae680a61eb5ecaffad2ca999dc60abe8422eb434`.
- Publisher #46307587812 — SUCCESS; існуючий release `v10.26-r2` став prerelease=false / GitHub Latest без перебудови 8 assets і без пересування тега.
- Exact product source лишився immutable `5bf46477780f86de5e5ad42276a29bfdee70ed10`.
- Issue #237 закрито як completed.
- README очищено від застарілого release-changelog як головного опису: нагорі тепер фактичний Stable 10.26-r2, короткий опис функцій і прямі stable-download links. Українська + EN/DE/ES/FR/KO/JA приведені до одного стану.
- docs/releases, PROJECT_STATE і HANDOFF_CURRENT синхронізовано: новішого Current Test після Stable 10.26-r2 немає.
- Єдине сховище документів цим кроком не починалося.

## 29.11.2026 — 10.26-r2 TCC assignment edit / Current Test

- Виправлено відомий UX-дефект 10.26-r1: чинне TCC employee↔vehicle закріплення тепер має явне «Редагувати…» та редагування подвійним кліком.
- Без remove + re-add змінюються строки чинності й примітка; примітка видима в таблиці; overlap guard збережений; робоча пара водій↔ТЗ не змінюється.
- Перший candidate START на `f7797dc...` запустив 1780 тестів і впав лише на 6 version-guard очікуваннях, де механічно було помилково змінено `stable-current` на r2. Product logic не була причиною; guards повернено на Stable r1.
- Product PR #703 final head `7abbf832d00facc130577db0667c8cfede7c2120`: START #46303054122 — 1780/1780 PASS; Windows #46303054094, Win7 #46303054071, macOS #46303054103 — SUCCESS; Defender/integrity PASS.
- PR #703 merged; exact product source `5bf46477780f86de5e5ad42276a29bfdee70ed10`.
- Exact-source main: START #46303617483 — 1780/1780 PASS; Windows #46303617279, Win7 #46303617281, macOS #46303617233 — SUCCESS; Defender/integrity PASS.
- Release-trigger PR #704 змінював лише одноразовий comment у publisher workflow; його повна матриця також SUCCESS. Merged as `f76b422d09e6a8ec76b557dea138c4a23dd96789`.
- Publisher #46304908466 SUCCESS → [v10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2), 8 canonical assets, prerelease=true, exact target `5bf46477780f86de5e5ad42276a29bfdee70ed10`.
- Stable/Latest лишається [v10.26-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r1).
- Issue #237 лишається OPEN до ручного owner acceptance r2. Unified document storage не починається.

## 27.11.2026 — 10.25-r5 full Instructions acceptance / Current Test

- Фінальний stage 10.25 не додає нових бізнес-правил; одним synthetic workspace зв'язує r1–r4.
- Prep #673: START #46063110841 = 1734/1734 PASS; Windows #46063110844, Win7 #46063110813, macOS #46063111267 SUCCESS; Defender/integrity PASS.
- Candidate #674 після двох службових identity fixes: START #46064508828 = 1735/1735 PASS; Windows #46064508796, Win7 #46064508832, macOS #46064508804 SUCCESS; Defender/integrity PASS.
- Exact issued source `70bc3c6bf88f6edfd9f1ae1865c1efb3249ec2f3`.
- Exact-source CI: START #46065219246, Windows #46065219433, Win7 #46065219339, macOS #46065219355 — SUCCESS.
- Release trigger #675 merged `2627a57d8d63313f9eaf500ef17c123d4b700f35`.
- Publisher #46065911225 SUCCESS → [v10.25-r5](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r5), 8 canonical assets, prerelease=true, exact target `70bc3c6bf88f6edfd9f1ae1865c1efb3249ec2f3`.
- Stable/Latest remains [v10.24-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r9).
- Full cycle confirms: immutable revisions; regular plan; exact DOCX/link/SHA-256; reopen; event; manual conducted evidence; regular overdue but not conducted; full backup/restore; state/file equality; post-restore idempotency; no automatic conducted from generated/paper_signed=false.
- Real owner workspace was not used.
- Issue #237 stays open until manual owner UI acceptance. Only then decide on unified document storage.

## 27.11.2026 — 10.25-r4 event briefing + explicit conducted fact / Current Test

- Додано «За подією…» з mandatory reason, exact program revision, frozen employees і cumulative shared-registry selection.
- Event session не закриває regular planned session.
- Optional prepared DOCX означає максимум `prepared`.
- «Зафіксувати проведення…» вимагає factual date + paper evidence note; факт не переписується мовчки.
- Read-only history/audit показує reason, program revision, people, timestamps, evidence і prepared DOCX/SHA-256.
- Full backup/restore зберігає event/evidence/output; реальна база власника не використовувалась.
- Prep START 1731/1731 PASS; candidate START #46060419818 — 1732/1732 PASS.
- Candidate PR #670: Windows #46060419824, Win7 #46060419944, macOS #46060419876 — SUCCESS; Defender/integrity PASS.
- Exact source `ed3b79a96659aa011f60fa7912092fbc15157cdb`.
- Exact-source CI: START #46061028041, Windows #46061028147, Win7 #46061028060, macOS #46061028199 — SUCCESS.
- Trigger PR #671 merged `f1f4724910ffc1935a7f08bc4e9e27fff3224ad6`; trigger Win7 #46061090608 attempt 1 failed only on Defender signature-update timeout `0x80072ee2`, rerun attempt 2 SUCCESS.
- Publisher #46062424737 SUCCESS → [v10.25-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r4), 8 canonical assets, prerelease=true.
- Stable/Latest remains v10.24-r9.
- Next: 10.25-r5 full synthetic Instructions end-to-end acceptance.

## 27.11.2026 — 10.25-r3 програми / працівники / prepared DOCX / Current Test

- Додано `briefing_planning_ui.py`: створення програми, нова immutable revision, read-only історія редакцій.
- Вибір працівників бере shared active registry; пошук зберігає накопичений multi-select.
- Planned session має frozen snapshots працівників і детермінований planning key за program/revision/date/employee set.
- Додано backward-compatible `Data/BriefingPreparedOutputs`: session → exact PaperDocuments document_id / filename / SHA-256.
- Повторна підготовка того самого плану не створює другий session/DOCX; missing/tampered DOCX fail-closed.
- Після успішної підготовки session стає тільки `prepared`; automatic `conducted` / signature немає.
- Full backup/restore зберігає planning + output links + PaperDocuments bytes.
- Strict live routes: planning window, new revision, prepare planned DOCX.
- Перший prep зловив UI-регрес: нова кнопка опустила legacy «Створити комплект DOCX для друку» на 4 px за межу 940×600; кнопку перенесено без послаблення тесту.
- Реальна база власника не використовувалась.
- Prep PR #665 final: START #46051503140 — 1727/1727 PASS; Windows #46051503134, Win7 #46051503176, macOS #46051503178 — SUCCESS; Defender/integrity PASS; PR закритий без merge як superseded.
- Candidate PR #666: START #46052184007 — 1728/1728 PASS; Windows #46052183718, Win7 #46052183685, macOS #46052183788 — SUCCESS; Defender/integrity PASS.
- Exact source `0c76b38b3aa3970245f430bee2bde7b5c062c5dd`.
- Exact-source START #46052986259, Windows #46052986192, macOS #46052986186 — SUCCESS.
- Exact Win7 #46052986213: attempt 1 failed only on Defender signature-update timeout `0x80072ee2`; rerun attempt 2 on same SHA SUCCESS, Defender/integrity PASS.
- Trigger PR #667 merged `8f8dc5ef52db6bdecba4adee7d9ab4f7d77dc4a6`.
- Publisher #46054871091 SUCCESS → [v10.25-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r3), 8 canonical assets, prerelease=true.
- Stable/Latest remains v10.24-r9.
- Next: 10.25-r4 «За подією» + explicit manual conducted fact, virtual-only + separate Test release.

## 27.11.2026 — 10.25-r2 «На цей квартал» / Current Test

- Додано `briefing_quarter_view.py` і живий екран «На цей квартал…».
- Quarter prev/next, БДР/ОП filter, дата/вид/режим/програма/кількість/стан, exact immutable program revision.
- Explicit plan helper ідемпотентний; conflict не переписує existing session.
- Додано strict live route `operations.instructions_quarter`; small-window 780×540 PASS.
- Реальна база власника не використовувалась.
- Prep START: 1721/1721 PASS; candidate START #46035757012: 1722/1722 PASS.
- Candidate PR #662: Windows #46035757099, Win7 #46035757130, macOS #46035756981 — SUCCESS; Defender/integrity PASS.
- Exact source `f013e244ad42c9d5c101b5c5eacf4f55738fadbd`.
- Exact-source CI: START #46036612119, Windows #46036612155, Win7 #46036612125, macOS #46036612192 — SUCCESS.
- Release trigger PR #663 merged `460484945159ee3dc433c3f4f6b986a2c9872d73`.
- Publisher #46037622127 SUCCESS → [v10.25-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r2), 8 canonical assets, prerelease=true.
- Stable/Latest remains v10.24-r9.
- Next: 10.25-r3 programs + employees + bulk prepare-to-print, virtual-only + separate Test release.

## 27.11.2026 — 10.25-r1 Instructions planning core / Current Test

- Додано `src/taxo/briefing_planner.py` і `Data/BriefingPlanning`: immutable program revisions, planned/event sessions, frozen employee snapshots, unique planning_key, prepared != conducted, explicit conducted evidence, derived overdue, fail-closed JSON validation.
- Реальна база власника не використовувалась.
- Prep START #46025386374: 1717/1717 PASS, 3/3 r1 scenarios.
- Candidate START #46027162850: 1718/1718 PASS, 4/4 r1 scenarios.
- Candidate PR #658: Windows #46027162761, Win7 #46027162706, macOS #46027162770 — SUCCESS; Defender/integrity PASS.
- Exact source `2e0a0df392b5b79b6e2efbf1793df470bf6623f8`.
- Exact-source CI: START #46028063211, Windows #46028063203, Win7 #46028063190, macOS #46028062948 — SUCCESS.
- Release trigger PR #659 merged `44e20e7bac1803afb1b9853a821c60e6154780db`.
- Publisher #46032557836 SUCCESS → [v10.25-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r1), 8 canonical assets, prerelease=true.
- Stable/Latest remains v10.24-r9.
- Next: 10.25-r2 «На цей квартал», virtual-only + separate Test release.

## 27.11.2026 — 10.24-r10 Orders closeout / Current Test

- Власник затвердив процес: virtual/synthetic testing only; після кожного завершеного етапу — окремий GitHub Test release.
- Зафіксовано roadmap `docs/planning/ROADMAP_AFTER_10_24_R9_2026-11-27.md`.
- Новий synthetic end-to-end gate перевіряє ordinary order entities, assignment pairs, edit/delete/re-add, DB reopen, Draft→Active, DOCX/PDF/JPG, full backup with Output → restore → DB equality + SHA-256; реальна база не використовується.
- Prep START: 1713/1713 PASS. Final/exact-source START #46021196420: 1714/1714 PASS.
- Exact issued source `2e35cea72b46ac9c032966e9def195fc306834a5`; Windows #46021196370, Win7 #46021196472, macOS Intel/ARM #46021196428 — SUCCESS; Defender/integrity PASS.
- Candidate PR #654 merged. Release trigger PR #655 merged as `71fe07ed0920cfe94e27d41de53f07e92cccc795`.
- Publisher #46023586194 SUCCESS → [v10.24-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r10), 8 canonical assets, prerelease=true, exact target `2e35cea72b46ac9c032966e9def195fc306834a5`.
- Stable/Latest remains [v10.24-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r9).
- Release-maintenance: hosted runners began resolving lxml 6.2.0 from source; main now pins `lxml==6.1.3` (the wheel used by verified r10 Windows) and START CI explicitly uses Python 3.13. These commits are after the immutable r10 source.
- #553 remains open for manual UI acceptance; next product stage: 10.25-r1 Instructions foundation (Issue #237).

## 27.11.2026 — 10.24-r9 vehicle document persistence / Current Test

## 27.11.2026 — 10.24-r9 promoted to Stable/Latest

- Власник після повторного ізольованого тесту наказав перевести r9 у Stable.
- Fresh virtual acceptance: 1712/1712 PASS; 6/6 vehicle-document persistence scenarios PASS; real workspace не відкривався.
- Promotion PR #651 checks: START #46013308335, Windows #46013308203, Win7 #46013308379, macOS #46013308340 — SUCCESS; Windows/Win7 Defender/integrity PASS.
- PR #651 merged `3dfefa67ad9385ac18c8ee182c0a99a5a5a0effa`.
- Publisher #46014386874 SUCCESS: `v10.24-r9` тепер prerelease=false, GitHub Latest, 8 canonical assets; exact tag source `e3770aa72b0744eee192979a2e569651bac4f257` не змінено.
- Issue #642 accepted by owner after isolated virtual round-trip verification.


- Власник повідомив про зниклі копії документів ТЗ, зокрема протоколи ОТК.
- Аудит підтвердив, що weakness існувала від 10.2-r1 (21.09.2026): БД зберігала workspace path, але не source path; UI трактував непорожній path як «Копія: Є» без перевірки файла; vehicle-document bytes у manual backup були optional.
- Issue #642; PR #643 merged. Додано Taxo-owned copy provenance (source path, size, SHA-256), factual file state, integrity check on open, selected backup/restore validation і recovery legacy external/source files у staging archive.
- Архівований документ зберігає bytes; regression покриває archived → backup → restore → open.
- Exact product main `e3770aa72b0744eee192979a2e569651bac4f257`; START/Windows/Win7/macOS Intel+ARM SUCCESS, Defender/integrity PASS.
- Release-trigger merged separately як `574f3acd2e078ffc1fd25a5690f5853cfe19c017`; duplicate PR #645 закрито без merge.
- Publisher #46004721962 SUCCESS → [v10.24-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r9), 8 canonical assets, exact target `e3770aa72b0744eee192979a2e569651bac4f257`, prerelease=true.
- Stable/Latest лишається [v10.24-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r3).

## 23.11.2026 — 10.24-r8 Current Test published і recovery

- r8 — вузька control-only ревізія поверх r7: fresh UI reopen повторно читає наказ із persisted SQLite та перевіряє збереження номера/дати/теми/стану, participant role/note, frozen snapshot і sequence.
- Prep PR #638 final head `f95aac5ef1344b5c851411dd2bc6d1ea1f9ddf50`: START #45231841871, Windows #45231841838, Win7 #45231842010, macOS Intel/ARM #45231841929 — SUCCESS; Defender/integrity PASS. Prep merged `06189dc472d6ca8c3063defb9c0b20c20626fda4`.
- Candidate PR #639 final head `f8ef99d7cfe07e2d8064878e41da5d09657930fe`: START #45234694758, Windows #45234694250, Win7 #45234694546, macOS Intel/ARM #45234694225 — SUCCESS; Defender/integrity PASS.
- Candidate merged: exact issued source `d24b1bc96115de52d6088813992aca3b410fe243`. Exact-source START #45235704945, Windows #45235704686, Win7 #45235704998, macOS Intel/ARM #45235705102 — SUCCESS; Defender/integrity PASS.
- Guarded release-trigger PR #640 final head `c3a205ec8ccdea3a17a8badb13d2644651e963ea`: START #45236768940, Windows #45236768934, Win7 #45236769035, macOS Intel/ARM #45236768791 — SUCCESS; Defender/integrity PASS. Merged `411c1e496ccddcd4ed0f9fd754743dfdf9ef8986`.
- Publisher #45237831016 — SUCCESS. [v10.24-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r8) — Current Test prerelease, 8 canonical assets, exact target `d24b1bc96115de52d6088813992aca3b410fe243`. Stable/Latest лишається [v10.24-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r3).
- Product business rules/schema/formats не змінені; 58 strict live routes і exact 17-route correspondence contract лишаються чинними.
- Після recovery: звірити ручне приймання #553/#556/#562; якщо нових дефектів немає — один bounded r9 control slice. Draft #543/#395 лишаються відкритими; automatic e-mail/mailbox sync, external integrations, OCR/AI APPLY і physical attachment purge не стартувати автоматично.

## 20.11.2026 — уточнення резервування

- Власник визначив Google Drive резервом документації, логів і порядку роботи, не копіями коду/збірок. GitHub залишається джерелом коду та релізів. Усі попередні архіви зберігаються до окремого рішення.
- Документаційна перевірка виявила втрату буквального історичного якоря Taxo 10.3 / `v10.3`; відновлено без послаблення тесту.

## 20.11.2026 — 10.23-r1 Stable/Latest; 10.23-r2 Test

**Stable/Latest:** [10.23-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.23-r1), 20.11.2026, 8 файлів. Exact source `84184bbbf6c26b681c04feaebee19910269bd25c`; START #44600058957, Windows #44600058914, Win7 #44600058737, macOS #44600058736 — SUCCESS; Defender/integrity PASS. Promotion PR #565 merged `e307b1a05a1ee8b6ef277a3a02fa3b72576bac32`; historical publisher #44704009390 SUCCESS. Попередня stable [10.21-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.21-r2).

**Поточний тестовий випуск:** [10.23-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.23-r2), 19.11.2026, 8 файлів, prerelease. Exact source `ac0bd0d5078ab4bd4c76abcaa0ca9b72e776e03e`; START #44617883252, Windows #44617883284, Win7 #44617883325, macOS #44617883395 — SUCCESS; publisher #44619140603 SUCCESS після виправлення пошуку exact-source CI (#564). Код main залишається r2. Одноразовий full marker прибрано.

- Власник уточнив r1, не r2. Перевірки #565 пройдено; звичайний publisher пропущено, історичний завершився SUCCESS. Stable має 8 файлів, exact tag не змінено. README та переклади, посібники, стан і релізний індекс синхронізовано окремим docs checkpoint. #553/#556 відкриті, #562 — наступний вузький крок 10.23-r3. Резерв Google Drive потребує окремого підтвердження.

## 19.11.2026 — 10.23-r1: розширення захисту функцій Taxo

- PR #557 merged: 32 суворі UI-маршрути, автоматичне виявлення втрати команд/вкладок; перевірки наказів і каталогу.
- PR #558 merged: ідентичність тестової версії 10.23-r1. Immutable source `84184bbbf6c26b681c04feaebee19910269bd25c`.
- Exact-source START #44600058957, Windows #44600058914, Win7 #44600058737, macOS #44600058736 — SUCCESS; Defender/integrity PASS.
- PR #559 publisher trigger, #44601093398 SUCCESS. Test prerelease v10.23-r1, 6 assets. Stable v10.21-r2 untouched.
- Рамки: захист усього Taxo ще неповний; наступний крок 10.23-r2 — редагування ролі/примітки збереженого учасника наказу, Issue #553. Issue #556 — подальший аудит UI.

## 19.11.2026 — 10.22-r10: керування папками та виправлення PDF-додатка наказу

- За підтвердженим r9 розпочато 10.22-r10. Product PR #550: переміщення вкладених логічних папок, архівування/відновлення з усіма нащадками, перевірки циклів і заборона запису в архівні папки. «Додати документ у цю папку…» відкриває повний каталог навіть із порожньої папки; вибір папки не скидається після додавання. Повний backup/restore зберігає структуру та membership.
- За скріншотами власника уточнено два різні дефекти. Нерозумілий шлях «Експлуатація → Учасники / ТЗ» збережено окремо в Issue #553 (ще потребує end-to-end/manual acceptance). У PDF-додатку до наказу №30 ролі/ПІБ перекривали сусідні колонки: PR #551 замінив сирі рядки на Paragraph-клітинки, додав перенос і тести; пробний PDF візуально перевірений.
- Product PR #550 merged `4cfb2637683a6a2d74374919f6255ec957526411`; PDF PR #551 merged. Exact immutable product source **`56917daed4756dc4725cc58c43fcb900ce256f2c`**.
- Exact-source CI: START #44535065602, Windows #44535065617, Win7 #44535065603, macOS #44535065691 — SUCCESS, Defender/integrity PASS.
- Застарілий publisher PR #552 закрито без merge після зміни точного коду. Reconciled trigger PR #554 merged `bb01b7537e3309b2c45841731b361b789b1dc01c`; publisher #44536931544 SUCCESS.
- [v10.22-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.22-r10) — Test Portable, 6 assets (4 portable + START + SHA256); tag на точний продукт `56917dae…`. Stable/Latest **10.21-r2** без змін.
- Наступна кодова версія: **10.23-r1**; один вузький крок із Issue #553, окремо від майбутньої вхідної/вихідної кореспонденції PR #543.

## 19.11.2026 — 10.22-r9: власні логічні папки готових документів

- Після recovery r8 звірено START/HANDOFF/PROJECT_STATE, live GitHub, PR #543/#395, гілки та CI. Один Win7 run на main мав лише мережевий timeout оновлення Microsoft Defender; повтор пройшов SUCCESS без змін коду.
- Реалізовано **«Мої папки»** у каталозі «Документи»: власні та вкладені папки, перейменування, розміщення одного документа в одній або кількох папках. Файли документів фізично не переносяться, не перейменовуються і не копіюються.
- Структура папок і membership зберігаються окремо у `Data/DocumentLibrary/collections.json` з атомарним записом, перевіркою циклів, батьків, дублікатів назв/прив'язок і fail-closed читанням пошкодженого індексу. Залишок незавершеного temp-файла після обриву не блокує бібліотеку.
- Під час огляду виправлено важливий крайній випадок: prepared-документ не губиться з власної папки після реєстрації точної редакції у DocumentVault — логічний ключ лишається прив'язаним до стабільного походження документа.
- Додано regression для create/rename/nested/move core, кількох папок, фільтрації до pagination, повного backup/restore, пошкодженого індексу, interrupted-write residue і DocumentVault identity. Full START suite: **1556 tests**.
- Product PR #547 merged; final PR head `f1f01699f284d57b8db98bcef9473e3780276b0c`; immutable exact source `d38f6a2609775295dbd4885ebee58c9e587b9c2e`.
- Exact-source START #44517481797, Windows #44517481864, Win7 #44517482057, macOS Intel/ARM #44517481994 — SUCCESS; Defender/integrity PASS.
- Release-trigger PR #548 merged `5e5633214084535f1d594fc26ceea0e8c155befc`; publisher #44519029232 SUCCESS. [v10.22-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.22-r9) — Test Portable prerelease, рівно 6 assets, tag на exact product source.
- Stable/Latest **v10.21-r2** без змін. **10.22-r10 не починалася.** Наступний вузький крок — переміщення/перепідпорядкування та безпечне архівування власних папок; кореспонденція окремою наступною роботою.

## 19.11.2026 — 10.22-r8: дерево бібліотеки готових документів

- Власник визначив наступну структуру: бібліотека шаблонів окремо від готових документів; віртуальні дерева за видом/датою, згодом власні редаговані папки. Додатково доручено ділову переписку: журнали вхідних/вихідних листів, номери, кореспонденти, відповіді, строки й файли. План у draft PR #543 (не реалізація кореспонденції).
- З основи main `c37cf6c304a17ef23068c9f281bc204225bfd315` взято один вузький кодовий крок з Issue #289: «Документи» → «За видами / За датами», роки/місяці, «Без дати» і «Усі документи». Кількість береться з повного snapshot, вузол фільтрує до сторінок, існуючі пошук/фільтри/сортування зберігаються. Чиста read-only логіка у `document_library_tree.py`, окремі регресійні тести. Не чіпали DocumentVault, SQLite, скани, підписи, backup/restore чи пари водій↔ТЗ.
- Product PR #544 merged; final head `054061fb85bf85e975f976ce82ab3ddc5a00472c`; exact product source `c3274b85d8e5f9fd7de0cb9172da63b2d392daa8`.
- Exact-source START #44506037689, Windows #44506037500, Win7 #44506037901, macOS Intel/ARM #44506037619 — SUCCESS, Defender/integrity PASS. PR-head checks також SUCCESS.
- Release-trigger PR #545 з незмінним marker Stable `10.21-r2`, merged `525083510f5ea43a4abd447f979ae3304071b96e`; publisher #44507263991 SUCCESS.
- [v10.22-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.22-r8) — Test Portable prerelease, tag на точний product source, рівно 6 файлів (4 Portable, START, SHA256). Stable/Latest [v10.21-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.21-r2) без змін.
- **10.22-r9 ще не почалася.** Наступна безпечна вузька дія: користувацькі логічні папки з контрольованим збереженням і перевіреним backup/restore; реєстр кореспонденції окремими подальшими ревізіями. Після recovery merge звірити main/PR/CI.

## 18.11.2026 — 10.22-r7: сортування каталогу за категорією

- Після fresh recovery взято один вузький пункт Issue #289: заголовок «Категорія» у спільному каталозі «Документи» тепер сортує А→Я / Я→А.
- Сортування застосовується до всього вже відфільтрованого списку до pagination. «Не визначено» залишається внизу в обох напрямках; «Скинути фільтри» повертає стандартний порядок за датою.
- Product PR #540 merged; final head `b7daf5f3b69bddf9240805c7608118145fc6c2e9`; immutable exact source `544da915100744f4fcf1e094f374d13c76c36c80`.
- Exact-source START #44404136276 **1540/1540**; Windows #44404136133, Win7 #44404136553, macOS Intel/ARM #44404136897 SUCCESS; Defender/integrity PASS.
- Release-trigger PR #541: перший required Win7 check впав лише через timeout оновлення Defender `0x80072ee2`; повторний запуск SUCCESS без змін коду.
- Release-trigger PR #541 merged `7494e415a005a3c30c453069fabce7deefe2c457`; publisher #44406105602 SUCCESS. [v10.22-r7](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.22-r7) Test Portable — 6 assets; tag points exactly to product source.
- DocumentVault, скани, паперовий підпис, backup/restore, схема БД, пари водій↔ТЗ і Stable не змінювалися.
- Stable/Latest **v10.21-r2** unchanged. **10.22-r8 not started.**

## 18.11.2026 — 10.22-r6: окремий напрям «Сезонні заходи»

- Після fresh recovery взято один вузький пункт Issue #289: накази `seasonal_operation` у спільному каталозі «Документи» тепер мають окрему категорію «Сезонні заходи».
- Класифікація лише зі структурованого `order_type`; вільний текст не аналізується. Кадрова серія має пріоритет.
- Перший START у PR #537 знайшов один застарілий regression fixture без сезонного рядка. Виправлено тільки тестові дані; production-логіку не послаблювали.
- Product PR #537 merged; final head `d764e56596dc30a0b4c717a0a6b0a5b56a7f39c9`; immutable exact source `28d2b838dae51a8ed009dd4b14fe1a0afa561384`.
- Exact-source START #44386227495 **1535/1535**; Windows #44386227504, Win7 #44386227480, macOS Intel/ARM #44386227490 SUCCESS; Defender/integrity PASS.
- Release-trigger PR #538 merged `c42d3554797ed3bfc133fd1337ab1288b8facc37`; publisher #44388264823 SUCCESS. [v10.22-r6](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.22-r6) Test Portable — 6 assets; tag points exactly to product source.
- DocumentVault, скани, паперовий підпис, backup/restore, схема БД, пари водій↔ТЗ і Stable не змінювалися.
- Stable/Latest **v10.21-r2** unchanged. **10.22-r7 not started.**

## 18.11.2026 — 10.22-r5: ручна позначка підписаного паперового документа

- Після прямого зауваження власника додано окрему колонку «Папір / підпис» та дію «Паперовий підпис…» з явною датою підписання. Відмітку можна скасувати без стирання історії.
- Паперовий підпис, скани та immutable DOCX — різні дані. Наявність скана не означає підпис; електронний підпис, юридична перевірка чи зміна бізнес-статусу не реалізуються.
- Append-only журнал `Data/DocumentVault/paper_original_events.json` у workspace, що автоматично входить до full backup/restore. Fail-closed перевірка некоректної дати, стороннього документа, пошкодженого журналу; суворий whitelist DocumentVault змінено лише для цього валідованого файла.
- Початковий START на гілці знайшов конфлікт whitelist і дві помилки тестування; виправлено до merge, повторний PR CI успішний.
- 4 нові regression-перевірки. Product PR #534 merged; final head `c7f79db2384ec359dc9cd5e62902f58c0a3fcdd9`; immutable exact source `576f93acd7d070a6786cfcd3c28af1d5f29d98c0`.
- Exact-source START #44375223718 **1531/1531**; Windows #44375224479, Win7 #44375223666, macOS Intel/ARM #44375223669 SUCCESS; Defender/integrity PASS.
- Release-trigger PR #535 merged `ef8f63bdf5771d2a365509d5786bbf9ab6a115e8`; publisher #44376388134 SUCCESS. [v10.22-r5](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.22-r5) Test Portable — 6 assets; tag points exactly to product source.
- Stable/Latest **v10.21-r2** unchanged. **10.22-r6 not started.**

## 18.11.2026 — 10.22-r4: відкриття документа зі сховища

- У спільному каталозі «Документи» «Відкрити вибране» для DocumentVault тепер відкриває сам документ через окрему тимчасову DOCX-копію тільки для читання.
- Перед створенням копії повторно перевіряються індекс, розмір і SHA-256; immutable-файл у `Data/DocumentVault` зовнішній програмі не передається. Пошкоджений/підмінений об'єкт блокується.
- Додано 3 regression-перевірки: точні байти й розміщення поза vault/read-only, відмова при tamper, підключення дії в каталозі.
- Product PR #531 merged; final head `0f537c7ffe57c0628de4619eb8f2c19567beb02f`; immutable exact source `b01437828551fe309c2dfcba81572a9a9d51e628`.
- Exact-source START #44320801103 **1527/1527**; Windows #44320801102, Win7 #44320801191, macOS Intel/ARM #44320801139 SUCCESS; Defender/integrity PASS.
- Release-trigger PR #532 merged `7d443e25f8ec754f71a3749c6e46163d8aca8728`; publisher #44322860950 SUCCESS. [v10.22-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.22-r4) Test Portable — 6 assets, tag points exactly to product source.
- Stable/Latest **v10.21-r2** unchanged. **10.22-r5 not started.**

## 18.11.2026 — 10.22-r3: швидке скидання фільтрів каталогу

- Вікно «Документи»: кнопка «Скинути фільтри» очищає всі обмеження (джерело, скани, пошук, дати, тип, категорію, рік/місяць, працівника/ТЗ) і повертає список з новішими документами першими. Скидає сторінку та скасовує відкладений пошук, щоб не читати каталог повторно.
- Не змінювались файли, сховище, скани, БД, backup/restore, security/dependencies, пари водій↔ТЗ чи правила наказів.
- Product PR #528 merged, final head `96f5ad3567d9314eac4a1a42529900a05f729a2a`, immutable source `bb3e7fb77e50dc0bd963e1a2a5c164296cfb1722`. Exact-source START #44301305636 **1524/1524**; Windows #44301305635, Win7 #44301305627, macOS #44301305732 SUCCESS; Defender/integrity PASS.
- Release-trigger PR #529 merged `3dcb3f22c9c1ccd8123dba945f933a210de82f6d`; publisher #44302569986 SUCCESS. [v10.22-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.22-r3) Test Portable — 6 assets.
- Stable/Latest **v10.21-r2** unchanged. **10.22-r4 not started.**

## 18.11.2026 — 10.22-r2: точний зріз документів за працівником і ТЗ

- Після повного recovery 10.22-r1 взято наступний незалежний крок Issue #289 у спільному каталозі «Документи».
- Додано read-only фільтри за конкретним працівником і транспортним засобом. Джерело — тільки структуровані зв'язки: `operations_order_entities` з frozen snapshot для звичайних наказів та `vehicle_driver_assignments` для наказів про закріплення.
- Однакові ПІБ розрізняються за stable Taxo ID; вільний текст теми не використовується для автоматичного приписування документа людині чи ТЗ. Старі документи без структурованого зв'язку не переписуються.
- Колонка «Працівники / ТЗ» і пошук показують структуровані реквізити; нові фільтри комбінуються з роком/місяцем, «Від / До», типом, категорією, джерелом, сканами й пошуком до pagination.
- Product PR #525 merged; final PR head `98ef9e391765de6578fc4a666d13820dba9abb9d`; immutable exact source `0aac6e80025cdcc5b54f2f393dbc256f40e42f2d`.
- Exact-source START #44291976150 **1520/1520**; Windows #44291976175, Win7 #44291976210, macOS Intel/ARM #44291976217 SUCCESS; Defender/integrity PASS.
- Release-trigger PR #526 merged `c51f2016b12187d87ab4567d5649f5a1747bec40`; publisher #44293509376 SUCCESS. [v10.22-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.22-r2) — Test Portable, 6 assets, exact tag source above.
- Stable/Latest **v10.21-r2** unchanged. **10.22-r3 not started.**

## 18.11.2026 — 10.22-r1: швидка навігація каталогу за роком і місяцем

- Після завершення лінії 10.21 взято один незалежний крок у каталозі «Документи»: швидкі read-only фільтри «Рік» / «Місяць».
- Роки й місяці формуються тільки з коректних дат, реально присутніх у каталозі. При зміні року місяць скидається; місяць може працювати і без року по всіх роках. Старі записи з порожньою/некоректною датою не зникають у звичайному режимі.
- Нові фільтри комбінуються з пошуком, джерелом, сканами, «Від / До», типом і категорією до pagination. Файли, DocumentVault, скани, backup/restore, схема БД та механізм пар не змінювались.
- Product PR #522 merged; final PR head `fa4142f674e975ce76f17647bb478ea7c53fba9f`; immutable exact source `4d108acc1eac69c120244c19d32c89e112f6afcd`.
- Exact-source START #44280221670 **1511/1511**; Windows #44280221497, Win7 #44280221443, macOS Intel/ARM #44280221618 SUCCESS; Defender/integrity PASS.
- Release-trigger PR #523 merged `061ebf398f69591703ee996582a1ce7219b17da6`; publisher #44284701235 SUCCESS. [v10.22-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.22-r1) — Test Portable, 6 assets, exact tag source above.
- Stable/Latest **v10.21-r2** unchanged. **10.22-r2 not started.**

## 18.11.2026 — 10.21-r10: категорії у спільному каталозі «Документи»

- Після повного recovery r9 механізм пар залишено без змін на майбутнє ручне тестування власника. Для незалежного наступного кроку взято каталог «Документи».
- Додано структуровані категорії: **Кадрові**, **Експлуатаційні**, **Охорона праці**, **БДР**, **Пожежна безпека**, а для старих записів без структурованого напряму — **Не визначено**.
- Для наказів категорія походить тільки з `order_series` + `order_type`; вільний текст теми не використовується для автоматичної класифікації. Кадрова серія має пріоритет.
- У UI додано окрему колонку й read-only фільтр «Категорія». Він комбінується з пошуком, джерелом, сканами, періодом і типом до pagination.
- Додано regression, включно з temp-SQLite перевіркою, що слова «Охорона праці»/«БДР» у довільній темі самі не змінюють категорію. Аудит: `docs/maintenance/AUDIT_DOCUMENT_CATEGORY_FILTER_10_21_R10.md`.
- Product PR #519 merged; final PR head `fdedb8bc013d1dcf51174c6a0b834f3780e39158`; immutable exact source `3c6a4aedaf18399f3688d02bba3eb0cd30dd74ad`.
- Exact-source START #44270332491 **1501/1501**; Windows #44270332484, Win7 #44270332389, macOS Intel/ARM #44270332442 SUCCESS; Defender/integrity PASS.
- Release-trigger PR #520 merged `f78e213b496117c400599568ff4133fd1f9b616c`; publisher #44271925495 SUCCESS. [v10.21-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.21-r10) — Test Portable, 6 assets, tag points exactly to product source above.
- Stable/Latest **v10.21-r2** unchanged. Лінія 10.21 завершила r10; наступна кодова ревізія — **10.22-r1**.

## 18.11.2026 — ручне приймання 10.21-r9

- Власник вручну перевірив механізм пар у 10.21-r9 і повідомив: «Вроді перевірив, нічого не знайшов».
- Ручне приймання зафіксовано як PASS; Issue #511 закрито. Новий дефект, якщо з’явиться надалі, не відкриває стару проблему автоматично — його фіксувати окремо.

## 17.11.2026 — 10.21-r9: редагування й перенесення пар у власному наказі

- Власник вручну перевірив r8 і повідомив: пари не редагуються, механізм нелогічний, «наказ → редагування → збереження» перекидає до загального вікна з купою пар без результату. Негативний результат записано в Issue #511, r8 не вважається вручну прийнятою.
- Перевірка коду підтвердила два примусових переходи: `_open_existing_assignment_manager()` знищував редактор і перемикав вкладку, а `order_editor_ui.save()` переводив збережений порожній наказ у загальний список. Обидва прибрано.
- У наявному наказі: вибір рядка + «Редагувати вибрану пару…»/подвійний клік, «Додати пару…», «Прибрати вибрану пару». Список конкретного наказу оновлюється одразу, немає автоматичного переходу між вкладками. «Зберегти пару» — окрема явна операція, яка не записує незбережений текст наказу.
- Новий наказ: «Замінити вибрану пару», «Взяти готові пари з наказів…». Імпорт читає точні зв'язки з попередніх наказів «Експлуатації», дозволяє шукати, виключає скасовані джерела та повтори, не змінює джерела.
- Додано regression для переставленого порядку списків, дубліката, неоднозначного вибору, скасування, CRUD, повторного відкриття і UI переходу у тому самому наказі. Старі власницькі сценарії з 12 парами, DOCX/PDF/JPG та backup/restore збережені.
- Проміжні тести знайшли помилкові припущення щодо транзакцій у тестах та старі точні перевірки номера r8; виправлені саме тести без відключення перевірок. Фінальний product PR #516 merged: head `0c32fc975c281ae976a5f25bba9cf38c199ea050`, immutable exact source `77b80c77f9fd084208d32847c62a5d16c4640262`.
- Exact-source START #44180404692 **1491/1491**; Windows #44180404613, Win7 #44180404568, macOS Intel/ARM #44180404629 SUCCESS; Defender/integrity PASS.
- Release-trigger PR #517 merged `95d3405c25c7ad7bcc5aa6a2e29991bd74753a8a`; publisher #44181523720 SUCCESS. [v10.21-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.21-r9) Test Portable: 6 assets, exact tag source above. Stable/Latest **v10.21-r2** unchanged.
- Issue #511 залишено відкритим для ручного приймання r9. **10.21-r10 ще не починалася.**

## 17.11.2026 — 10.21-r8: явні пари водій↔ТЗ у наказах

- Fresh recovery found live GitHub ahead of the user-provided checkpoint: 10.21-r7 was already product/release/recovery complete on main `874dbc8bb3ce5a92f31653deffa02412e9f5963a`; no pre-existing r8/#511 work branch was found.
- Root cause of the first Issue #511 screenshot confirmed in code: equal-sized independent vehicle/driver selections were paired by positional `zip`. r8 removes that silent behavior.
- New-order editor now stages explicit concrete pairs into a visible table: exactly one vehicle + one/more drivers per action, repeat for another vehicle. Unstaged selections block save. Existing-order bulk add follows the same safe rule; older stored orders are not rewritten.
- The owner regression with 12 pairs was converted from implicit 12+12 list zipping to explicit pair staging while retaining DB, reopen, DOCX/PDF/JPG and backup/restore checks.
- Intermediate CI exposed only stale regression/version guards that still expected the former implicit behavior or literal r7 identity; these were corrected before merge. Final product PR #513 merged; final PR head `55056ffccb9eb4c5de523e4d3109f2304cba0620`; immutable exact product source `c9dc9799c22565b56c737216983dd900265c29bd`.
- Exact-source START #44167952855 **1475/1475**; Windows #44167952924, Win7 #44167952849, macOS Intel/ARM #44167952840 SUCCESS; Defender/integrity PASS.
- Release-trigger PR #514 merged `293ddccfcf88433e7a331d79372e4fe1c71239b4`; publisher #44169744409 SUCCESS. [v10.21-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.21-r8) is an immutable Test Portable prerelease with 6 assets and exact tag source `c9dc9799c22565b56c737216983dd900265c29bd`. Stable/Latest remains v10.21-r2.
- The second owner-reported problem — taking prepared pairs from «Експлуатація» — is intentionally **not** marked fixed by r8 and remains the next narrow part of Issue #511. **10.21-r9 not started.**

## 17.11.2026 — 10.21-r7: календар «Дата…» у шляхівках

- Started after r6 recovery closed, from main `e086dbde708f8564c966793d70ed0976aabd01ac`; no existing r7 branch. Used existing `calendar_button` and `show_calendar_picker` from the main schedule, without new dependencies.
- Selecting a new date refreshes only waybill-window day; cancel or same day does not cause refresh; r6 navigation remains. Separate regression tests added; no DB/waybill data or security changes.
- Product PR #509 merged, final PR head `dcbc81b363c4de737a20bcbf7d9869c0e61a8ef3`; immutable exact source `b3185f5f558d96880cc8c2614529d0fb2d0de660`.
- Exact-source START #44159339508 **1469/1469**; Windows #44159339500, Win7 #44159340068, macOS Intel/ARM #44159339556 SUCCESS; Defender/integrity PASS.
- Trigger PR #510 merged `4f9eafa9729f15b25dd1bf26385e87e3fe1aa520`; publisher #44161402744 SUCCESS. [v10.21-r7](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.21-r7) Test prerelease, 6 assets, exact source verified. Stable/Latest v10.21-r2 unchanged.
- New high-priority owner defect, two screenshots: wrong pairs when choosing drivers and vehicles, plus inability to select prepared pairs from «Експлуатація». Separate [Issue #511](https://github.com/RomanZavadaM/Taxo/issues/511) created; no r8 work started. Manual owner UI acceptance r7 not yet recorded.

## 17.11.2026 — 10.21-r6: власна навігація по даті у «Шляхівках»

- Після recovery live GitHub випереджав HANDOFF: 10.21-r5 вже була product/release завершена, але recovery PR #505 ще був open. #505 перевірено як docs-only і merged `e6658d1d1f1c374ff9e074d6ca95a1b924f50205`; лише після цього почато r6.
- Зауваження власника зі скриншота: у вікні «Шляхівки» незручно послідовно вводити кілометраж із паперових шляхівок, бо немає власного переходу по даті.
- Вузький UX slice: редаговане `ДД.ММ.РРРР`, Enter/«Перейти», «День -», «Сьогодні», «День +». Змінюється тільки день відкритого waybill-window; головний графік і дані не переписуються.
- Реалізація винесена в `src/taxo/waybill_date_navigation.py` і підключена через feature registry. БД/schema, odometer rules, issuance/voiding, plan/fact, backup/restore, security та dependencies без змін.
- Проміжний START `44148899029`: 1464 tests, 1 failure — layer imported, але descriptor не був внесений у registry через невдале текстове вставлення. Виправлено до merge; це не продуктова помилка логіки дати.
- Product PR #506 merged. Final PR head `e94c39080e2d2ab0e3db25bc7639edd50483c70f`; exact immutable source `ef444e7753ee0f112baf8729ca6cceefea738652`.
- Exact-source: START `44150116439` **1464/1464**; Windows `44150116540`; Win7 `44150116763`; macOS Intel/ARM `44150116499` SUCCESS; Defender/integrity PASS.
- Release-trigger PR #507 merged `f89351973061538407e64e5c9746a0aec358bca9`; publisher `44151934906` SUCCESS. [v10.21-r6](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.21-r6) — Test prerelease, exact tag source `ef444e7753ee…`, 6 assets = 4 Portable + START + SHA256.
- Stable/Latest **v10.21-r2** unchanged. Ручна UI-перевірка власником нового поля дати ще не зафіксована. **10.21-r7 не розпочата**.

## 17.11.2026 — 10.21-r5: сортування каталогу за «№»

- Fresh verification: main `fd0e97f9af7cb54bf5112188cd1004e414d829fe`, 415 refs, r5 не було, старий docs-only PR #395. Попередній main CI успішний.
- Один вузький Issue #289 крок: у «Документи» клік «№» перемикає natural numeric сортування ▲/▼ (2 перед 10; 2-А перед 10-А); порожні номери наприкінці. Фільтри перед сортуванням, сортування до пагінації, перемикання на першу сторінку. Сортування за датою r4 збережено.
- Перший проміжний START помітив неправильне regex-екранування числових частин у новій реалізації; виправлено до merge, старі проміжні runs не враховуються.
- Product PR #503 merged; final PR head `639d4461b2119dd7caebd37f8fb18e3ded5a890e`, exact release source `d3f01d1cefd11ac5cab15054dfab85d962c0a84c`.
- Exact-source CI: START `44141706069` **1459/1459**, Windows `44141706165`, Win7 `44141706293`, macOS Intel/ARM `44141706021` SUCCESS; Defender/integrity PASS.
- Release-trigger PR #504 merged `1515b1b52fe0a9e9d38d49bed7fd4f06f0de674f`; publisher `44143863239` SUCCESS. [v10.21-r5](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.21-r5) Test prerelease, immutable exact tag `d3f01d1c…`, 6 assets = 4 Portable + START + SHA256.
- Stable/Latest **v10.21-r2** unchanged, 8 assets. Сховище, файли, скани, backup/restore, бізнес-статуси, schema і КЕП не змінювалися. **10.21-r6 не розпочата**.

## 17.11.2026 — 10.21-r4: сортування дати в каталозі «Документи»

- Fresh GitHub verification: `main` `96c3fd4516addc0e95a93f3df024f8e97a62f3ac`, 412 refs (включно з гілками без PR), жодної r4 гілки; старий docs-only PR #395 не є продуктовою роботою.
- Один bounded slice Issue #289: натискання на заголовок «Дата» перемикає новіші ▼ / старіші ▲ на всьому відфільтрованому списку **до пагінації**. Некоректні й порожні дати в кінці; однакові дати зберігають вихідний порядок джерела.
- Новий regression `tests/test_v10_21_r4_document_date_sort.py`, оновлення version guards. Перший START: 1454 тестів, 1 failure лише через неправильне очікування порядку рівних дат у новому тесті; виправлено сам тест, продукт без змін.
- Product PR #500 merged; final PR head `4540da0b17b85348195701f108adeaf33f5ad3f7`, immutable release source `abc0d8848752b70d50f8d2d55983ed83159f24a7`.
- Exact-source CI: START `44125366421` **1454/1454**; Windows `44125366461`, Win7 `44125366427`, macOS Intel/ARM `44125366431` SUCCESS; Defender/integrity PASS.
- Release-trigger PR #501 merged як `d575f1b51caaf8f659dd2c2dc5f24b73271138af`, stable marker value `10.21-r2` не змінено. Publisher `44127599704` attempt 1 failure: remote artifact HTTP 503 egress during Mac Intel download; prerelease/tag ще не було. Rerun only publisher attempt 2 SUCCESS.
- [v10.21-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.21-r4) опубліковано Test prerelease: exact tag source `abc0d8848752b70d50f8d2d55983ed83159f24a7`, 6 assets — 4 Portable + START + SHA256. Stable/GitHub Latest **v10.21-r2** незмінний (8 assets).
- Документна модель, файли, скани, backup/restore, бізнес-статуси, КЕП та залежності не змінювалися. **10.21-r5 ще не розпочата**; наступний вузький крок тільки після fresh verification.

## 17.11.2026 — Promotion 10.21-r2 → Stable/Latest

- Пряма команда власника: зробити саме 10.21-r2 стабільною. PR #499 merged `cdaaafe6078d55bbc7a2b3f5d605fc840d2d1cb6`; історичний promoter `44116866634` SUCCESS.
- Stable/Latest `v10.21-r2` — 8 assets: 2 Windows installers, 4 portable, START, SHA256; immutable source `b104f94ace0ae355df79c914b3be6f39417bd6e9` з exact-source 1442/1442 і Defender/integrity PASS.
- `v10.21-r3` залишається test prerelease 6 assets, code source `f8a30882c473568293b3123e1f23feca22e54334`. Main не повернуто на r2; product code r3 лишився інтегрованим.
- Звичайний publish-current на службовому merge #499 відхилив дублювання вже існуючого release, спеціальний stable promoter завершився успішно.

## 17.11.2026 — 10.21-r3: фільтр документів за типом

- Fresh verification почався з main `2145f025c82471b4917e5fafa20f2a821e7b169e`; перевірено 408 refs, включно з гілками без PR. 10.21-r2 вже була завершена/recovery-закрита; готової r3 гілки/PR не було.
- Один bounded slice Issue #289: у загальному каталозі «Документи» додано read-only фільтр «Тип». Значення формуються з уже наявного структурованого поля `kind`; без вгадування категорій і без міграції.
- Точний тип застосовується до повного snapshot до пагінації й комбінується з пошуком, джерелом, сканами та періодом «Від / До». Категорії БДР/ОП/кадрові та employee/vehicle navigation лишились поза r3.
- Перший START на проміжному head: 1448 тестів, 1 failure лише у новому тесті через жорстке очікування Unicode-порядку українських назв. Виправлено тест на перевірку складу значень; продукт не змінювався.
- Product PR #496 merged; final product head `7ad2df8ba4dd08d754cb1f47ea29b804438a4979`; exact immutable release source `f8a30882c473568293b3123e1f23feca22e54334`.
- Exact-source CI: START `44111408334` — **1448/1448**; Windows `44111408360`; Win7 `44111408405`; macOS Intel/ARM `44111408772` — SUCCESS. Defender та post-scan integrity PASS.
- Trigger PR #497 змінив лише кінцевий перенос рядка stable marker; значення `10.20-r5` лишилось незмінним. Merged `a301ed020d62831257748c7658d5bc61987d4e98`; publisher `44113848030` SUCCESS.
- [v10.21-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.21-r3) опубліковано як Test prerelease; tag exact source `f8a30882c473568293b3123e1f23feca22e54334`; рівно 6 uploaded assets: 4 Portable + START + SHA256.
- На момент публікації r3 Stable/Latest ще була **v10.20-r5**; пізніше за прямою командою власника r2 підвищено до Stable/Latest (див. запис вище). Сховище/файли/скани/backup/status не змінювались; без КЕП/e-signature, auto «підписано», physical purge, migration або нових залежностей.
- **10.21-r4 не розпочата.** Наступний крок визначати лише після fresh recovery. Детальний аудит: `docs/maintenance/AUDIT_DOCUMENT_TYPE_FILTER_10_21_R3.md`.

## 17.11.2026 — 10.21-r2: фільтр документів за періодом «Від / До»

- На старті live GitHub випереджав HANDOFF: 10.21-r1 уже була інтегрована й опублікована, відкритим лишався recovery PR #492. r1 не повторювали. У #492 macOS arm64 мав лише DNS `ENOTFOUND` під час upload artifact; перезапущено один job, після SUCCESS recovery merged як `bc63503e3b87bb0c5767c9c14ebd2f8b804aa6e3`.
- Після fresh verification готової r2 гілки/PR не було. Один bounded slice Issue #289: у загальному каталозі «Документи» додано необов'язковий read-only період «Від / До» у форматі РРРР-ММ-ДД.
- Межі включні, застосовуються до повного snapshot до пагінації та комбінуються з пошуком, джерелом і фільтром сканів. Некоректні межі дають явну помилку; записи без коректної дати не вважаються такими, що входять у активний період.
- Product PR #493 merged; final product head `96c9a551e031adf44846263d4f44cc3acb533083`; exact immutable release source `b104f94ace0ae355df79c914b3be6f39417bd6e9`.
- Exact-source CI: START `44102833144` — **1442/1442**; Windows `44102833224`; Win7 `44102833082`; macOS Intel/ARM `44102833261` — SUCCESS. Defender та post-scan integrity PASS.
- Trigger PR #494 змінив лише кінцевий перенос рядка stable marker; значення `10.20-r5` лишилось незмінним. Merged `751480375503f74cdc205d1d20ba5b34ff44cffe`; publisher `44105145533` SUCCESS.
- [v10.21-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.21-r2) опубліковано як Test prerelease; tag exact source `b104f94ace0ae355df79c914b3be6f39417bd6e9`; рівно 6 uploaded assets: 4 Portable + START + SHA256.
- Stable/GitHub Latest лишається **v10.20-r5**, 8 assets. Сховище/файли/скани/backup/status не змінювались; без КЕП/e-signature, auto «підписано», physical purge, migration або нових залежностей.
- **10.21-r3 не розпочата.** Наступний крок визначати лише після fresh recovery. Детальний аудит: `docs/maintenance/AUDIT_DOCUMENT_DATE_FILTER_10_21_R2.md`.

## 17.11.2026 — 10.21-r1: фільтр документів за наявністю сканів

- Fresh verification почався з main `9965827de5a75c64872848b54df2ccb6012d6a52`; перевірено 402 refs, включно з гілками без PR. Готової 10.21-r1 не було, тому стару роботу не повторювали.
- Один bounded slice Issue #289: у загальному каталозі «Документи» додано read-only фільтр «Усі» / «Є скани» / «Немає сканів» / «Помилка перевірки».
- Фільтр працює на повному snapshot до пагінації та поєднується з пошуком і джерелом. Вузькі режими стосуються лише DocumentVault; помилка перевірки не маскується як відсутність сканів.
- Product PR #490 merged; final product head `d0c2f0f34821f7443a877f556cb3152837422616`; exact immutable release source `c5e17aec02e60d8b87fc518165b7f62086dc5a9f`.
- Exact-source CI: START `44095180937` — **1436/1436**; Windows `44095181008`; Win7 `44095180907`; macOS Intel/ARM `44095180721` — SUCCESS. Defender та post-scan integrity PASS.
- Trigger PR #491 змінив лише кінцевий перенос рядка stable marker; значення `10.20-r5` лишилось незмінним. Merged `086b0c5dfbbbf707717dbabe97f4698d7d09f8f3`; publisher `44097198739` SUCCESS.
- [v10.21-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.21-r1) опубліковано як Test prerelease; tag exact source `c5e17aec02e60d8b87fc518165b7f62086dc5a9f`; рівно 6 uploaded assets: 4 Portable + START + SHA256.
- Stable/GitHub Latest лишається **v10.20-r5**, 8 assets. Файли/статуси/backup не змінювались; без КЕП/e-signature, auto «підписано», physical purge, migration, нових бізнес-статусів або залежностей.
- **10.21-r2 не розпочата.** Наступний крок визначати лише після fresh recovery. Детальний аудит: `docs/maintenance/AUDIT_DOCUMENT_SCAN_FILTER_10_21_R1.md`.

## 17.11.2026 — 10.20-r10: заміна скана зі збереженням історії

- PR #486 з виправленням RELEASE_INDEX перевірено й інтегровано: `2aa5f104d2b74a3e23fefbee626ae9e814adec87`. Fresh verification всіх refs виявив уже розпочату r10 гілку `6b798332c18c1adbe2ad299020c7b06e16867b70`, попри старий HANDOFF «не розпочата». Існуючу роботу збережено, дублювання не створювалось.
- Один slice #289: явна «Замінити…» для активного скана. Попередній файл фізично зберігається, історія показує «Замінено», full backup/restore зберігає обидві копії.
- Завершено legacy version guards; їхня предметна логіка не змінена. Додано відмову заміни неактивного скана, дві помилки запису/відкату без втрати байтів, tamper detection старого файла, реальне Tk-скасування/відмову і геометрію кнопок на 900×600 / 1024×700 / 1366×768 зі збільшеним шрифтом.
- Перша відновлена перевірка Win7 знайшла несумісний з Python 3.8 виклик `nametofont(root=...)` у новому тесті; виправлено через сумісний `Font(..., exists=True)`, без зміни продукту.
- Product PR #487 merged / exact immutable release source: `4661c929c2056f449a30152ed7fb231b1c9ba553`; final product head `c09842704889a1da1fab00e5280aa7561daa7ad6`. Release notes включено у product PR.
- Exact-source CI: START `44086412942` — **1430/1430**; Windows `44086412912`; Win7 `44086412809`; macOS Intel/ARM `44086412799` — SUCCESS. Defender та post-scan integrity PASS.
- Trigger PR #488 змінює лише HANDOFF і кінцевий перенос рядка stable marker (значення `10.20-r5` незмінне); merged `71f5bec74f2dad469a0dc7c67be1d232db77bf89`. Publisher `44087486860` SUCCESS.
- [v10.20-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.20-r10) опубліковано як Test prerelease; tag exact source `4661c929c2056f449a30152ed7fb231b1c9ba553`; рівно 6 uploaded assets: 4 Portable + START + SHA256.
- Stable/GitHub Latest лишається **v10.20-r5**, 8 assets. Без КЕП/e-signature, auto «підписано», physical purge, migration, нових бізнес-статусів або залежностей.
- Scan-filter відкладений і не реалізований. **10.21-r1 не розпочата**; наступний крок визначати після fresh recovery. Детальний аудит: `docs/maintenance/AUDIT_DOCUMENT_SCAN_REPLACEMENT_10_20_R10.md`.

## 17.11.2026 — 10.20-r9: індикатор активних сканів у каталозі документів

- Після fresh recovery з `main` `8743f964ce30740b463defe2c3cc1663cb883926` r8 не повторювали; вибрано один bounded slice Issue #289.
- У загальному вікні «Документи» додано колонку «Скани»: для DocumentVault показується «Немає» або «Є: N» за активними сканами. Прибрані у r8 скани не рахуються.
- Пошкодження/помилка перевірки сховища сканів не приховує каталог: показується «Помилка перевірки». КЕП, auto «підписано», physical purge, migration і нові формати даних не додавались.
- Перший START CI на проміжному head виявив 41 legacy version-guard із верхньою межею 10.20-r8. Оновлено тільки дозволи поточної версії; предметна логіка старих тестів не змінювалась.
- Product PR #482 merged as `3669470cd80304f0f82f6eb542664e59fbfcca1e`; final product head `e490e1cdac9624d288ae38cceab08e306bafeb25`.
- Release-notes PR #483 merged; exact release source `a607024d25557136b92c5de4a91ee1d6c7e8b1e1`.
- Exact-source CI: START `44074962416` — **1419/1419**; Windows `44074962450`; Win7 `44074962376`; macOS Intel/ARM `44074962435` — SUCCESS; Defender/integrity PASS.
- Release-trigger PR #484 merged as `d16617ed7e094405ece7e8bb90eecd3bd778b429`; publisher `44076489530` SUCCESS.
- [v10.20-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.20-r9) published as immutable **Test Portable** prerelease, exactly 6 assets, tag target exact source `a607024d...`.
- Stable/GitHub Latest remains **v10.20-r5**, 8 assets.
- **10.20-r10 не розпочата.** Наступний bounded slice визначати лише після нового live recovery.

## 16.11.2026 — звірка після переведення 10.20-r5 у Stable

- Live GitHub показав новіший стан, ніж HANDOFF: за рішенням власника PR #470 перевів історичний checkpoint **10.20-r5** у Stable/Latest.
- Початкове підвищення існуючого portable-only prerelease не могло сформувати повний stable-комплект; PR #472 виправив цей шлях. PR #473 закрито як дубль.
- Workflow `43910071886` на main `5e8b65e71ba502fc2116584027881fab099d79fe` — SUCCESS. GitHub Latest тепер [v10.20-r5](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.20-r5), exact source `8a56a2da438777e1fa4549ad2a63883a2ac67e31`, 8 assets.
- 10.20-r6 лишається Test prerelease і поточною інтегрованою продуктовою ревізією main.
- Виявлено, що **10.20-r7 уже реалізована** у draft PR #471, head `bd2ff059f88f38a50e730705a785dce1bf91e962`; START/Windows/Win7/macOS перевірки SUCCESS. Реалізацію не повторювати.
- Гілка r7 відстає від main лише на службові stable-promotion файли; продуктових конфліктів не виявлено.
- Поточні README, переклади, QUICK_START, recovery/state і release index приведено до фактичного Stable r5. Історичні release notes не переписуються.
- Наступна дія: після merge цього recovery/docs checkpoint повторно звірити PR #471 і інтегрувати готову r7, якщо live GitHub лишається зеленим.

## 16.11.2026 — 10.20-r6: додавання і перегляд списку сканів

- У звичайному вікні «Документи» для документа зі сховища додано «Скани…».
- Вікно показує назву, тип, розмір і SHA-256 прикріплених сканів та дозволяє додати PDF/JPG/JPEG/PNG/TIFF.
- Копіювання виконується у фоні; після успіху список оновлюється.
- Використовується захищене зберігання r5; скан не змінює бізнес-статус документа і не означає «підписано».
- Product PR #466 merged as `aae93d168b0054cb106d8bfc9f58e1e766827f81`; final product head `a0ac440e744ee05b01dd97c43aa8f4cc04e5e7d5`.
- Release-notes PR #467 merged; exact release source `5e2155e281f70dade77c5e4280a75b6634a31ffb`.
- Exact-main: 1404/1404; START `43902826028`; Windows `43902825913`; Win7 `43902826046`; macOS Intel/ARM `43902825971` — SUCCESS; Defender/integrity PASS.
- Release-trigger PR #468 merged as `60078a8193efc309e0ff509cef64b7452d452796`; publisher `43904948481` SUCCESS → [v10.20-r6](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.20-r6), 6 files. Stable/Latest v10.18-r3 unchanged.
- Наступний крок **10.20-r7**: явне «Відкрити» для вибраного скана після повторної перевірки файла; без автоматичного відкриття, КЕП, «підписано» чи міграції.

## 16.11.2026 — 10.20-r5: основа для сканів паперових оригіналів

- Додано безпечне зберігання добровільного скана як окремого незмінного вкладення до конкретного документа у сховищі.
- Підтримано PDF, JPG/JPEG, PNG, TIFF; перевіряється фактичний формат файла.
- Для вкладення зберігаються власний ID, розмір і SHA-256. Повтор того самого файла до одного документа блокується; підміна збереженого файла виявляється.
- Повна резервна копія та відновлення зберігають документ разом зі сканом.
- Наявність скана не означає «підписано»; КЕП і UI-кнопка не входили в r5.
- Product PR #462 merged as `b569bb012981956389feb8e66bfbcd19359c5ea8`.
- Release-notes PR #463 merged; exact release source `8a56a2da438777e1fa4549ad2a63883a2ac67e31`.
- Exact-main: 1400/1400; START `43894675169`; Windows `43894675281`; Win7 `43894675146`; macOS Intel/ARM `43894675212` — SUCCESS; Defender/integrity PASS.
- Release-trigger PR #464 merged as `c0773f1cb88fb132fcda794cab727e70a618c7ca`; publisher `43896901808` SUCCESS → [v10.20-r5](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.20-r5), 6 files. Stable/Latest v10.18-r3 unchanged.
- Наступний крок **10.20-r6**: кнопка «Додати скан…» + read-only перелік вкладень у звичайному документному шляху; без КЕП, автоматичного «підписано» і міграції.

## 16.11.2026 — 10.20-r4: єдиний список документів зі сховищем

- DocumentVault підключено до звичайного вікна «Документи».
- Той самий контрольований Word-документ у PaperDocuments + Vault показується одним рядком «Word + сховище» лише за точним ID-зв'язком; назва/дата не використовуються для автоматичного злиття.
- Додано фільтр «У сховищі», колонку «Джерело» і оновлення списку одразу після збереження у сховище.
- Помилка читання сховища не приховує справні Word-документи або накази.
- Під час оновлення старих перевірок версій була технічна помилка в тестових файлах; її виправлено до інтеграції. Після виправлення повний набір — 1390/1390.
- Product PR #458 merged as `7991806cedb3b2a19db431a40145f6fbab42d00c`; final product head `e9fa93d17d9e5508d59dcd22ec4fcde1aef5a0cb`.
- Release-notes PR #459 merged; точне джерело релізу `e38cb58a48e7d9b10f9b5d5006fed937b79c259e`.
- Перевірки: START `43849898433` — 1390/1390; Windows `43849898492`; Win7 `43849898530`; macOS Intel/ARM `43849898512` — SUCCESS; Defender/integrity PASS.
- Release-trigger PR #460 merged as `7678f720e2f8a4d8ae9f398b0371c941a16e4531`; publisher `43851460354` SUCCESS → [v10.20-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.20-r4), 6 assets. Stable/Latest v10.18-r3 unchanged.
- Наступний крок **10.20-r5**: основа для добровільних сканів паперових оригіналів як окремих незмінних вкладень до документа; без UI, КЕП, автоматичного «підписано» або міграції старих документів.

## 16.11.2026 — 10.20-r3: DocumentVault UI bridge

- Recovery виявив уже розпочату гілку `work/v10.20-r3-document-vault-ui`; реалізацію не повторювали, а продовжили з фактичного head.
- Додано явну дію збереження вибраної контрольованої prepared DOCX-редакції у чинний DocumentVault та окремий read-only browser/list/detail.
- Картка показує title/kind/date/status, revision, PaperDocuments/PreparedDocuments/CompanyTemplate provenance та exact SHA-256. Vault record не трактує файл як «підписано» чи інший бізнес-факт.
- Запис виконується через r2 immutable core поза Tk UI thread; duplicate/tamper/index/object/hash помилки лишаються fail-closed. `main.py` не роздувався.
- Перший CI на проміжному head знайшов лише два пропущені historical VERSION.txt guards; їх доповнено без зміни функціональної логіки. Final product head `b5fd4e2a4223d3cfef2d1ea09279b7e7cee3a376`.
- Product PR #454 merged as `42e7a1d71fbf80cc1b4c85551bb710d2f4d13496`. Release-notes PR #455 merged; exact product/release source `eec360a965738ecab97f38aeaa5ab8a7452ee1dd`.
- Exact-main CI: START `43842526461` — 1385/1385; Windows `43842526290`; Win7 `43842526261`; macOS Intel/ARM `43842526193` — SUCCESS; Defender/integrity PASS.
- Release-trigger PR #456 merged as `fefeb885b81b54709e69010a1251051ef7faf842`; publisher `43844149251` SUCCESS → [v10.20-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.20-r3), exactly 6 assets, target exact source SHA. Stable/Latest v10.18-r3 unchanged.
- Наступний bounded slice **10.20-r4**: DocumentVault як read-only source у чинному агрегованому каталозі «Документи» + exact provenance-based dedupe PaperDocuments/Vault; без migration/scans/signatures/business-status changes.

## 16.11.2026 — 10.20-r2: DocumentVault core

- Після recovery 10.20-r1 реалізовано один bounded slice без повторення prepared DOCX/PDF шляху.
- Додано окремий `document_vault_store.py` з workspace-relative `Data/DocumentVault`, immutable object storage та index schema `taxo.document-vault-index.v1`.
- Exact prepared DOCX-редакція реєструється лише явно; зберігаються PaperDocuments ID, prepared snapshot, document family/revision, CompanyTemplate provenance, exact SHA-256, title/kind/date і status `ready|archived`.
- Заборонено дублікати; tampered index/object, unknown fields, orphan files і source/hash mismatch виявляються fail-closed.
- Не додано auto-migration, scans/originals, signature evidence, digital signature чи implicit «підписано». UI навмисно не входив у цей core slice.
- Додано 10 нових regression tests; загальний exact-main набір — 1379/1379.
- Product PR #449 merged; final head `633922f32f4594fc0b6b4db9b8ed181fc4306447`, product merge `1519ebda983649a524a03fe0d14c8924d53fe2ff`.
- Release-notes PR #450 merged; exact product/release source `21eb1f668fbd6e915321afe40e2c78d105cdd48b`.
- Exact-main CI: START `43832998489`; Windows `43832998423`; Win7 `43832998510`; macOS Intel/ARM `43832998365` — SUCCESS; Defender/integrity PASS.
- Release-trigger PR #451 merged as `8ec2d07c4e7332748e419e9c7fad1eb6384888df`; publisher `43834523785` SUCCESS → [v10.20-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.20-r2), 6 assets, exact product target. Stable/Latest v10.18-r3 unchanged.
- Наступний bounded slice **10.20-r3**: окремий UI-міст prepared revision → DocumentVault і read-only list/detail; без migration/scans/signatures/implicit signed status.

## 15.11.2026 — 10.20-r1: inline images у prepared DOCX → PDF/print

- Після recovery 10.19-r10 номерна лінія коректно перейшла на 10.20-r1.
- Додано окремий `prepared_document_pdf_images.py`: безпечне вилучення/нормалізація inline-зображень із exact контрольованого DOCX.
- Підтримано inline image у body paragraphs та table cells; text/image order і базове paragraph alignment переносяться у ReportLab story.
- Безпека: limits на image count, compressed blob size, pixel count і normalized payload; зовнішні linked images не завантажуються.
- Fail-closed лишено для floating drawings, VML/legacy pictures, header/footer drawings, nested/complex table layout. Непідтримані конструкції не губляться мовчки.
- Перший CI failure був лише historical r10 guard, який вимагав відхиляти **всі** images; guard еволюціоновано так, щоб нові safe inline images дозволялись, а unsupported layouts лишались fail-closed.
- Product PR #446 merged; final head `1037f5923293ca4c265067537cd19cb6aa5ef589`, exact product/release source `f80a1e583f896f4d0d8f63265e7ab0aadb657185`.
- Exact-main CI: START `43761081149` — 1369/1369; Windows `43761081164`; Win7 `43761081155`; macOS Intel/ARM `43761081179` — SUCCESS; Defender/integrity PASS.
- Release-trigger PR #447 merged as `9fc246f335da4c3853e891a219fc7fdc8d839f6a`; publisher `43762135252` SUCCESS → [v10.20-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.20-r1), 6 assets, exact product target. Stable/Latest v10.18-r3 unchanged.
- Наступний bounded slice **10.20-r2**: DocumentVault core — storage/registry + provenance link to prepared revision; без migration/scans/signatures/implicit signed status.
- Через повторні `Error in input stream` наступний великий slice переноситься у новий чат після recovery checkpoint.

## 15.11.2026 — 10.19-r10: назва підприємства з БД та prepared PDF/друк

- За зауваженням власника `company.name` у формі CompanyTemplates більше не вимагає дублювання, якщо значення є у таблиці `company` активного workspace. Це editable default конкретної чернетки; TemplateLibrary/CompanyTemplates не мутуються.
- Додано `prepared_document_pdf.py` і дію «PDF / друк…» у каталозі контрольованих prepared DOCX. PDF береться саме з вибраної r1/r2/r3, записується окремо в Output і відкривається існуючим Taxo viewer/Print.
- PDF path не змінює DOCX, history, prepared/signature/business status і не вводить DocumentVault. Нових залежностей нема: python-docx + ReportLab.
- Під час pre-merge macOS ARM regression виявив, що системний шрифт може бути symlink. Перевірку виправлено без послаблення вимоги до реального font file; final head `14d41a88fd622547f04ef4eebc07a061210d51a3`.
- Embedded images у r10 fail-closed: Taxo відмовляється робити неповний PDF і радить Word, доки image/layout fidelity не реалізована окремо.
- Product PR #443 merged; exact product/release source `ff93ab2ddfe92f4eb8079d890ad8e7ffd7fe03e2`.
- Exact-main CI: START `43757634383` (1362/1362), Windows `43757634381`, Win7 `43757634387`, macOS Intel/ARM `43757634384` — SUCCESS; Windows/Win7 Defender та integrity PASS.
- Release-trigger PR #444 зберіг semantic Stable marker `10.18-r3`; publisher `43758634481` SUCCESS → [v10.19-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.19-r10), рівно 6 assets, target exact product SHA. Stable/Latest v10.18-r3 не змінено.
- Після r10 номерна лінія переходить на **10.20-r1**. Наступний bounded slice: embedded images у prepared PDF/print; DocumentVault/скани/підписи окремо.

## 15.11.2026 — 10.19-r9: повторне відкриття чернеток і історія Word-редакцій

- Продовжено шлях документа після r8 без повторення збереження DOCX у каталог.
- Додано окремий список збережених `PreparedDocuments`: після перезапуску Taxo snapshot можна знайти, переглянути, повторно експортувати в DOCX або явно зареєструвати в каталозі без повторного заповнення шаблону.
- Prepared DOCX редагується через окрему зовнішню копію. Відредагований Word-файл імпортується як нова незмінна редакція r2/r3…, старий файл не перезаписується. Каталог зберігає family ID, revision, previous document ID і content SHA-256.
- Пряме редагування prepared-файла з каталогу заблоковано на UI-шляху; імпорт перевіряє DOCX, відхиляє незмінений файл, небезпечні ZIP-шляхи та спробу імпортувати сам файл каталогу.
- Додано спільний lock запису PaperDocuments та regression на паралельні записи, щоб два вікна Taxo не втрачали записи `index.json`.
- Під час pre-merge CI знайдено лише пропущений historical version guard r7; виправлено до інтеграції. Final PR head `1e9a6e6b1ea5d81ae3ad4445c3213a935ff5007c` пройшов START/Windows/Win7/macOS; Defender/integrity PASS.
- Product PR #440 merged; exact product/release source `bc2bb95d26f0d89d40acb98a3c37efaee6ab060b`.
- Exact-main CI: START `43753739079`, Windows `43753739074`, Win7 `43753739194`, macOS Intel/ARM `43753739130` — SUCCESS; Windows/Win7 Defender та integrity PASS.
- Release-trigger PR #441 зберіг semantic Stable marker `10.18-r3`; publisher `43754690935` SUCCESS → [v10.19-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.19-r9), рівно 6 assets, target exact product SHA. Stable/Latest v10.18-r3 не змінено.
- Наступна дозволена ревізія **10.19-r10**: PDF/print із вибраної контрольованої prepared-редакції; DocumentVault, скани та підписні докази — окремо.

## 15.11.2026 — 10.19-r8: DOCX до каталогу документів

- Власник виявив розрив між експортом Word та реєстром документів. Змінено план r8 з PDF/print на цю практичну проблему.
- `prepared_document_registry.py`: явний запис immutable snapshot-backed DOCX у чинний PaperDocuments без бізнес-факту чи статусу підпису.
- У PaperDocuments index збережено source snapshot ID, CompanyTemplates ID, source revision/SHA, `document_status=prepared`. Без перезапису старих записів; дублі того самого snapshot відхиляються.
- UI preview: кнопка «Зберегти DOCX у каталозі Taxo» доступна лише після успішного збереження snapshot. Окремий зовнішній експорт DOCX працює як раніше.
- Product PR #437 merged; exact SHA `4829bc7e3369442cc7cee7ad9ec8797fc26362e5`.
- Exact-main CI: START `43747281993`, Windows `43747281941`, Win7 `43747281957`, macOS Intel/ARM `43747281991` — SUCCESS; обидва Windows Defender і integrity PASS.
- Release PR #438 merged; publisher `43748041618` SUCCESS → [v10.19-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.19-r8), 6 файлів, exact source SHA. Stable/Latest v10.18-r3 не змінено.
- Наступна 10.19-r9: перелік збережених prepared snapshots та безпечний імпорт відредагованого DOCX з історією, без заміни старого файла. PDF/print, скани та повний DocumentVault — окремо.

## 14.11.2026 — 10.19-r7 завершено й опубліковано

- DOCX export із immutable PreparedDocuments snapshot; окремий модуль, без повторного читання поточного шаблону, зі збереженням exact provenance.
- Product PR #434 merged, exact product SHA `0cfccee73eec9bcf0fbb07afc64c5d7a7949dfcc`.
- Exact-main START `43625038373`, Windows `43625038453`, Win7 `43625038422`, macOS Intel/ARM `43625038460` — SUCCESS. Windows/Win7 Defender та integrity PASS.
- Release PR #435 merged; publisher `43627285299` SUCCESS; [Test prerelease v10.19-r7](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.19-r7) містить 4 Portable + START + SHA256 і вказує точно на product SHA.
- Stable/Latest v10.18-r3 не змінено. Наступна дозволена 10.19-r8, PDF/print окремо від фінального архіву.
- Recovery після chat delivery timeout: з’ясовано, що GitHub продовжив і завершив PR #434 та main-builds, отже повторних збірок не запускали; закінчено вже підготовлений release PR #435.

## 14.11.2026 — 10.19-r6 recovered, integrated and released

- Recovery після нестабільного чату почався з live GitHub. Документи ще вказували r5 як завершену, але фактично вже існувала незавершена гілка `work/v10.19-r6-prepared-snapshot`; номер r6 не перевикористовувався і робота не починалась заново.
- Незавершена r6 вже містила immutable prepared-document snapshot storage. Після обриву лишилися застарілі historical version/START guards та один текстовий static guard; їх узгоджено без зміни snapshot design. Final branch exact head `1535bd7f92facf2d636f9dc7e656653a6eea1a24`.
- r6 додає explicit save підготовленої CompanyTemplates-чернетки в `Data/PreparedDocuments`: exact template ID/SHA/edit revision, normalized facts, rendered structure/content, SHA-256/size integrity index, atomic write, immutable API boundary і backup/restore coverage. Немає автоматичного business fact, DOCX/PDF, final archive, scan/signature side effects.
- Product PR #431 merged; exact product/release source `eca31f5d61fc382cebc4663ec511619b9dcd69e7`.
- Exact-main CI: START `43622027078`, Windows `43622027016`, Win7 `43622027066`, macOS Intel/ARM `43622027010` — SUCCESS. Windows і Win7 Microsoft Defender та post-scan integrity — PASS.
- Release trigger PR #432 зберіг semantic Stable marker `10.18-r3` і запустив existing guarded publisher. Publisher `43622926821` SUCCESS → immutable [v10.19-r6](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.19-r6), target exactly `eca31f5d61fc382cebc4663ec511619b9dcd69e7`, 6 assets (4 Portable + START + SHA256).
- GitHub Latest/Stable лишається [v10.18-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.18-r3).
- Наступна кодова ревізія після recovery checkpoint: **10.19-r7**, окремий DOCX renderer/export з immutable prepared snapshot-а; PDF/print і DocumentArchive — пізніші окремі slices.

## 14.11.2026 — 10.19-r5 integrated and released

- Exact product/release source `0ab0cc761078b38e391c1998ddf9feee7447d3a8`.
- Added user-facing CompanyTemplates flow: typed fact form backed by current employee/driver/vehicle registries, stable-ID snapshots, participant multi-select, explicit driver–vehicle pairs and read-only in-memory preview.
- Self-audit before merge found a weaker pair rule in the first r5 draft. Fixed before integration: one vehicle may have several drivers, one driver cannot be assigned to several different vehicles in one draft set, exact duplicate pairs are rejected. Regression covers both allowed and rejected cases.
- Tk values are collected only on UI thread; renderer workers receive plain Python facts. Stale form is rejected by exact source SHA guard. Registry adapter performs no SQL writes.
- PR #428 strict ruleset initially blocked merge because branch was behind main by 5 recovery commits. Verified zero changed-file intersection: main changed only HANDOFF/PROJECT_STATE/WORKLOG/RELEASE_INDEX. Main was merged into r5 with an ordinary two-parent merge commit, no force; required Windows check then PASS.
- Exact-main CI: START `43614552144`, Windows `43614552146`, Win7 `43614552095`, macOS `43614552161` — SUCCESS; Defender/integrity PASS.
- Release trigger PR #429 used existing guarded publisher. Publisher `43615561706` SUCCESS → immutable [v10.19-r5](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.19-r5), target exactly `0ab0cc761078b38e391c1998ddf9feee7447d3a8`, 6 assets (4 Portable + START + SHA256). Stable/Latest remains [v10.18-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.18-r3).
- Next code revision: **10.19-r6**, immutable snapshot of a filled draft as an intermediate document state; no automatic business fact, DOCX/PDF, DocumentArchive, scan or signature in the same slice.

## 14.11.2026 — 10.19-r4 integrated and released

- Exact product/release source `a408ddbea823defdc91d1dd562e99ebddd032622`.
- Added typed fact normalization and separate structural in-memory renderer for CompanyTemplates.
- Preview is write-free: no template mutation, main DB write, business fact, DocumentArchive or DOCX/PDF output.
- Exact-main CI: START 43607027278, Windows 43607027231, Win7 43607027233, macOS 43607027263 — SUCCESS; Defender/integrity PASS.
- Publisher 43607894395 SUCCESS → immutable `v10.19-r4 — Test Portable`, 6 assets.
- Intermediate regex escaping defect found by CI during module split was fixed before merge/release; final release source is correct.
- Next code revision: **10.19-r5**, fact-entry/selection UI + in-memory preview only.

## 14.11.2026 — 10.19-r3 editor threading fix integrated and released

- After v10.19-r2 publication, static review found one UI-thread defect: the CompanyTemplates save worker read Tk `StringVar` through `title.get()` from a background thread. This was a thread-safety risk, not a deterministic CI failure.
- Corrective PR #422 produced 10.19-r3 only: title is captured on the Tk/UI thread before worker start; the worker receives a plain Python string. Regression guard prevents Tk variable access from the save worker. No new product feature was added.
- Exact product/release source: `a89291553bca88a1b792d45f56cc99d5e93876b7`.
- Exact-main CI: START `43598231924`, Windows `43598231921`, Win7 `43598231945`, macOS Intel/ARM `43598231954` — SUCCESS. Windows and Win7 Defender + post-scan integrity — PASS.
- Release trigger PR #423 used the guarded publisher. Publisher `43599116472` SUCCESS → immutable prerelease [v10.19-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.19-r3), 6 assets, target exactly `a89291553bca88a1b792d45f56cc99d5e93876b7`. Stable/Latest remains [v10.18-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.18-r3).
- Issued v10.19-r2 was not overwritten or reused; release index marks it superseded by r3 for the UI-thread fix.
- Next product revision after recovery: **10.19-r4**, typed fact substitution into a selected CompanyTemplates revision and an in-memory preview draft; no DOCX/PDF/DocumentArchive in the same slice.

## 14.11.2026 — 10.19-r2 editor integrated and released

- PR #419 integrated the second CompanyTemplates slice; exact product/release source `6414e0fbeeca3f60d8bf609bc15fbf66482e5e82`.
- Added separate company-template list, structured text editor and versioned storage updates. Vendor `TemplateLibrary` remains read-only. Save writes a new company revision file and atomically moves the current index; the previous file is preserved. SHA-256 optimistic concurrency rejects stale silent overwrites.
- Editable surface is limited to user-visible text: title/description, block text/notes, list items, static-table text and appendices. IDs, block types, variables, data sources and provenance remain structural. Large instruction text roundtrip is covered.
- UI has Save/Cancel/X unsaved-change protection and background load/save workers. Storage, service, list UI and editor UI remain separate from `main.py`.
- Exact-main CI: START `43595242155`, Windows `43595242166`, Win7 `43595242114`, macOS `43595242059` — SUCCESS. Windows and Win7 Defender + post-scan integrity — PASS.
- Release trigger PR #420 used the existing guarded publisher without changing Stable semantics. Publisher `43595998112` SUCCESS → immutable prerelease [v10.19-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.19-r2), target exactly `6414e0fbeeca3f60d8bf609bc15fbf66482e5e82`, 6 assets (4 Portable + START + SHA256).
- Stable/Latest remains [v10.18-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.18-r3).
- Next code revision after recovery checkpoint: **10.19-r3** — typed fact substitution and a non-persistent document draft/preview; no final archive side effects.

## 14.11.2026 — 10.19-r1 integrated, released; full-build release rule changed

- PR #414 integrated product checkpoint 10.19-r1; exact product/release source `c1357d6ba84e521bfa332f99024fbc85c8304ec3`.
- r1 adds separate `CompanyTemplates` copies while vendor `TemplateLibrary` remains read-only; provenance/integrity, duplicate guard and template-zone backup checks are covered. Editor/Word/PDF/DocumentArchive remain for later revisions.
- Exact-main CI: START `43592182090`, Windows `43592182079`, Win7 `43592182138`, macOS `43592182091` — SUCCESS. Windows and Win7 Microsoft Defender gates and post-scan integrity checks — PASS.
- Release trigger PR #416 used the existing guarded publisher without changing Stable semantics. Publisher `43592683925` SUCCESS → immutable prerelease [v10.19-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.19-r1), target exactly `c1357d6ba84e521bfa332f99024fbc85c8304ec3`, 6 assets (4 Portable + START + SHA256). Stable/Latest remains [v10.18-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.18-r3).
- Owner changed release policy: when a new revision already has successful START + Windows + Windows 7 + macOS Intel + macOS ARM builds on one exact source SHA and required security/integrity gates pass, publish a Test prerelease from those completed exact-SHA artifacts if an immutable release does not already exist. Do not rebuild only for publication; never promote Stable automatically.
- PR #417 integrated this rule into `PROJECT_RULES.md`; stale PR #415 closed as superseded.
- Next code revision after recovery checkpoint: **10.19-r2**, editor for user-owned `CompanyTemplates` copy; vendor source remains untouched.

## 10.11.2026 — уточнення документації випуску 10.15-r4

- Після публікації встановлено: tag `ae0c673a42c5b633706efdffc1adfd5b1b70681d` створює START з документацією до PR #305. README у випущеному START містить застарілий стан r3, включно з помилковим твердженням про неопублікований r3.
- Актуальні описи й переклади вже в main; immutable тег і release не перезаписувалися. Включити актуальну документацію до наступної кодової ревізії.

## 10.11.2026 — 10.15-r4 опубліковано

- Exact product `ae0c673a42c5b633706efdffc1adfd5b1b70681d`: START [42807804380](https://github.com/RomanZavadaM/Taxo/actions/runs/42807804380), Windows [42807804065](https://github.com/RomanZavadaM/Taxo/actions/runs/42807804065), Win7 [42807804054](https://github.com/RomanZavadaM/Taxo/actions/runs/42807804054), macOS [42807804153](https://github.com/RomanZavadaM/Taxo/actions/runs/42807804153) — SUCCESS.
- [v10.15-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.15-r4) — prerelease, 8/8 assets, publisher [42808943357](https://github.com/RomanZavadaM/Taxo/actions/runs/42808943357) SUCCESS, tag = exact product; stable/latest v10.14-r4.
- Drive exact-source START artifact: `1QIyvVj4PPTKOjB3anHX4zX3IlxmhvA_X`, папка `02_CURRENT_MAIN`, 1 847 445 bytes; SHA256 до передавання `aa4449f6a3233a0e4dd7c0736acb73bf7fe04a14c5ab2ea67982a19777c6b4f2`. Після передавання перевірені назва, розмір і папка; повторне зчитування байтів не виконувалось.
- PR #305: оновлені сім README, інструкція, статус, release index, recovery; старі описи й стан збережені та звірені в приватному профілі `dev-strategy/profile/taxo/taxo-history/2026-11-10-before-10.15-r4/`.
- Наступна кодова ревізія 10.15-r5 після цього checkpoint: структурний етап наказів і інструктажів (#290); перенесення на цей момент не розпочиналося.

## 10.11.2026 — 10.15-r4 прийнято власником та інтегровано

- Власник повідомив, що тестував r4 і він, за його оцінкою, працює; доручив merge, релізний checkpoint, оновлення документації та перекладів.
- PR #304 merged: product `ae0c673a42c5b633706efdffc1adfd5b1b70681d`. PR-head `f199cdd6adef027788deffe3a9601daf8a87c2f3`: Windows [42807207434](https://github.com/RomanZavadaM/Taxo/actions/runs/42807207434), Win7 [42807207609](https://github.com/RomanZavadaM/Taxo/actions/runs/42807207609), macOS Intel/ARM [42807207436](https://github.com/RomanZavadaM/Taxo/actions/runs/42807207436) — SUCCESS.
- Exact-main CI та публікація мають бути звірені окремо; до наступної кодової ревізії потрібен завершений recovery checkpoint.
- До очищення описів копії дев'яти описових файлів і PROJECT_STATE записані та звірені у приватній гілці `dev-strategy/profile/taxo/taxo-history/2026-11-10-before-10.15-r4/`. Git та цей журнал залишають історію.
- Пріоритет після завершення checkpoint — реальна поетапна перебудова структури, починаючи з наказів та інструктажів; Issue #290.

## Перевірка документа ТЗ і відсутнього файла 10.11.2026

- PR #301 інтегровано: head `63d17d65d54a6fe187bb8cb1c6ca434958fa8bbd`, merge `fea9699ad638ad2b5f4a138f38488b771fb20c24`. Тест відновив пов'язаний із ТЗ 201 вигаданий PDF та реквізити; без вибору документів ТЗ файл не потрапив до ZIP.
- На вигаданих даних підтверджено ваду [#302](https://github.com/RomanZavadaM/Taxo/issues/302): коли документ працівника зник до копіювання, після відновлення запис і шлях залишились, файла немає, а контроль помилково показав копію та стан «Чинний». Ваду ще не виправлено.
- Exact head: Windows [42797582028](https://github.com/RomanZavadaM/Taxo/actions/runs/42797582028), Win7 [42797582005](https://github.com/RomanZavadaM/Taxo/actions/runs/42797582005), macOS Intel/ARM [42797582433](https://github.com/RomanZavadaM/Taxo/actions/runs/42797582433) — SUCCESS, тест у журналах ok, по 1057 тестів. Win7 — перевірка сумісності, не ручний запуск на Windows 7.
- Вікна створення і відновлення резерву та відкриття документів через програму ще не перевірені. Продукт, реліз і робочі дані не змінювалися.

## 10.11.2026 — відновлення прив'язаного PDF працівника

- PR #299: `tests/test_synthetic_workspace_restore.py` доповнено згенерованими вигаданими PDF та JPEG. PDF копіюється в `Data/EmployeeDocuments`, має запис документа, обов'язковість та контроль строку. У відновленій базі звіряються ID працівника, реквізити, вимоги і переносний шлях; PDF зчитується через pypdf і звіряється текст та байти. JPEG відкривається через Pillow.
- Exact PR head `a0df0a6b2855a24ce83987ae82d2b0caf0e4d735`: Windows [42794764832](https://github.com/RomanZavadaM/Taxo/actions/runs/42794764832), Win7 [42794764781](https://github.com/RomanZavadaM/Taxo/actions/runs/42794764781), macOS Intel/ARM [42794764605](https://github.com/RomanZavadaM/Taxo/actions/runs/42794764605) — SUCCESS; workflow на кожному виконує повний unittest discovery.
- Файл скану пов'язаний із записом за назвою; відкриття через інтерфейс і зв'язки документів ТЗ не перевірялись. Створення/відновлення копії — через функції, не через вікна. Тестові дані вигадані й тимчасові. Продуктова логіка, користувацькі дані та реліз не змінювались.

## 10.11.2026 — часткова карта персоналу, документів і графіка

- Досліджена база: `main 4e9e48b50ea464b6e3a7110c52e259d5df43df99`. Після перевірки: відкритих PR не виявлено; актуальний продукт 10.15-r3, stable v10.14-r4.
- Додано `docs/planning/FUNCTION_MAP_PERSONNEL_DOCUMENTS_SCHEDULE_2026-11-10.md`: частково простежено імпорт даних, картки, документи, вимоги, резервування вкладень і простий місячний графік; позначено наявні тести та невиконані перевірки.
- За статичним читанням контрольна ознака копії документа обчислюється за префіксом шляху без перевірки наявності файла в цій функції. Це ризик для практичного відтворення, не результат тесту і не твердження про всі екрани.
- Код і тести не запускалися; продукт, робочі дані та реліз не змінені. Далі — ізольований тест реалістичних вкладень та посилань і вікон backup/restore, включно з негативним випадком відсутнього файла.

## 10.11.2026 — ізольоване резервування / відновлення

- PR #296: карта `docs/planning/BACKUP_RESTORE_MAP_2026-11-10.md` і автоматичний тест `tests/test_synthetic_workspace_restore.py`. Вхідні дані вигадані, тимчасовий workspace і config задаються до імпорту. Продуктова логіка і схема не змінені.
- Тест створює реальним UI наказ з 12 парами, результати DOCX/PDF/JPG, окремі план і факт, документи інструктажу й стажування, основну і тахографічну БД та синтетичні файли вкладень. Після вибіркової повної копії і відновлення в порожнє сховище звіряє бази, пари, дані, індекс, DOCX/PDF, копії файлів і відмови. Зразки вкладень — контрольні байти, не справжні PDF/JPG; UI backup/restore і друк із відновленої БД ще не перевірені.
- Exact PR head `5284ec357f502993f302da39f00149c4a88a5e1d`: Windows [42790810896](https://github.com/RomanZavadaM/Taxo/actions/runs/42790810896), Win7 [42790811282](https://github.com/RomanZavadaM/Taxo/actions/runs/42790811282), macOS Intel/ARM [42790811050](https://github.com/RomanZavadaM/Taxo/actions/runs/42790811050) — SUCCESS; тест окремо знайдено в чотирьох журналах.
- Копія не містить необраних документів ТЗ, сканів або Output і навмисно виключає Backups/Logs. Продовжити карту персоналу, документів і графіків та підсилити тест відновлення відповідних посилань/інтерфейсу.

## 10.11.2026 — рішення власника та перша карта функцій

- База читання: `main f374b7b193466705a41bb3f60cb3d7a1ceff33c1`, продукт 10.15-r3; stable v10.14-r4. На початку роботи відкритих PR не виявлено.
- Власник погодив карту наявних сценаріїв з майбутнім розвитком і перевірку на ізольованому робочому сховищі. Перші напрями перенесення — накази та інструктажі, можливо окремими модулями. СТОІР окремо; акти ТО/робіт і запчастини/склад — майбутній розвиток. Каталог документів — спільний. Масовий перенос ядра та переписування міграцій на старті відкладено.
- Рішення зафіксовано в Issue #290: https://github.com/RomanZavadaM/Taxo/issues/290#issuecomment-6763545414 ; запис відновлення в Issue #61: https://github.com/RomanZavadaM/Taxo/issues/61#issuecomment-6763549967 .
- Складено першу частину карти `docs/planning/FUNCTION_MAP_ORDERS_INSTRUCTIONS_2026-11-10.md`: збереження, перегляд, друк, вибірковість резерву, зв'язки і наявні тести наказів/інструктажів; попередній індекс інших напрямів. Це **не повна карта Taxo**; код і тести під час складання не запускались. Продукт, база, версія, релізи не змінювались.
- Ризик для подальшої перевірки, не підтверджений дефект: вибір працівників інструктажу читається в момент збереження; перевірити втрату виділення. Окремо перевірити узгодженість файлів і початкового каталогу при збої.
- Наступна дія: доповнити карту/перевірки; створити ізольоване тестове сховище з вигаданими даними і перевірити вибраний повний backup/restore перед першим цілісним переносом наказового сценарію.

## 09.11.2026 — 10.15-r3 product merged, exact-main CI PASS, release checkpoint

- Owner rejected scattered CSV as a practical briefing archive, requested printable instruction text + signature sheet, and separate driver internship sheets.
- PR #292 merged into main: `eb71c64d3627ad3d02524b1735a1b53f155ec347`.
- New paperwork engine `paper_documents.py`, searchable Word list, full workspace path `Data/PaperDocuments`, backup regression and live feature routes.
- Driver internship UI based on driver/instructor/vehicle choices, printable field records for territory/route/control drive, paper-only signatures and admission decision.
- Updated README (Ukrainian), six translations, quick start, user manual, release index, product status, release notes.
- Exact PR-head Windows #1443, Windows 7 #417, macOS #1342 — SUCCESS.
- Exact product main Windows #1444, Windows 7 #418, macOS Intel+ARM #1343, START #2561 — **SUCCESS**. START source artifact #13706675051, 1 813 312 bytes.
- PR #293 merged → `d93ae63660abfeeeb8ee7298724288f75aea92dd`; existing publisher workflow #42690409737 SUCCESS → immutable [prerelease `v10.15-r3`](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.15-r3) with 8/8 verified assets and SHA256; tag source exactly `eb71c64d3627ad3d02524b1735a1b53f155ec347`. Stable Latest remains v10.14-r4.
- Stable / Latest remains `v10.14-r4`; manual acceptance r3 pending.
- **Drive START recovery:** `Taxo_CURRENT_MAIN_v10.15-r3_2026-11-09_START.zip`, file `11T-KbkowXAVxKORUmDkl2VK6eq_-Txkt`, 1 813 312 bytes, SHA256 `6ec7ff84caf45822d9194905980d8f55faa16d92bfff99d36822ac1d5d8e20f1`; 640 ZIP entries, no nested ZIP, package check OK.

- Owner decision: independent read-only architecture audit required before module extraction for 2–3× future expansion, Issue #290; complete catalog with optional signed scans Issue #289.
- Next: finish release/backup verification, merge recovery checkpoint; no r4 code until checkpoint.

## 09.11.2026 — 10.14-r10 integrated: cold-start crash pack/grid

- Owner exact-main r9 START на Windows впав до робочого вікна з `_tkinter.TclError: cannot use geometry manager pack ... already has slaves managed by grid`.
- Traceback привів у `v1048_features.py` до кнопки «Реєстр “Шлях”».
- Підтверджено historical conflict: v1048 пакував registry actions у legacy vehicle toolbar, v1066 пізніше переводив core controls того самого parent на grid.
- Старий `test_v10_8_r1.py` знав про конфлікт, але перевіряв його наявність; regression змінено так, щоб конфлікт був заборонений.
- PR #283 merged → exact main `12d6ff9e49b9a9ac2753b29f63828531c66bd1c8`.
- Registry/TCC vehicle actions винесено в окрему панель «Реєстри та облік ТЗ».
- Додано справжній cold-start smoke в окремому процесі з ізольованим workspace; він відтворює startup order і не забруднює решту regression suite.
- Exact-main: START #2556, Windows #1413, Win7 #389, macOS #1314 — SUCCESS; 1039 tests OK; cold-start PASS.
- START artifact #13682040160, 1 760 098 B; SHA256 `a8304385abe5e120a5802872909eb2bd892adbbf3ef6a1bd678244929e21671b`.
- Drive: `Taxo_CURRENT_MAIN_v10.14-r10_2026-11-09_START.zip`, ID `13aUUhV1yGawzaqdrujn_emPqyK999cey`.
- Stable лишається v10.14-r4. Manual acceptance r10 pending. Next code revision: 10.15-r1.

## 09.11.2026 — 10.14-r5 integrated: appendix edit lock removed

- Recovery виконано за START_HERE/HANDOFF/private profile/live GitHub; stable v10.14-r4 підтверджено й не змінено.
- Експлуатаційна перевірка виявила один реальний залишковий дефект: додатки до наказів мали старе обмеження «лише чернетка».
- PR #273 merged → main `df7c9c6d001445fa2ea5d0b0cd12c20a04d0c5e6`.
- Додатки можна додавати/редагувати/видаляти незалежно від статусу наказу/паперового підпису; delete audit snapshot включає додатки.
- PR-head CI: Windows #1368, Win7 #344, macOS #1269, START #2418 — SUCCESS.
- Exact-main CI: Windows #1369, Win7 #345, macOS #1270, START #2419 — SUCCESS; 1023 tests OK.
- Exact-main START artifact #13668314757, 1 729 037 B; Drive backup `Taxo_CURRENT_MAIN_v10.14-r5_2026-11-09_START.zip`, ID `1EsQ5pdJUEP9Fge0_Hiw41qCvtaxCNF9q`.
- Issue #264 completed; старий audit #175 закрито як completed, щоб не дублювати виконану роботу.
- Manual operational acceptance r5 — pending; next code revision 10.14-r6.

## 09.11.2026 — stable 10.14-r4 опубліковано, підтверджено GitHub Latest

- Docs PR #270 merged, README українською + EN/DE/ES/FR/KO/JA, release index/notes, посібники і відновлення оновлено.
- Exact release source `214f714f4804cb284fdcbc5b5a26418cef40937a`, CI Windows #1364 / Win7 #341 / macOS #1266 / START #2404 SUCCESS.
- Protected marker PR #271 merged (skip old current publisher); historical promoter run #3 SUCCESS.
- Release https://github.com/RomanZavadaM/Taxo/releases/tag/v10.14-r4 ; 8/8 assets, SHA256, stable/latest; previous v10.12-r10 rollback.
- Drive stable folder містить macOS ARM/Intel і START; Windows backup artifact ZIP >100MB відхилено конектором. Повний комплект офіційно збережений у GitHub Releases.
- Наступна кодова ревізія 10.14-r5, не використовувати виданий r4 повторно.
## 09.11.2026 — схвалено стабільну 10.14-r4, синхронізація документації

Власник повідомив, що основні сценарії загалом працюють; дав пряму команду видати стабільну 10.14-r4 та оновити README українською і EN/DE/ES/FR/KO/JA, release index, release notes, посібники, product status, recovery docs. Перевірена кодова база 677458afa06893b4d221130db72de4045187e0c8 (PR #268), Windows #1357 / Win7 #337 / macOS #1262 / START #2402 PASS. Код і підтримувані бібліотеки не змінювали. Для immutable release ще треба stable marker workflow, 8 assets, SHA256, latest confirmation. Наступна кодова версія — 10.14-r5.
## 10.14-r4 — єдиний вигляд наказів Word / PDF / JPG — 09.11.2026

- **Інтегровано:** PR #268, точний product commit `677458afa06893b4d221130db72de4045187e0c8`. Stable/Latest лишається `v10.12-r10`, наступна кодова ревізія — `10.14-r5`.
- Виправлено розходження макета, яке показав власник на прикладі наказу №25. Замість простого тексту Word формує редаговані таблиці: дата/номер/місце, транспорт/номер/водій, підпис. Зміст і структуру основного наказу Word і два PDF-шляхи отримують зі спільного `order_layout.py` + `order_pdf_sections.py`. JPG візуально походить від PDF.
- Враховані **додатки та структуровані переліки**: Word отримує їх із бази, як PDF із додатками. Не вирізати з маршруту друку `v1073_features.py`.
- З вікна наказу «Перегляд DOCX» більше не показує оманливий простий текст: за наявності PDF цього сеансу відкривається друкований PDF; інакше файл відкривається у Word-сумісній програмі комп'ютера. Загальний спрощений viewer для інших документів Taxo не змінювали.
- **Без нових бібліотек і без змін ліцензій:** використовуються наявні python-docx, ReportLab, PDFium/Pillow. Не додано PyMuPDF.
- PR-head перевірки **PASS**: Windows #1356, Win7 #336, macOS #1261, START #2401, з тестами таблиць двох водіїв і тексту додатка. **Exact-main CI PASS:** Windows #1357, Win7 #337, macOS Intel/ARM #1262, START #2402 — усі SUCCESS.
- **Exact-main START recovery ZIP перевірено**: `Taxo_CURRENT_MAIN_v10.14-r4_2026-11-09_START.zip`, 1 735 775 байтів, 614 файлів, SHA256 `24a55af49a53d581bd45c4472fbd6ea77391bcd98328cab65cb808d7b52215ef`; цілісність ZIP = OK; нові модулі присутні. **Google Drive backup CONFIRMED**: `02_CURRENT_MAIN`, ID `13cu1dNOBcVAS8zFO0Z1JnBUy212wu3dp`, https://drive.google.com/file/d/13cu1dNOBcVAS8zFO0Z1JnBUy212wu3dp/view .
- **Ручне приймання власником PENDING:** створити наказ із двома водіями, «Створити все», звірити справжні Word і PDF (таблиця, номер, місце, текст, підпис), JPG; повторити для наказу з додатками. Можливі невеликі відмінності переносу рядків/сторінок Word залежно від шрифтів.
- **Наступна безпечна дія:** підтвердити exact-main Windows/Win7/macOS PASS, завершити checkpoint-документацію, прийняти зворотний зв'язок власника. Новий код 10.14-r5 лише після цього. Не просувати stable автоматично.

**Незмінне правило власника:** Taxo — допоміжне середовище, паперові оригінали контролює людина; статус/підпис не блокують редагування чи видалення.

## 10.14-r3 — накази без програмних заборон — 09.11.2026

- **Product integrated:** PR #266; `main` product SHA `eb4a45ffa6336ff25342816e615d720b3f33b861`. Stable/Latest — **v10.12-r10**, без змін; наступна кодова ревізія — **10.14-r4**.
- **Рішення власника:** Taxo — допоміжна програма для документів. Справжній контроль офіційних наказів — за паперовими примірниками. Статус чи позначка паперового підпису не можуть блокувати редагування/видалення. Канонічна вимога Issue #264.
- Реалізовано: редагування наказів незалежно від статусу/підпису; позначка про паперовий підпис вмикається/вимикається; скасований наказ можна знову ввести в дію; видалення наказу після підтвердження; до журналу записуються реквізити наказу та пов'язані записи; картки працівників/ТЗ і вже створені DOCX/PDF/JPG зберігаються.
- Операційна цілісність: при видаленні прибираються лише зв'язки самого наказу; пов'язані закріплення можуть вплинути на допоміжний облік. Користувач отримує попередження; рішення за ним.
- PR-head CI: Windows #1352, Win7 #333, macOS #1258, START #2380 — **SUCCESS**; START ZIP перевірено, 1 724 071 байт, SHA256 `ffd0594374bac45c11c88a68681b05231ba791a9a81706df10e1a25097a403a6`.
- **Exact-main CI PASS:** Windows #1353, Win7 #334, macOS Intel/ARM #1259, START #2381 — SUCCESS; START містить 610 файлів, 1 725 852 байти, SHA256 `caba27007ed4e3e21193d010623d2c683f792a4d3febe9c079a8473bd43a24c5`. Google Drive recovery-copy підтверджена: `02_CURRENT_MAIN/Taxo_CURRENT_MAIN_v10.14-r3_2026-11-09_START.zip`, ID `1Qdb8WHiCTtkN7bKBF7pBaFxU8wctssya`, розмір 1 725 852 байти; URL https://drive.google.com/file/d/1Qdb8WHiCTtkN7bKBF7pBaFxU8wctssya/view .
- Ручне приймання власником — **PENDING**: перевірити виправлення чинного/підписаного/скасованого наказу, зняття відмітки паперового підпису, видалення, контроль файлів Word/PDF/JPG, відсутність впливу на картки людей/транспорту.
- **Одна наступна дія:** ручне приймання власником 10.14-r3 через `START.bat`: редагувати чинний/підписаний/скасований наказ, змінити позначку паперового підпису, видалити наказ з пов'язаними допоміжними записами, перевірити збереження карток людей/ТЗ та раніше створених DOCX/PDF/JPG. Після feedback планувати 10.14-r4. Не публікувати stable без окремого рішення.

## 10.14-r2 — накази: DOCX, PDF, JPG, 09.11.2026

- **Product merged:** PR #263, exact source `8ec6b2649f0f1a88da5851b4bc40486642165b69`. Stable/Latest лишається `v10.12-r10`. Next code revision: `10.14-r3`.
- Формати наказів: DOCX (редагований текст), PDF (друкований макет), JPG кожної сторінки (з PDFium), а також «Створити все». Перегляд у Taxo, відкриття зовнішньою програмою за вибором.
- Немає нових залежностей; ліцензійна перевірка у `docs/releases/RELEASE_NOTES_v10.14-r2.md`; PyMuPDF/AGPL не застосовується.
- PR-head Windows #1345, Win7 #327, macOS #1252, START #2358 — SUCCESS. Exact-main Windows #1346, Win7 #328, macOS #1253, START #2359 перевіряються; START SUCCESS.
- Owner ручний прийом ще **PENDING**. Не називати stable або опублікованим релізом.
- **Свіже рішення власника:** Taxo — допоміжне робоче середовище. Контроль офіційних документів — на паперових примірниках. **Не блокувати** редагування, зміну чи видалення наказів за ознакою статусу або підпису. Issue #264 замінено цим правилом; попередні заборони відкликані.
- **Одна наступна дія:** звірити exact-main CI, завершити контрольну документацію, далі у `10.14-r3` реалізувати вільне редагування/видалення наказів із простими підтвердженнями й цілісністю робочих даних. Резервна копія Drive для r2 ще не підтверджена.

## 10.14-r1 — безпечний друк наказів — 09.11.2026

**Фактично інтегровано:** PR #261, product `cc3ff5011298e2d287175ab39944012ba36a508d`; stable `v10.12-r10` **не змінювався**. Нова ревізія коду `10.14-r1` — integrated-only до окремого рішення про публікацію.

- При повторному друці наказу попередній файл PDF зберігається; створюється нова копія.
- Формування використовує наявний Taxo safe output із тимчасовим файлом, обробкою блокування/доступу та відмови.
- Після успіху відкривається штатний переглядач PDF Taxo, як у Бланках підтвердження діяльності; скасування/помилка не відкриває старий файл як новий.
- Логіку розділено на `src/taxo/order_pdf_workflow.py` і старі кнопки збережено; текст/макет PDF не переписували.
- PR-head: Windows #1340 SUCCESS; Win7 #323 SUCCESS; macOS #1248 SUCCESS; START #2345 SUCCESS, **1002 tests OK**.
- **Exact-main PASS:** Windows #1341, Win7 #324, macOS Intel/ARM #1249, START #2346; усі SUCCESS. START 1002 tests OK, ZIP перевірено.
- **Google Drive recovery-copy підтверджено:** `02_CURRENT_MAIN/Taxo_CURRENT_MAIN_v10.14-r1_2026-11-09_START.zip`, **1 708 502 байти**, Drive file `1BjwIIGIQVw8Ncekx0qojKQbA60mS5-RG`; SHA256 перевіреного GitHub START artifact `77fc9ab5aebe103dfb082e11ebc569d2d5d02a07c61ea2ec57c3e724c26bc65f`. Ручне приймання власником — **PENDING**.
- Наступна **кодова** ревізія `10.14-r2`; не починати без завершення r1 checkpoint/feedback.
- **Одна наступна дія:** ручне приймання 10.14-r1 через `START.bat`: створити наказ, надрукувати PDF, повторити формування, звірити дві окремі копії й переглянути PDF у Taxo. Після feedback вирішити наступне вузьке завдання для 10.14-r2. Stable не змінювати.
- Докладно: `docs/releases/RELEASE_NOTES_v10.14-r1.md`; рішення про друк: `docs/maintenance/RECOVERY_CHECKPOINT_2026-11-08_PRINT_WORKFLOW.md`.

## 10.13-r10 — видимий наказ і прямий друк — 08.11.2026

- Owner feedback після r9: помилки зникли, але готовий текст наказу та шлях до друку неочевидні.
- PR #258 merged → exact product `46ef1b995cfc42e8a3195d2f654ad0a9d5e07bb4`.
- Додано `order_preview_text()` та read-only **«Перегляд наказу»**: шапка, реквізити, тема, вступ, «НАКАЗУЮ», assignment rows, контроль, підписний блок.
- У реєстрі наказів є **«Переглянути / друк»**; double-click відкриває preview; у preview є **«Сформувати PDF / друк»**.
- Після створення наказу Taxo більше не ховає результат переходом на assignment tab: лишається на «Накази», виділяє створений запис і автоматично показує текст.
- Existing PDF generator не замінено; r10 робить його доступним із зрозумілого preview workflow.
- Новий regression перевіряє реальний текст наказу з кількома водіями та всі UI-входи.
- PR-head: Windows #1335 — **997 tests / OK**; Win7 #320 SUCCESS; macOS #1245 Intel/ARM SUCCESS.
- Exact-main: Windows #1336 — **997 tests / OK**; Win7 #321 SUCCESS; macOS #1246 Intel/ARM SUCCESS; START #2336 SUCCESS.
- Exact START: 1 699 549 bytes, SHA256 `9810df24b3a0ded29ec33ec8f804e18b29ef284853e47fe3763e22e994d2c0f3`.
- Google Drive recovery-copy: `Taxo_CURRENT_MAIN_v10.13-r10_2026-11-08_START.zip`, file `1F5-tTsEqlH6o8xdeSKdQcRBPbZ3k_iVs`; read-back PASS.
- Stable remains **v10.12-r10**. r10 integrated-only, owner manual-test candidate.
- Цикл 10.13 завершено по ревізіях; наступна code revision — **10.14-r1** після feedback.

## 10.13-r9 — виправлення після ручного тестування r8 — 08.11.2026

- Owner screenshots r8: raw SQLite duplicate error, crash `create_order_with_template(... order_series=...)`, нумерація непомітна у «Відповідальні», головне вікно не виходить на передній план.
- PR #256 merged → exact product `c0497c2679978f0936e1a36df3ad97c7244f8d12`.
- Legacy v1079 template wrapper тепер forwards `order_series`; створення наказу більше не падає на цьому параметрі.
- Duplicate assignment: single add/edit отримують human message; bulk add пропускає existing pairs і не валить нові.
- Реєстр наказів має пряму кнопку **«Нумерація наказів…»**; окремий видимий блок work/personnel next numbers пояснює продовження паперового журналу.
- Після повного старту root window одноразово deiconify/lift/topmost/focus і через 250 ms знімає topmost.
- Owner підтвердив fast-test policy: для функціонального приймання достатньо **START ZIP через START.bat**; Portable/installer — більші checkpoints/stable.
- PR-head: Windows #1332 — **993 tests / OK**; Win7 #318 — SUCCESS; macOS #1243 Intel/ARM — SUCCESS.
- Exact-main: Windows #1333 — **993 tests / OK**; Win7 #319 — SUCCESS; macOS #1244 Intel/ARM — SUCCESS; START #2335 — SUCCESS.
- Exact START: 1 691 957 bytes; SHA256 `83544cb6f0b5a1f34427051dfce11023f2861fd81fa0eb3d5051e95d2a3c201a`.
- Google Drive recovery-copy: `Taxo_CURRENT_MAIN_v10.13-r9_2026-11-08_START.zip`, file `1V1DNORZsku-LTl6UVqHlnfo5U5jFmJre`; read-back PASS.
- Stable remains **v10.12-r10**. r9 integrated-only, owner manual-test candidate. Next revision **10.13-r10** after feedback.

## 10.13-r8 — безпечне масове закріплення — 08.11.2026

- Після r7 self-audit виявлено: draft-helper допускав 1 водій→кілька ТЗ з одним validity window, але чинний approval invariant правильно блокує одночасне закріплення одного водія за різними ТЗ.
- PR #254 merged → exact product `78112c03db5406a2e4d9e4e4452226f6c9a82d0f`.
- r8 прибрав суперечливий режим ще до створення bulk pairs; UI теж більше його не показує як допустимий.
- Допустимі bulk modes: 1 ТЗ→кілька водіїв; equal N ТЗ↔N різних водіїв; одна пара.
- Behavioral regression проходить через реальний v10.9-r8 approval guard: допустимі схеми approve PASS; manual one-driver/many-vehicles conflict правильно rejected, order remains draft.
- Автонумерація r7 збережена без змін: work `1,2,3…`, personnel `1-К,2-К,3-К…`, configurable next number.
- PR-head: Windows #1328 — **987 tests / OK**; Win7 #314 — SUCCESS; macOS #1239 Intel/ARM — SUCCESS.
- Exact-main: Windows #1329 — **987 tests / OK**; Win7 #315 — SUCCESS; macOS #1240 Intel/ARM — SUCCESS; START #2333 — SUCCESS.
- Drive recovery-copy: `Taxo_CURRENT_MAIN_v10.13-r8_2026-11-08_START.zip`, 1 685 617 bytes, file `1rj63QCtxmw4laO1KOnoVlx2PJoNccb20`, SHA256 `19cc825561f367afaa84d75cbc621dbd4767aa8f7bf284bd1d60a1a5cc35b61f`.
- Windows Portable exact-main SHA256: `31f179abc8a6562a196d02168690d0f7888fec6c209592a1308129be650a7daa`.
- Stable remains **v10.12-r10**. r8 integrated-only and is the owner manual-test candidate. Next revision — **10.13-r9** only after feedback.

## 10.13-r7 — масові закріплення та автонумерація — 08.11.2026

- Owner feedback після r6: один наказ має охоплювати багато водіїв/ТЗ; накази потребують автонумерації, бажано окремо кадрові та робочі.
- PR #252 merged → exact product `4c90082aba0aa3f1c7f4636466ceaa08aa541ecf`.
- Додано bulk pairing у наказі про закріплення та «Додати багато…» у чернетці; single-pair сценарій збережено.
- Додано work/personnel numbering series, конфігурований next number, personnel suffix `-К`, legacy migration work-counter.
- Feature-loss gate двічі зловив старі UI contracts: legacy settings mocks без нових полів та точні labels r4; обидва виправлено без відмови від r7 функцій.
- PR-head: Windows #1320 — **981 tests / OK**; Win7 #306 — SUCCESS; macOS #1231 Intel/ARM — SUCCESS.
- Exact-main: Windows #1321 — **981 tests / OK**; Win7 #307 — SUCCESS; macOS #1232 Intel/ARM — SUCCESS; START #2331 — SUCCESS.
- Drive recovery-copy: `Taxo_CURRENT_MAIN_v10.13-r7_2026-11-08_START.zip`, 1 680 167 bytes, file `1lVmLFCqToh_9Bqhxrdd1e9Yuzz8Ol5r2`, SHA256 `09e0185d52dfbfd31c6745cf2afa31910be6a88645b18678eb95f683a8dbfea0`.
- Self-audit before owner delivery found semantic mismatch: helper permits 1 driver→many vehicles with same dates, but approval invariant correctly rejects one driver simultaneously on different vehicles. r7 is recovery-safe but **not the package to hand to owner**; next revision r8 must reject this mode at selection time and add approval regression.
- Stable remains **v10.12-r10**.

## 10.13-r6 — структуровані працівники й ТЗ у наказах — 08.11.2026

- Після r5 shared-selector foundation реалізовано другий етап Issue #246: **персистентні structured links** працівників/ТЗ до наказу з frozen snapshot реквізитів.
- PR #249 merged → exact product `a3f4e7e924f8d4c7389b28dc659c2f1e72e210da`.
- Additive schema: `operations_order_entities(order_id, entity_type, entity_id, role, snapshot_json, sequence_no, note, timestamps)`; існуючі накази/дані не переписуються.
- UI: окрема вкладка **«Учасники / ТЗ»**, mass-select, пошук за ПІБ/табельним №/ідентифікатором, держномером/VIN; роль і примітка для вибраної групи.
- Driver-specific order types використовують driver-only employee pool; vehicle-assignment order лишається на спеціалізованій моделі `vehicle_driver_assignments`.
- Frozen snapshot: зміна ПІБ/табельного №/RNOKPP або держномера/make-model/VIN у живій картці після додавання не переписує документний перелік.
- Privacy: RNOKPP доступний для ідентифікації/пошуку, але PDF автоматично друкує табельний №/Taxo ID, не повний RNOKPP; для ТЗ — VIN.
- Після введення наказу в дію структурований перелік immutable; inactive сутності не можна додати до нового наказу.
- Історія add/remove прив'язана до order_id, тому видалений зі чернетки рядок не зникає з історії наказу.
- PDF runtime layer `v1073_features.py` друкує окрему сторінку **«Структурований перелік працівників і транспортних засобів»** із frozen snapshot.
- r6 regression suite: +12 тестів; PR-head Windows #1312 — **972 tests / OK**; Win7 #298 — SUCCESS; macOS #1223 Intel/ARM — SUCCESS. Перший ARM job впав до checkout через зламаний manifest стандартного `actions/checkout`; конкретний failed job повторено без зміни коду — SUCCESS.
- Exact-main: Windows #1313 — **972 tests / OK**; Win7 #299 — SUCCESS; macOS #1224 Intel/ARM — SUCCESS; START #2329 — SUCCESS.
- Exact START artifact: 1 669 795 байт, SHA256 `6b362f065190b708f27c11cb1f8d08cd70fe57a9b2d5e72d0b2b247736392e36`.
- Google Drive recovery-copy: `02_CURRENT_MAIN/Taxo_CURRENT_MAIN_v10.13-r6_2026-11-08_START.zip`, Drive file `1MXbWM_ppcKBGhRRtPJtq8V1Y226_4YKK`; read-back підтверджений.
- Stable не змінювалась: **v10.12-r10**. r6 integrated-only. Наступна code revision — **10.13-r7** після ручного приймання.

## 10.13-r5 — спільний вибір працівників, водіїв і ТЗ — 08.11.2026

- Вимога власника: у багатьох наказах та інструктажах не переписувати людей/транспорт руками, а вибирати конкретні записи бази з однозначними реквізитами; зафіксовано Issue #246 і зв'язок з Issue #237.
- Від exact r4 checkpoint `f0521691...` створено r5; PR #247 merged → exact product `0b6e0b99dedcfcdbfe25df1460f483d197e623c9`.
- Додано спільний `entity_choices.py`; старі окремі employee/driver/vehicle selector-и в Operations переведено на один контракт.
- Працівник: stable Taxo ID, ПІБ, табельний №, посада, RNOKPP/registry ID для точного зіставлення. Повний RNOKPP не друкується автоматично; за відсутності табельного № UI показує лише маскований хвіст.
- Водії: driver-only фільтрація спільної employee-моделі; inactive не пропонуються для нового документа, historical режим їх не губить.
- ТЗ: stable Taxo ID, держномер, make/model, VIN, garage №; новий вибір показує VIN і підтримує пошук за ним.
- «Інструктажі та журнали» переведено на structured employee choice; підготовчий CSV містить ПІБ, табельний №, Код Taxo й надалі **не є журналом/підтвердженням проведення**.
- Choice records містять snapshot ідентифікаційних реквізитів як основу наступного кроку; персистентний historical snapshot для багатьох типів наказів ще не реалізований.
- Нові r5 regression checks: однакові ПІБ, табельний №/RNOKPP/registry ID, driver-only, VIN/plate, active/historical, CSV privacy, VERSION/START identity.
- PR-head: Windows #1308 — **960 tests / OK**; Win7 #294 — SUCCESS; macOS #1219 Intel/ARM — SUCCESS.
- Exact-main після merge: Windows #1309 — **960 tests / OK**; Win7 #295 — SUCCESS; macOS #1220 Intel/ARM — SUCCESS; START #2327 — SUCCESS.
- Exact START artifact: 1 656 837 байт, SHA256 `c4d3f8cdbfa1d6c911f74bddc6682f18dc71a55699896ffbc5142d14c1c37107`.
- Google Drive recovery-copy: `02_CURRENT_MAIN/Taxo_CURRENT_MAIN_v10.13-r5_2026-11-08_START.zip`, file `12xjT-MYyacorZVroEesvEicwR7Z17nPP`; read-back підтверджений.
- Stable не змінювалась: **v10.12-r10**. r5 integrated-only. Наступна code revision — **10.13-r6** після ручного приймання.

## 10.13-r4 — наказ про закріплення: водій і ТЗ з бази — 08.11.2026

- Після команди власника на вибір водіїв/транспорту виконано reconciliation: паралельна сесія вже інтегрувала PR #244; дублюючу кодову роботу не починали.
- Exact product commit: `67b4670fdb29a46d03f9d6462ae2bd19603a2a5c`; VERSION = 10.13-r4.
- `list_driver_choices()` відбирає фактичних водіїв через `employee_roles` і зв'язок `employees.driver_id → drivers`; механіки/диспетчери не потрапляють у новий список водіїв.
- У створенні наказу про закріплення є active ТЗ + active driver selectors і можливість одразу записати першу пару.
- Неповна пара блокується; порожня пара зберігає legacy draft workflow.
- Вкладка «Закріплення водіїв» також використовує driver-only choices для нових рядків; історичне редагування дозволяє старі записи.
- Exact-product checks: Windows #1305 — **953 tests / OK**; Win7 #291; macOS #1216 ARM64/Intel; START #2325 — SUCCESS.
- START artifact #13591576959, SHA256 `6fd45b64748df00506dcae1420d48db5959f847f1e884d3040b0f0eb6eea4555`.
- Drive recovery-copy: `02_CURRENT_MAIN/Taxo_CURRENT_MAIN_v10.13-r4_2026-11-07_START.zip`, file `1_861lkkVbBzhxiBlDbhKexG2jLcE6WAN`, 1 648 645 bytes, private readback PASS.
- Stable remains `v10.12-r10`; r4 integrated-only.
- Next code revision = **10.13-r5**, after owner manual acceptance.

## Exact-product closure 10.13-r3 — 07.11.2026

- PR #239 integration exact product SHA `a7b13a920302fb1dbfb441bf6ba097953cc3f71b`.
- Post-merge gates: Windows #42414412641 SUCCESS, Win7 #42414412482 SUCCESS, macOS #42414412631 ARM64/Intel SUCCESS, START #42414412635 SUCCESS.
- START artifact #13591181251, name `Taxo_v10_13_candidate_r3_START`, 584 files, 1 636 456 bytes, SHA256 `5ec905fa91289a369ccde51a2cc3bd6bbc3a5232371e0b0185274f8b1f3a66d2`.
- Drive recovery-copy підтверджено: `02_CURRENT_MAIN/Taxo_CURRENT_MAIN_v10.13-r3_2026-11-07_START.zip`, file `1F8R4-qUukZQr86iaBp2PWSuvGow43Gnn`.
- Stable `v10.12-r10` не змінено. 10.13-r3 integrated-only + START for manual owner acceptance, no separate release tag; next code revision 10.13-r4.

## 10.13-r3 — інструктажі БДР/ОП, перший паперовий підготовчий екран — 07.11.2026

- Звірено нормативні вимоги: БДР наказ №975 (види інструктажів, строки затверджує керівник, сезонні події), ОП НПАОП 0.00-4.12-05 (повторні інструктажі 3/6 міс залежно від робіт). Квартал не підміняє нормативний строк.
- Рішення власника: проведення й підпис на папері веде інженер; Taxo не займається підписанням.
- Планові документи: Issue #237, docs/planning/INSTRUCTION_JOURNALS_FOUNDATION_2026-11-07.md. PR #236 закрито через base drift; #238 — документаційна інтеграція після r3.
- PR #239: нова видима вкладка, валідований вибір БДР/ОП, виду, дати, теми, підстави, чинних працівників; допоміжний CSV без перезапису й фіктивних підписів. БД/схема/план-факт/stable не змінені.
- PR-head: Windows #42414118500 SUCCESS; Win7 #42414118532 SUCCESS; macOS #42414118493 (Intel/ARM) SUCCESS. Тести додано, старі маршрути наказів і СТОІР збережено.
- PR #239 merged → exact product SHA a7b13a920302fb1dbfb441bf6ba097953cc3f71b.
- Post-merge exact START/r3 recovery-copy ще окремо перевірити. Наступна кодова ревізія 10.13-r4.

## 10.13-r2 — Експлуатація / СТОІР presentation/usability — 07.11.2026

- Recovery виконано строго за START_HERE → HANDOFF_CURRENT → private profile/taxo → live GitHub → PROJECT_STATE; перед кодом перечитано методологію dev-strategy.
- Повторний UX-аудит r1: hidden double-click у «Стан автопарку», сирі STO/REPAIR/source_type/ISO dates, 7 order actions в один ряд, неочевидний старт нового наказу.
- PR #232; final PR head `1b3d846a99dcb2c275562421fb5baabe61504f7e`.
- Додано «Відкрити вибране ТЗ», human labels/dates, «Оформити новий наказ…», responsive action grids.
- Перший head `ea676a3...` замінив legacy «Каталог типів наказів»; historical live gate r7 правильно зупинив macOS CI. Product logic не ламалась. Старий маршрут відновлено, новий додано поруч.
- Фінальний PR-head: Windows #1287 — **941 tests / OK**; Win7 #278; macOS #1203 ARM64/Intel — SUCCESS.
- PR #232 merged → exact product commit `c6a2ad85b37019ab96fa32a0e597b625aea4815f`.
- Exact-product checks: Windows #1288 — **941 tests / OK**; Win7 #279; macOS #1204 ARM64/Intel; START #2321 — SUCCESS.
- START artifact ID `13589299601`, SHA256 `b8fccfebbb906ed86854ba47a21f77d6884de9232594e16238bdaff0245223f0`.
- Drive backup: `02_CURRENT_MAIN/Taxo_CURRENT_MAIN_v10.13-r2_2026-11-07_START.zip`; file `1f5z-jgnDwTEFSSexxoKA14G5mykUW1GV`; size 1 624 847 bytes; private readback PASS.
- Stable remains **v10.12-r10**; 10.13-r2 integrated-only.
- Next code revision: **10.13-r3**, only after owner manual acceptance of r2.

## Stable promotion — Taxo 10.12-r10 — 07.11.2026

- Owner command: оновити stable до 10.12; interpreted as completed line endpoint **10.12-r10**.
- Stable exact product source: `6d0f32bc45323d4085bb165b2ec050dae7b378ee`.
- Existing r10 gates reused: Windows #1269, Win7 #262, macOS #1187 ARM64/Intel, START #2315 — SUCCESS; PR-head Windows **931 tests / OK**; owner manual acceptance — без блокера.
- r10 had not previously been published, while main already contained 10.13-r1. To avoid moving main backward or releasing 10.13 by mistake, added guarded exact historical stable promoter.
- PR #229 merged with `[skip-publish]`: normal current publisher #18 correctly skipped; first historical promoter #42408835080 failed **before tag/release creation** on shell SIGPIPE/pipefail.
- PR #230 fixed only pipe handling; no release gate weakened.
- Historical stable promoter #42409237532 — **SUCCESS**.
- GitHub release `v10.12-r10`: prerelease=false, draft=false, **Latest**, exact tag target `6d0f32bc...`, 8 canonical assets.
- `.release/stable-current` = `10.12-r10`.
- Previous stable `v10.10-r5` remains rollback. Current main product 10.13-r1 remains integrated-only, not stable.
- Next code revision remains **10.13-r2**, after manual acceptance of 10.13-r1.

## 10.13-r1 — Експлуатація / СТОІР usability consolidation — 07.11.2026

- Recovery виконано за START_HERE → HANDOFF_CURRENT → private profile/taxo → live GitHub → PROJECT_STATE; Issue #61/#164/#175 звірені.
- Перед кодом повторно прочитано PRINCIPLES / METHODOLOGY / QUALITY_AND_RELEASES / CONTINUITY / AI_COLLABORATION / GOVERNANCE; застосовано новий mandatory Functional Loss Prevention rule.
- Підтверджено не косметичний, а структурний UX-розрив: Operations/STOIR були сусідніми системами; STOIR profile не мав UI; maintenance event не питав performer/notes; repair request закривався без result; orders UI не відповідав актуальній immutability-моделі.
- PR #227 створено від main `992de59bbb471f95740a46033873e4c38dc4d153`; фінальний PR head `f4ee7315eaef4237553055d480f0bdc7914e33d4`.
- СТОІР перетворено на workflow «стан автопарку → ТЗ → профіль ТО → факт ТО/ремонту → заявка → у роботу → закрити з результатом»; ОТК має прямий шлях до документів ТЗ.
- «Експлуатація → Документи» стала робочим столом із прямим STOIR-route; старі входи не видалені.
- Накази отримали старт «Що потрібно оформити?», чітке «Ввести в дію в Taxo» окремо від паперового підписання, history UI, early immutability guard і draft-only cancellation.
- Historical compatibility contract для групи «Операційні документи» збережено після окремої pre-CI звірки.
- PR-head gates: Windows #1274 — **936 tests / OK**; Win7 #265 — SUCCESS; macOS #1190 ARM64/Intel — SUCCESS.
- PR #227 merged → exact product commit `4ed9530b57a4e67fdca49c81da43602df074ebb0`.
- Exact-product gates: Windows #1275 — SUCCESS; Win7 #266 — SUCCESS; macOS #1191 ARM64/Intel — SUCCESS; START #2316 — SUCCESS.
- Exact-source START artifact #13588245649: 1 613 547 байт; SHA256 `11780cd318c419b52b8316e2c1fbb0c36d2b6877f738130250993dfac84eec38`.
- Google Drive recovery-copy: `02_CURRENT_MAIN/Taxo_CURRENT_MAIN_v10.13-r1_2026-11-07_START.zip`; Drive file `1XCfHkCdQUv8r0B0YyA3S2fCUsA126Z8F`.
- Stable лишається `v10.10-r5`; last published candidate — `v10.11-r10`; 10.13-r1 integrated-only.
- Наступний code revision — **10.13-r2**, але спочатку ручне приймання власником r1.

## 10.12-r10 — «План → факт» live reachability — 07.11.2026

- Recovery виконано строго: START_HERE → HANDOFF_CURRENT → private Taxo profile → live GitHub → PROJECT_STATE; Issue #61/#164/#175 звірені до змін.
- Preflight: main `4d1023c04a341379fa12549ede07292df977db27`, open PR = 0, `v10.12-r10`/r10 branch відсутні, stable `v10.10-r5`, published candidate `v10.11-r10`.
- PR #224 створено як один вузький Feature Loss slice від актуального main.
- Продуктову логіку «План → факт» не переписували; захист наявного факту лишається виправленням 10.11-r3.
- Додано live Tk regression на тимчасовій SQLite-БД: тест відкриває табель, щоденну вкладку, вибирає дві дати й натискає реальну кнопку «План → факт».
- Behavioral assertion: день без факту отримує план як факт; день із підтвердженим фактом лишається незмінним; planned_hours і notes не переписуються.
- Function registry позначає `timesheet.plan_to_fact` як runtime-smoke; після r10 усі 23 критичні routes мають runtime-smoke requirement.
- Фінальний PR head `8da128be181ea7b01a7d4927c4c5236a3966109a`: Windows #1268 — **931 tests / OK**; Win7 #261 — SUCCESS; macOS #1186 ARM64/Intel — SUCCESS.
- PR #224 merged → product main `6d0f32bc45323d4085bb165b2ec050dae7b378ee`.
- Post-merge exact-product checks: Windows #1269 — SUCCESS; Win7 #262 — SUCCESS; macOS #1187 ARM64/Intel — SUCCESS; START #2315 — SUCCESS.
- Google Drive recovery-copy підтверджена: `02_CURRENT_MAIN/Taxo_CURRENT_MAIN_v10.12-r10_2026-11-07_START.zip`, 1 598 952 байти; джерело — exact-product START #2315 artifact, SHA256 `395834c0c2247129d280fb08bff5cb7c27ac118cfc1d6ceae67092d413f0afa3`.
- Stable лишається `v10.10-r5`; останній published candidate — `v10.11-r10`; 10.12-r1…r10 integrated-only.
- Feature Loss reachability cycle 10.12-r1…r10 завершено. Наступний номер code revision — **10.13-r1**; великий UX cleanup автоматично не починати.

## CI maintenance — process-only — 07.11.2026

- Recovery виконано строго: START_HERE → HANDOFF → private Taxo profile → live GitHub → PROJECT_STATE.
- Старі draft PR #142/#152 використані лише як історична довідка; replacement створено чисто від main `387b909bdabfa5df1a4a08d859f2993632a05db5`.
- PR #220 інтегровано як `894fdbb235b2b91c2bb334b8fadfb99566671fc9`; `VERSION.txt` лишився 10.12-r9, `publish-current.yml` не змінено.
- Superseded-run cancellation підтверджено live: старі Windows #1262 / Win7 #258 скасовані після нового PR head; macOS попереднього head також перервано.
- Фінальний PR #220 head `0db456281f84f22d62e55b599b66abc35edc1be2`: Windows #1263, Win7 #259, macOS #1184 ARM64/Intel — SUCCESS.
- Branch rules окремо звірено: `main` і далі вимагає exact status `build-windows`.
- Docs-only smoke #221: тільки Windows #1264 — SUCCESS; heavy regression/packaging steps skipped; Win7/macOS не стартували; PR закрито без merge.
- Workflow-sensitive post-merge #220: Windows #1265, Win7 #260, macOS #1185, START #2314 — SUCCESS; publisher не стартував.
- Post-merge docs-only PR #222: тільки lightweight Windows #1266 — SUCCESS. Після merge commit `bc32daa1b63c20aa4398fa35262d32456b62088c` отримав 0 Actions runs — platform/START/publisher не запускались.
- Після повної перевірки PR #142 і #152 закриті як superseded.
- Наступна кодова ревізія — **10.12-r10**: окремий live gate «План → факт» з обережною перевіркою зміни фактичних даних. Великий UX cleanup не починати.
## 10.12-r9 — «Водії для звіту…» reachability — 07.11.2026

- Recovery виконано за START_HERE → HANDOFF → private Taxo profile → live GitHub → PROJECT_STATE.
- Із двох залишкових маршрутів Feature Loss Audit першим обрано «Водії для звіту…»: це report-only маршрут без зміни plan/fact або БД. «План → факт» залишено окремим наступним кодовим slice.
- PR #218 створено чисто від main `49d19e47fd53d6709bf94f81b2602983c065301f`.
- Додано live Tk gate: кнопка «Водії для звіту…» видима, відкриває selector, список водіїв формується, дія «Застосувати» доступна.
- Function registry тепер вимагає runtime-smoke для `drivers.report_selection`.
- Перший test-harness на head `a5800066` помилково шукав popup лише серед прямих children root; macOS ARM64 правильно зафіксував 1 test failure. Продуктовий код не змінювався; harness виправлено рекурсивним пошуком.
- Фінальний head `08a2ef6d1c80d94c5fa6b124d1ef7986272a1196`: Windows #42394538014 — **923 tests / OK**; Win7 #42394537977 — SUCCESS; macOS ARM64/Intel #42394537997 — SUCCESS.
- PR #218 merged → main `a445f01d1d1c00408ee3f064088de4ddc1637c86`.
- Stable лишається `v10.10-r5`; останній published candidate — `v10.11-r10`; 10.12-r1…r9 integrated-only.
- Під час виправлення test-harness фактично підтверджено зайві Actions: runs попереднього PR head продовжили виконання після нового commit, одночасно стартували нові runs.
- CI maintenance не змішано з r9. Наступний process-only етап: чистий актуальний CI PR від нового main; PR #142/#152 використовувати лише як довідку і після replacement закрити як superseded.
- Наступна кодова ревізія після CI maintenance — **10.12-r10**, вузький live gate для «План → факт».

## 10.12-r8 — головна навігація — 07.11.2026

- Після recovery завершено docs-checkpoint r7: PR #215 merged; під час перевірки виправлено застарілі next-version markers.
- Старий PR #211 закрито як superseded, бо був створений як r7 від старої бази.
- PR #216 створено чисто від актуального main як 10.12-r8.
- Додано live UI gate для «Тахограф», «Звіти», «Налаштування» і runtime-smoke markers у function registry.
- Перший test harness зависав у Tk event-loop; другий варіант завершувався, але Windows показав unmapped control. Обидві проблеми були лише в тесті й виправлені без зміни продуктового коду.
- Фінальний PR head `6b01f4068dd83a58f98b801186f363bce8601b20`: Windows #42362821426 — **920 tests / OK**; Win7 #42362821600 — SUCCESS; macOS ARM64/Intel #42362821506 — SUCCESS.
- PR #216 merged → main `30d53a2d62b7622e5ed6601aa951676aaf9697c7`.
- Stable лишається `v10.10-r5`; останній published candidate — `v10.11-r10`; 10.12-r1…r8 integrated-only.
- Наступна кодова ревізія — **10.12-r9**. Наступний вузький Feature Loss slice: «Водії для звіту…» + «План → факт» (або один із них окремо, якщо обсяг виявиться більшим).

## 10.12-r7 — Центр документів — 07.11.2026

- PR #214 інтегровано в main: `232d7b54fd8aea61883acece2063741ea477bb0c`.
- Додано живу перевірку, що Центр документів реально з'являється у «Експлуатації».
- Перевіряються 4 основні зовнішні дії та 4 внутрішні переходи; повторне відкриття не дублює вкладку.
- Перший PR #213 був повністю зелений, але після docs-checkpoint base main змінився; згідно з repository rules зміни перебазовано на актуальний main у PR #214 і перевірено повторно.
- Windows #42359978858 — **917 tests / OK**; Win7 #42359978957 — SUCCESS; macOS ARM64/Intel #42359978856 — SUCCESS.
- Stable лишається `v10.10-r5`; останній виданий candidate — `v10.11-r10`.
- 10.12-r1…r7 інтегровані, але ще не публікувались як prerelease.
- Наступна ревізія — **10.12-r8**; продовження після recovery у новому чаті.

## 10.12-r5 → r6 — завершення історично ламких маршрутів — 07.11.2026

- **10.12-r5 / PR #209:** додано живу перевірку прапорця перепланування персоналу на мінімальному розмірі вікна та всіх 9 дій шляхівок у вузькому layout. Windows #42355574911, Win7 #42355574884, macOS #42355574889 — SUCCESS.
- **10.12-r6 / PR #210:** додано живу перевірку всіх 8 основних дій усередині «Дані / Дія / документи…». Windows #42356061719, Win7 #42356061533, macOS #42356061548 — SUCCESS.
- Current main: `e1bdcd5b827b2da78093323ee7fcdc48e5ac5eb0`.
- Stable лишається `v10.10-r5`; останній виданий candidate — `v10.11-r10`.
- 10.12-r1…r6 інтегровані, але ще не опубліковані як prerelease.
- Наступна ревізія — **10.12-r7**; мета — завершити runtime-перевірку решти критичних маршрутів реєстру.

# WORKLOG — Taxo

## 09.11.2026 — 10.15-r1: реальна БД показала втрату пар під час створення наказу

- Власник передав копію робочої `driver_worktime.sqlite3`; перевірка виконувалась лише локально на копії.
- SQLite integrity — OK. Наказ №27 містить 12 закріплень; наступний №28 створився без жодного закріплення. Після створення №28 assignment-create записів немає.
- Це відкинуло версію про втрату лише в Preview/DOCX/PDF: для №28 пари не дійшли до БД.
- Старий create-flow читав `Listbox.curselection()` у момент натискання «Створити». r1 замінив цей крихкий стан на видимі staged pairs.
- На копії реальної БД: 12×12 вибір → staged pairs → selection штучно очищено → «Створити» → усі 12 пар збережені й видимі у Preview.
- Постійний regression `test_v10_15_r1.py` повторює сценарій і перевіряє справжні DOCX/PDF/JPG та reopen.
- PR #286 → exact main `825a1994984aec6b47ce08224f2969735ee27d47`.
- Exact-main START #2559, Windows #1418, Win7 #394, macOS #1319 — SUCCESS; Windows 1041 tests / OK.
- START artifact #13695956407, 1 766 785 bytes, SHA256 `143cd4a662f4596e727d75a998944e4f6c3f1cd66d113756e64b48fc6bc1d054`.
- Drive recovery-copy: `Taxo_CURRENT_MAIN_v10.15-r1_2026-11-09_START.zip`, ID `1EwYuyv7nATjfmnDCQcpQVU9U-XRy9xZl`.
- Stable лишається v10.14-r4. Наступна кодова ревізія — 10.15-r2 після ручного приймання r1.

## 10.12-r4 — вкладені UI-маршрути — 07.11.2026

- Продовжено Feature Loss hardening без зміни бізнес-логіки.
- PR #207 додав реальну перевірку видимості/відкриття «Експлуатації» та вкладеної «Відомість (додаток 1)».
- Реєстр критичних функцій тепер вимагає живий UI-smoke для вкладеної військово-транспортної відомості.
- PR-head Windows #42354870979 — **907 tests / OK**; Win7 #42354871043 — full CPython 3.8 SUCCESS; macOS #42354870938 — ARM64/Intel SUCCESS.
- PR #207 merged → main `816e386647575763074e9106b6f75ef431fadcb9`.
- Наступна ревізія — **10.12-r5**; пріоритет — історично ламкі layout-контроли: прапорець перепланування та 9 дій шляхівок.

## 10.12-r1 → r3 — Feature Loss Audit і захист досяжності функцій — 07.11.2026

- Власник повідомив, що прийнятий раніше «Простий місячний графік…» з вибором працівників зник із Personnel UI. Аналіз підтвердив: код, мультивибір і PDF/XLSX лишались, але UI-entry додавався крихким runtime-injector.
- **10.12-r1 / PR #202:** дія перенесена у штатний `Працівники → Планування`; injector лишено лише fallback.
- Проведено ретроспективний Feature Loss Audit від stable `v10.10-r5` до current line. Підтверджено історичний аналогічний інцидент 10.8-r1 із vehicle core actions; знайдено історично ламкі controls/layouts і dynamic routes.
- PR #203 додав `FEATURE_LOSS_AUDIT_2026-11-06.md` та `FUNCTION_REGISTRY_DRAFT.md`.
- Виявлено, що до цієї роботи майже весь UI regression suite був source/static; реальний `winfo_ismapped()` + callback smoke фактично існував тільки для vehicle core toolbar.
- **10.12-r2 / PR #204:** додано executable `src/taxo/function_registry.py` і cross-platform Tk reachability smoke. Під час розробки test harness окремо адаптовано до macOS Label navigation та Windows Tk mapping lifecycle; product logic не змінювалась.
- Фінальний r2 gate: Windows #42352276336 SUCCESS; Win7 #42352276288 SUCCESS (full CPython 3.8); macOS #42352276292 SUCCESS.
- Аудит знайшов cascade-risk у Personnel Data Center: historical buttons ховались до перевірки, що replacement route вдалося створити.
- **10.12-r3 / PR #205:** `Дані / Дія / документи…` став постійним Personnel action; legacy buttons ховаються тільки після гарантії replacement; missing-anchor залишає старі routes доступними.
- r3 runtime regression покриває permanent / compatibility fallback / missing-anchor. PR-head Windows #42352755797 — **903 tests / OK**; Win7 #42352755837 SUCCESS; macOS #42352755821 SUCCESS.
- PR #205 merged; current main = `28a84c9b44c7ac526acb09c6258e227d760cc762`.
- Stable лишається `v10.10-r5`; останній **виданий** candidate лишається `v10.11-r10`. 10.12-r1/r2/r3 не публікувались.
- Наступна кодова ревізія — **10.12-r4**. Наступний slice не змішувати з великим UX cleanup; пріоритет — подальший runtime reachability gate за Issue #164.


## 10.11-r9 — immutable GitHub Action pins та офіційний prerelease — 06.11.2026

- Окремий workflow supply-chain hardening slice за Issue #175 finding #11; runtime/business logic, UX #164, build naming і CI optimization #142/#152 не змішувались.
- 06.11.2026 звірено current official major refs GitHub: `actions/checkout@v4 → 11d5960a326750d5838078e36cf38b85af677262`; `actions/setup-python@v5 → a26af69be951a213d495a4c3e4e4022e16d87065`; `actions/upload-artifact@v4 → ea165f8d65b6e75b540449e92b4886f43607fa02`.
- П'ять active workflows переведені з рухомих `@v4/@v5` на ці immutable commit SHA з human-readable коментарем major line. Historical workflows не переписувались.
- Додано `tests/test_v10_11_r9.py`: 40-char SHA requirement, exact allowlist, заборона moving major refs, збереження maintenance comments.
- r8 exact-current regression переведений на historical anchor, щоб не блокувати наступні ревізії.
- PR #195 head `371f63d3b8955cc697cf612f1bca3f4c23b64467`: Windows #42285971115, Win7 #42285971130, macOS #42285971196 — SUCCESS; CI фактично виконував pinned checkout по SHA.
- PR #195 merged; exact issued source / exact-main = `8f97218927b3ba6bc14aca465de4a196e2b19ba2`.
- Exact-main SUCCESS: START #42286505119 — **885 tests / OK**; Windows #42286505164; Windows 7 #42286505171 (full CPython 3.8 regression); macOS ARM64/Intel #42286505215.
- Автоматичний publisher після merge PR #195 безпечно зупинився на immutable r8 overwrite guard; release не змінено.
- Release-trigger PR #196 merged; trigger main `14d6a615f06ebb23254c46ef291c34f0f9fcc795`.
- Publisher #42287707654 — **SUCCESS**. Опубліковано immutable prerelease `v10.11-r9`; tag target = `8f97218927b3ba6bc14aca465de4a196e2b19ba2`; 8 assets, усі r9. Stable/Latest лишається `v10.10-r5`.
- Google Drive підтверджено: `02_CURRENT_MAIN/Taxo_CURRENT_MAIN_v10.11-r9_2026-11-06_START.zip`, 1 542 152 байт.
- Наступна кодова ревізія — **10.11-r10**. Перед новим кодом повторно звірити Issue #175 та UX Issue #164; не починати великий cleanup автоматично.

## 10.11-r8 — централізоване build/release naming та офіційний prerelease — 06.11.2026

- Окремий release-engineering slice за Issue #175 finding #10; runtime/business logic, UX #164, supply-chain action pinning і CI optimization #142/#152 не змішувались.
- `src/taxo/release_naming.py` розширено canonical helpers для `TAXO_VERSION`, `TAXO_CANDIDATE_STEM`, `TAXO_CHECKSUM_STEM`, що читаються з `VERSION.txt`.
- Active Windows, Win7 і macOS workflows більше не містять revision-specific r7 package names; Portable/Setup/checksum назви формуються з canonical tokens.
- `packaging/installer/Taxo.iss` більше не має hardcoded revision defaults: `MyAppVersion`, `SourceBundle`, `OutputBase` обов'язково передає workflow.
- promotion-to-stable у `publish-current.yml` формує required 8-asset list із marker/version, а не з hardcoded `v10.10-r5`.
- Перший r8 CI виявив test-only exact-version lock у r7 regression; переведено на historical anchor. Другий прогін виявив PowerShell interpolation `$env:TAXO_CANDIDATE_STEM_Windows_x64`; виправлено на braced env-variable syntax. Runtime не змінювався.
- Фінальний PR #192 head `0ba61c0f397af9f4dbc2ceefb02101c68b61aec5`: Windows #42282648349, Win7 #42282648375, macOS #42282648592 — SUCCESS. Artifact ZIP вручну перевірені: файли мають саме r8 names.
- PR #192 merged; exact issued source / exact-main = `f3e846c50e75bdc59560d10916cec90a7587cdac`.
- Exact-main SUCCESS: START #42283491422 — **881 tests / OK**; Windows #42283491587; Windows 7 #42283491399; macOS ARM64/Intel #42283491541.
- Автоматичний publisher на merge PR #192 безпечно зупинився на immutable r7 overwrite guard; release не змінено.
- Release-trigger PR #193 merged; trigger main `cbe1e06552dc94ae78519072b3a2e57fb1ec25e3`.
- Publisher #42284631762 — **SUCCESS**. Опубліковано immutable prerelease `v10.11-r8`; tag target = `f3e846c50e75bdc59560d10916cec90a7587cdac`; 8 assets, усі r8. Stable/Latest лишається `v10.10-r5`.
- Google Drive підтверджено: `02_CURRENT_MAIN/Taxo_CURRENT_MAIN_v10.11-r8_2026-11-06_START.zip`, 1 538 476 байт.
- Наступна кодова ревізія — **10.11-r9**. Наступний окремий finding Issue #175 — workflow supply-chain hardening.

## 10.11-r7 — повний Win7 regression gate та офіційний prerelease — 06.11.2026

- Окремий CI hardening-slice за Issue #175; UX #164, supply-chain hardening і CI optimization #142/#152 не змішувались.
- До r7 Win7 workflow запускав лише `test_v10_11_r5` і `test_v10_11_r6`. У r7 він запускає весь `python -m unittest discover -s tests -v` на реальному CPython 3.8.10 **до** PyInstaller packaging.
- Перший повний Win7 прогін виявив 129 помилок через відсутність legacy root-layout. Додано `python tests/stage_legacy_layout.py` перед suite — той самий механізм, який уже використовують Windows/macOS.
- Після staging залишилися лише test-only несумісності Python 3.8: три історичні тести використовували `str.removeprefix()`, а r6-тест помилково фіксував r6 як вічно поточну версію. Контракти виправлено без зміни runtime.
- Додано `tests/test_v10_11_r7.py`, який фіксує порядок: compile → legacy staging → full suite → packaging і забороняє повернення до вузького r5/r6-only gate.
- PR #188 фінальний head `284f0694971ddb5cff33ee91b5756362b18a6faa`: Windows #42272564664, Win7 #42272564632, macOS #42272564625 — SUCCESS; Win7 повний Python 3.8 suite — SUCCESS.
- PR #188 merged; exact issued source / exact-main = `3f3b28366ce7d453a70f5a2573eb676c0b503d2c`.
- Exact-main SUCCESS: START #42273303324 — **876 tests / OK**; Windows #42273303147; Windows 7 #42273303116 (full CPython 3.8.10 regression before packaging); macOS ARM64/Intel #42273303128.
- Release-trigger PR #189 merged; trigger main `0192e9c083c4a92ca6c5b9ec8b2df0609fce9dd9`.
- Publisher #42274663207 — **SUCCESS**. Опубліковано immutable prerelease `v10.11-r7`; tag target = `3f3b28366ce7d453a70f5a2573eb676c0b503d2c`; 8 assets, усі r7. Stable/Latest лишається `v10.10-r5`.
- Google Drive підтверджено: `02_CURRENT_MAIN/Taxo_CURRENT_MAIN_v10.11-r7_2026-11-06_START.zip`, 1 534 531 байт.
- Наступна кодова ревізія — **10.11-r8**. Наступний окремий finding Issue #175 — build/release hardcoding cleanup.

## 10.11-r6 — atomic output, restore/backup hardening та офіційний prerelease — 06.11.2026

- Окремий hardening-slice за Issue #175; UX #164 і CI optimization #142/#152 не змішувались.
- `src/taxo/output_files.py::write_output_file()`: writer працює через sibling temp із тим самим suffix; успіх завершується `os.replace()`; при помилці temp прибирається, попередній правильний output не пошкоджується.
- `src/taxo/backup_migration.py::restore_database_from_file()`: подвійна помилка restore + safety rollback більше не ковтається; composite failure містить обидві помилки і шлях до safety backup; rollback після копіювання перевіряється валідатором.
- Backup UI та ADMIN_GUIDE прямо показують, що `Data/EmployeeDocuments` входить завжди; базове ім'я змінено з `Taxo_backup_db_...` на `Taxo_backup_core_with_employee_documents_...`.
- Додано `tests/test_v10_11_r6.py`; оновлено історичний backup-disclosure regression, що перевіряв старе формулювання.
- Перший PR CI виявив два застарілі contract-тести (START ще r5 і старий текст «лише БД»); обидва виправлено до merge.
- PR #185 merged; exact issued source / exact-main = `558158a9777b18a05a224136fec4deeef55b5950`.
- Exact-main SUCCESS: START #42268068367 (**872 tests / OK**); Windows #42268068515; Windows 7 #42268068378; macOS ARM64/Intel #42268068403.
- Release-trigger PR #186 merged; trigger main `7a0eb9fa47bdea341854959376b473b214d00475`.
- Publisher #42269285656 — **SUCCESS**. Опубліковано immutable prerelease `v10.11-r6`; tag target = `558158a9777b18a05a224136fec4deeef55b5950`; 8 assets, усі r6. Stable/Latest лишається `v10.10-r5`.
- Google Drive підтверджено: `02_CURRENT_MAIN/Taxo_CURRENT_MAIN_v10.11-r6_2026-11-06_START.zip`, 1 531 200 байт.
- Наступна кодова ревізія — **10.11-r7**. Наступний рекомендований окремий slice з Issue #175 — Win7 загальний regression gate.

## 10.11-r5 — dependency security, Win7 mitigation та офіційний prerelease — 06.11.2026

- Окремий security/dependency slice за Issue #175; UX #164 і CI optimization #142/#152 не змішувались.
- Основна Windows/macOS лінія: Pillow `11.3.0 → 13.0.0`; pypdf `6.19.0 → 6.21.4`.
- Win7 / CPython 3.8.10 лишено на сумісних `Pillow 10.4.0` та `pypdf 5.9.0`. Для pypdf 5.9 Taxo додає runtime preflight page-tree budget перед flattening: entry budget 2 000 000, max nodes/depth та cycle guard.
- `attestation_render.py` більше не обходить захищений reader; PDF stamping теж використовує security preflight.
- Додано `tests/test_v10_11_r5.py`; Win7 workflow запускає цей security regression на CPython 3.8.10 до packaging.
- PR-head `76bd192359b30f3ae631c5a5fc2ff840dce059a1`: START #42229760772 — **867 tests / OK**; Windows #42229820841, Win7 #42229820773, macOS #42229820779 — SUCCESS. Win7 security-smoke — SUCCESS.
- PR #182 merged; exact issued source / exact-main = `f2614caf60380c4898c1d042bd6c8d402edc38da`.
- Exact-main SUCCESS: START #42230454712; Windows #42230454659; Windows 7 #42230454846 (incl. r5 security regression); macOS ARM64/Intel #42230454687.
- Release-trigger PR #183 merged; trigger main `fae431708a66664b238b37bf979aa84481c33898`.
- Publisher #42231569758 — **SUCCESS**. Опубліковано immutable prerelease `v10.11-r5`; tag target = `f2614caf60380c4898c1d042bd6c8d402edc38da`; 8 assets, усі r5.
- Google Drive підтверджено: `02_CURRENT_MAIN/Taxo_CURRENT_MAIN_v10.11-r5_2026-11-06_START.zip`, 1 525 891 байт.
- Наступна кодова ревізія — **10.11-r6**. Наступний рекомендований окремий slice з Issue #175 — output/restore/backup disclosure hardening.


## 10.11-r4 — захист історії тахографа та офіційний prerelease — 06.11.2026

- Продовження стабілізації за повним code-review Issue #175: окремим slice взято ризик каскадного видалення `control_protocols` через видалення вихідного `discs`.
- Робоча гілка `work/v10.11-r4-tachograph-history`; PR #179.
- У `src/taxo/tachograph.py` додано DB-level trigger `trg_tachograph_control_protocol_history`, який блокує видалення тахокарти, якщо для неї існує збережений контрольний протокол.
- UI-видалення використовує окрему перевірку та пояснює користувачу, чому історичний запис захищений. Чернеткова тахокарта без протоколу видаляється як раніше.
- Додано `tests/test_v10_11_r4.py`: helper guard, direct SQL DELETE guard, збереження snapshot, штатне видалення unprotected disc, наявність trigger після init. Повний PR-head START: **862 tests / OK**.
- PR-head `ac9e61626777487874f657731ba84d6744dac989`: START #42222773677, Windows #42222825203, Win7 #42222825057, macOS #42222825065 — SUCCESS.
- PR #179 merged; exact issued source / exact-main = `c4e701585d5ba5e06401002842f235ed3c363816`.
- Exact-main SUCCESS: START #42223328213; Windows #42223328267; Windows 7 #42223328554; macOS ARM64/Intel #42223328239.
- Release-trigger PR #180 merged; trigger main `51b17bc51986aa7cdf19092f538ad089e540e6c9`.
- Publisher #42224658087 — **SUCCESS**. Опубліковано immutable prerelease `v10.11-r4`; tag target = `c4e701585d5ba5e06401002842f235ed3c363816`; 8 assets, усі з r4-іменами. Stable `v10.10-r5` без змін.
- Google Drive підтверджено: `02_CURRENT_MAIN/Taxo_CURRENT_MAIN_v10.11-r4_2026-11-06_START.zip`, 1 519 882 байт. Зайвий повторний дубль видалено, у папці залишено одну підтверджену копію.
- Наступна кодова ревізія — **10.11-r5**. Наступний рекомендований окремий slice з Issue #175 — dependency/security; UX #164 і CI #142/#152 не змішувати.


## 10.11-r3 — захист plan/fact, атомарне перепланування та офіційний prerelease — 06.11.2026

- Повний read-only code-review зафіксовано в Issue #175. Найкритичніші знайдені дефекти: дія «План → факт» могла переписати існуючий факт; detailed personnel planner міг видалити старий план, не записати новий і закомітити стан.
- Робоча гілка `work/v10.11-r3-correctness`; PR #176. «План → факт» тепер працює лише для днів без факту, вимагає явного підтвердження й не переписує інші ручні поля.
- Детальна заміна `employee_shifts` переведена на SAVEPOINT: delete+insert атомарні; при DB/constraint error старий план відновлюється, batch rollback, користувач бачить помилку.
- Додано `tests/test_v10_11_r3.py`: 4 поведінкові regression tests. Перший CI виявив лише старий source-string contract; логіку не відкочували, сумісність збережено нейтральним коментарем.
- PR-head `e80fe0499c775b9e46625519847e7becfceadbd1`: START #42219058157 — 858 tests / OK; Windows #42219065224, Win7 #42219065321, macOS #42219065277 — SUCCESS.
- PR #176 squash-merged; exact issued source / exact-main = `a82a3dc6f7ce63a62d7318c7f423b17599360797`.
- Повторний exact-main CI: START #42219595152, Windows #42219595132, Windows 7 #42219595055, macOS ARM64/Intel #42219595074 — **SUCCESS**.
- Release-trigger PR #177 змінював лише checkpoint-коментар publisher. Required `build-windows` спочатку заблокував merge, після SUCCESS #42220118059 PR злитий без обходу ruleset; trigger main `0b2173ccc3f0942c2a364ddd95626f87e9ff2a2a`.
- Publisher #42220584720 — **SUCCESS**. Опубліковано immutable prerelease `v10.11-r3`; tag target = `a82a3dc6f7ce63a62d7318c7f423b17599360797`; 8 assets, усі з r3-іменами. Stable `v10.10-r5` без змін.
- Google Drive підтверджено: `02_CURRENT_MAIN/Taxo_CURRENT_MAIN_v10.11-r3_2026-11-06_START.zip`, 1 514 730 байт.
- Issue #175 залишається відкритим: наступні окремі slices — захист історії тахографічних протоколів, dependency/security, output/restore/backup hardening та інше. Наступна кодова ревізія — **10.11-r4**.


## 10.11-r2 — офіційний prerelease, build-name incident і завершення checkpoint — 05.11.2026

- Функціональний PR #169 злитий у main `defbc33245e6fc984eb1a280f7e9c1ab8f05ccbd`: змістовні імена простого графіка працівників; колонка «Роль» прибрана лише з PDF; XLSX/БД/plan-fact незмінні.
- Перший exact-main функціонального стану пройшов START/Windows/Win7/macOS, але publisher #42084574084 **відмовився створювати release**: build artifacts ще містили hardcoded `candidate_r1` у внутрішніх іменах файлів.
- Окремий build-only PR #171 виправив активні `packaging/installer/Taxo.iss`, Windows, Win7 і macOS workflows. Код функціоналу не змінювався.
- Після #171 exact issued source = `68d7459b28e4ae68d97b6dd43cc92ead695a80bb`.
- Exact-main SUCCESS: START #42085643768; Windows #42085643914; Windows 7 #42085644022; macOS ARM64/Intel #42085643987. Логи підтвердили `candidate_r2` та відсутність активних `candidate_r1`.
- Release-trigger PR #172 merged; publisher #42086984364 — **SUCCESS**.
- GitHub prerelease `v10.11-r2` опублікований з 8 assets; tag target = `68d7459b28e4ae68d97b6dd43cc92ead695a80bb`; stable `v10.10-r5` без змін.
- Google Drive: підтверджено `02_CURRENT_MAIN/Taxo_CURRENT_MAIN_v10.11-r2_2026-11-05_START.zip`.
- Виданий r2 immutable. Наступна кодова ревізія — **10.11-r3**; подальший UX — Issue #164.

## 10.11-r2 — простий графік працівників: назва PDF і друк — 05.11.2026

- Старт від `main` `03df7bffeb1d46e3f51d9788f070292a0cec44df`; гілка `fix/v10.11-r2-personnel-report-20261105`.
- Реалізовано назву `Простий_графік_роботи_YYYY-MM_<вибірка>.pdf/.xlsx`; один працівник — прізвище/ім'я, група — прізвища + короткий стабільний код, повна вибірка — `усі-працівники`.
- Лише в PDF простого графіка прибрано колонку «Роль»; Excel її зберігає. Ролі в БД, кадрова картка, plan/fact, графік водіїв та історія не змінюються.
- Додано `tests/test_v10_11_r2.py`: 30/31 день, довгі ПІБ, одна/кілька/всі вибірки, різні групи, PDF landscape A4, збереження ролі в XLSX.
- Candidate identity синхронізовано на `10.11-r2`; stable `v10.10-r5` і prerelease `v10.11-r1` незмінні.
- Статус: **PUBLISHED PRERELEASE**; ручне приймання r2 триває, наступні зміни — 10.11-r3.

**Оновлено:** 06.11.2026  
**Repository:** `RomanZavadaM/Taxo`

## CURRENT

## 10.11-r1 — immutable candidate prerelease та відгук власника — 05.11.2026

- PR #165 (handoff/state/worklog/guide), #166 (release notes/index) та #167 (штатний publish trigger) злиті в `main`; останній release trigger main `e1eea5e3e1b4714bb1c9d0c73cb895de6a591d49`.
- Exact verified source `89a93c0ddf95dfa120260f71ae98c8b772178a56`; CI START #42062350021, Windows #42062350458, Win7 #42062350396, macOS #42062350456 — SUCCESS.
- Workflow публікації #42063810115 — SUCCESS; GitHub prerelease [v10.11-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.11-r1) з 8 artifacts і SHA256; тег незмінний. Stable залишається v10.10-r5.
- Зауваження власника щодо експортованого `Графік_працівників_2026_11.pdf` (неоднозначна назва) і зайвої колонки «Роль» у цьому друкованому PDF записано до Issue #164. **Виправлення лише в 10.11-r2**, не в уже виданому кандидатові r1.
- Робочих БД, employee-shifts, ролей, шляхівок, бланків і документів не змінювали.
- Наступна дія: завершити користувацьке тестування r1, наступним окремим кодовим кроком 10.11-r2 виправити назви вибіркового PDF та друковану колонку без змін plan/fact.

## 10.11-r1 — UX та імена файлів — 05.11.2026

- 5 скриншотів від власника показали перевантажений інтерфейс і хаос із назвами звітів, Issue #164.
- PR #163: 5 кнопок експорту місячного водійського графіка → один вибір документа та «Переглянути»/«Зберегти…», коротка інструкція.
- Стандарт назви: тип, YYYY-MM, коло осіб; один водій — прізвище та ім'я, група — перші два прізвища, кількість інших і короткий код набору.
- Додано `tests/test_v10_11_r1.py`; виправлено історичні тести версій і викликів друку для переходу 10.10-r10 → 10.11-r1.
- PR #163 merged: `0954018073f41df00a1c11291d92cf24d2d28456`. Pre-merge та exact-main Windows, Windows7, macOS ARM64/Intel, START — SUCCESS.
- Windows Portable та Setup завантажено власнику для користувацького приймання; SHA256 та цілісність ZIP перевірено.
- Google Drive current-main r1 START snapshot підтверджений у `02_CURRENT_MAIN`.
- Stable `v10.10-r5` без змін. Наступна ревізія `10.11-r2`; решта робіт Issue #164.

## 10.10-r9 — узгодження графіка водіїв — 05.11.2026

- Скріншоти власника виявили розбіжності між водійським табелем та новим графіком/PDF r8 (02.11, 14–16.11) та crash `adjusted() takes 5 positional arguments but 6 were given`.
- Створено робочу гілку `fix/r9-driver-schedule-consistency` та PR #160; виправлено визначення linked driver, читання worklog для клітинок водійського графіка і wrapper коригування відсутностей.
- Новий тест `tests/test_v10_10_r9.py`; версія та пакетування оновлені до r9.
- Початкові PR workflow впали лише через старий hardcoded r8 version guard; після узгодження workflow PR CI: Windows, Windows 7, macOS ARM64/Intel SUCCESS.
- PR #160 merged squash у main `66882a2164bea1a72a30ec1db74d36d1613d0c68`.
- Exact-main r9 SUCCESS: START #42041201788, Windows #42041201831, Windows 7 #42041202075, macOS #42041201978. Windows Portable/Installer отримано та звірено SHA256.
- Stable v10.10-r5 збережено. Жодної робочої БД чи сканів не читали й не переписували.
- Раніше записані подвійні employee_shifts не видаляємо автоматично; діагностика на копії — окрема робота.
- Next revision: 10.10-r10. CI optimization #152 не змішувати.

## 10.10-r8 — простий місячний графік — 05.11.2026

- PR r8 інтегровано в `main`; exact-main START, Windows, Windows 7, macOS ARM64 та Intel підтверджені успішно.
- Stable не змінено: користувацький stable залишається `v10.10-r5`.
- Наступна кодова ревізія після завершення r8 checkpoint — `10.10-r9`.

- Додано місячне планування для явно вибраних працівників.
- Простий план пишеться у чинний employee_shifts лише для безпечної однозначної неводійської ролі.
- Driver-only працівники не дублюються: їхній план читається з графіка водіїв.
- Факт/відсутності/конфлікти не перезаписуються.
- Employee-facing PDF/XLSX завжди будується з явного selected employee set; internal_notes не входять у такий export.
- Окремим тестом перевіряється, що в персональний Excel не потрапляють інші працівники.


## 10.10-r7 — документи працівників — 05.11.2026

- Вимоги до документів винесені на рівень працівник + тип документа.
- Обов'язковість і контроль строку незалежні.
- Архівування окремої копії не скасовує вимогу.
- Локальні файли документів копіюються у Data/EmployeeDocuments; існуючі зовнішні файли можна зібрати окремою безпечною операцією.
- EmployeeDocuments завжди входить до full workspace backup.
- Наступний slice: r8 простий місячний графік та відокремлені внутрішні/рольові/особисті представлення.


## 10.10-r6 — Працівники 2.0 / дані та реєстри — 05.11.2026

- Власник доручив привести до ладу роботу з даними працівників: Дія/державні відомості, масові операції, документи та простий графік.
- Перший окремий slice r6: єдиний центр даних + масове застосування останнього імпорту.
- Старі методи/сховища не видаляються; новий центр є оболонкою над чинною моделлю.
- Ідентифікаційні поля РНОКПП та registry-person-id виключені з масового перезапису.
- Перед масовою зміною викликається резервна копія основної БД.
- Далі після r6: r7 документи/обов'язковість/workspace backup; r8 простий місячний графік з role/personal views.


## R5 STABLE — 05.11.2026

- `v10.10-r5` опубліковано повним комплектом із 8 release assets.
- Власник раніше перевірив виправлення запуску на Apple Silicon Mac mini.
- Повний CI на PR і на main — SUCCESS для Windows, Windows 7, macOS ARM64/Intel та START.
- `v10.10-r4` superseded через підтверджену проблему запуску на macOS; tag/release не змінюється.
- `v10.10-r5` стає Stable / Latest.
- Наступна кодова ревізія: `10.10-r6`.
- Наступна робота: повернутися до CI optimization; PR #152 спершу звірити/перенести на актуальний r5 main.


## R5 MAIN CHECKPOINT — 05.11.2026

- PR #151 інтегровано в `main`; main SHA `44ff2854d85ef71cd2647f90568c73c2ba56c6f9`.
- Повний main CI: Windows, Windows 7, macOS ARM64 + Intel, START — SUCCESS.
- Випуск `v10.10-r5` формується тільки з цих перевірених main-артефактів.
- Наступна дія: publish r5 → stable/Latest → документація.


## MACOS STARTUP FIX → 10.10-r5 — 05.11.2026

- Stable `v10.10-r4` має підтверджену проблему запуску на macOS.
- PR #151 містить виправлення навігації «Працівники» для macOS.
- 04.11.2026 власник перевірив виправлену Apple Silicon збірку: запуск з Finder, головне вікно, підключення бази й розділ «Працівники» працюють.
- Попередня перевірка правки на Windows / Windows 7 / macOS — успішна.
- 05.11.2026 власник доручив перенести правку в основну версію.
- Видану r4 не перевикористовуємо: офіційна ревізія правки — **10.10-r5**.
- PR #152 з оптимізацією перевірок лишається окремою роботою.
- Далі: повна перевірка r5 → інтеграція #151 → випуск r5 → заміна r4 як stable/Latest.


**Stable release:** **Taxo 10.10-r5 / `v10.10-r5`** — виправлена macOS-версія; Windows 10/11, Windows 7, macOS Intel/ARM, START і SHA256 опубліковані
**Previous stable / rollback:** **v10.9-r10**; older rollback — `v10.3`
**Next code revision:** **10.10-r10**
**Recovery:** `HANDOFF_CURRENT.md` — короткий актуальний стан; Issue #61 — довга історія

Повний аудит: [`docs/maintenance/AUDIT_FULL_2026-10-05.md`](docs/maintenance/AUDIT_FULL_2026-10-05.md).

## CONTINUITY ADOPTION — 03.11.2026

- Прийнято dev-strategy v2 continuity для Taxo.
- Додано `HANDOFF_CURRENT.md` як першу recovery-точку після `START_HERE.md`.
- Створено private Taxo-profile у `RomanZavadaM/dev-strategy`, branch `profile/taxo`.
- Новий recovery-порядок: START → HANDOFF → private profile → live GitHub.
- WORKLOG лишається технічною хронологією і більше не повинен бути першим великим документом для нового чату.
- Після критичних змін HANDOFF оновлюється одразу.
- Наступний етап після інтеграції: незалежний review Taxo-профілю самим проєктом/іншим виконавцем із feedback у dev-strategy.

## SESSION CLOSE — 03.11.2026

- PR #149 `docs: record response to dev-strategy audit` перевірено і злитий у `main`.
- Merge SHA: `417b2ed5dd4e8d64f52cddb32ee8648194a2e8f2`.
- Windows, Windows 7 і macOS checks для PR #149 — success.
- Факт підтверджено: docs-only PR досі запускає всі три важкі platform builds.
- Рішення за аудитом записані в `docs/maintenance/DEV_STRATEGY_AUDIT_RESPONSE_2026-11-03.md`.
- Stable лишається `v10.10-r4`; код продукту і VERSION у цьому етапі не змінювались.
- Завтра: окремий CI-slice для docs-only, від актуального `main`, без автоматичного merge старого PR #142.

## DEV-STRATEGY AUDIT RESPONSE — 03.11.2026

Незалежний read-only аудит `dev-strategy` розглянуто.

Прийнято:
- split quick recovery / full preflight;
- виправлення меж read-only аналізу Taxo;
- окремий CI optimization slice для docs-only;
- окремий build/release security audit;
- окрема перевірка технічної незмінності releases;
- незалежний continuity recovery trial.

Не робити:
- не міняти stable лише заради методології;
- не застосовувати рекомендації автоматично;
- не змішувати CI/security/release hardening із функціональними змінами.

Деталі: `docs/maintenance/DEV_STRATEGY_AUDIT_RESPONSE_2026-11-03.md`.

## DOING

- **10.10-r4 завершено і прийнято як stable.** Виправлено версію у всіх вікнах, повернено Windows 7 Setup, усі платформні збірки успішні. PR #144 злитий; `v10.10-r4` опублікований; власник 03.11.2026 дав рішення випустити його як stable.
- Додано один універсальний механізм публікації замість окремого publish-файлу під кожну ревізію. Наступний кодовий крок — `10.10-r5`.

## ЦІЛІ НА МАЙБУТНЄ — недопрацювання станом на 05.10.2026

Порядок — орієнтовний; кожен пункт стартує лише за рішенням власника.

1. **Глибока перевірка бізнес-логіки stable 10.9-r10** — головне незроблене завдання 05.10. Лише читання коду, без змін і без локальних запусків: plan/fact, бланки підтвердження й фактичні межі, шляхівки та номери, табель і П-5, контроль праці/відпочинку, 60-денний реєстр, СТОІР, накази. Результат — перелік логічних помилок з місцями в коді.
2. **Експлуатаційне спостереження stable 10.10-r4.** Слідкувати за реальною роботою після переходу зі старої stable; окремо лишається ручна перевірка PDF на Windows 7 (PDFium у CI не перевіряється).
3. **Посібники користувача** (`docs/guides/*`, `DATA_MODEL_AND_STORAGE.md`) написані для 9.0–10.4 і не описують 10.5–10.9: СТОІР, накази й групи наказів, захист шляхівок і номерів, контроль праці/відпочинку 10.9, реєстр документів працівників, звірку з Дія, військовий облік, склад резервної копії, контроль сумісності схеми. Оновлювати після перевірки реального інтерфейсу (таблиця — `docs/README.md`, «Стан посібників»).
4. **Повне видалення працівника з бази** (рішення власника, варіант «б»; планувалось як 10.10-r4):
   - окрема явна дія; наявний механізм «Завершити роль водія» не змінюється;
   - попередження з переліком усього, що буде видалено (таблиці/документи з кількістю, включно з виданими шляхівками, наказами, бланками, тахографічними дисками, файлами), і явне підтвердження;
   - перед видаленням — копія основної й тахографічної БД в окрему теку `Backups/EmployeeDeletion/…` (поза ротацією 30 копій `backup_database`); файли не знищуються, а переносяться туди ж;
   - карта зв'язків (25+ таблиць, дві БД) і правила: шляхівки видаляються першими — тригери 10.9-r2 не обходяться; номери лишаються в `waybill_number_history`; спільні документи (накази з кількома особами, налаштування відповідальних) не видаляються — прибирається лише посилання; таблиці з `RESTRICT` (`vehicle_driver_assignments`, `military_statement_approvals`) — явна обробка; зв'язки без FK (`attestation_audit`, `operations_change_log`, `discs`/`control_protocols`) — явно;
   - одна транзакція: або все, або нічого.
5. **Виправлення з лінії 10.10 уже увійшли в stable 10.10-r4:** правильна версія, попередження «лише БД», відсутність PyMuPDF та повернений Win7 Setup.
6. **PyMuPDF:** stable 10.9-r10 і історичні releases v8.64…v10.9-r9 містять PyMuPDF (AGPL-3.0). Лінія 10.10 — без нього. Рішення щодо вже опублікованих пакетів — за власником (бажано з юристом).
7. **Правило СТОІР:** чи закриває/скидає ТО-2 цикл ТО-1 — рішення власника.
8. **Технічний борг (аудит A2/A3):** 55 шарів успадкування `App`, 184 підміни функцій `core`, `main.py` ~16.4 тис. рядків; 99 `except Exception: pass`; ~350 тестів перевіряють лише текст коду, а не поведінку. Поступово, доменами, з поведінковими тестами.
9. **CI:** версії й імена пакетів захардкоджені в workflow — кожна ревізія потребує ручної правки YAML; винести в `VERSION.txt`.
10. **Гілки:** 43 не злиті гілки з комітами поза `main` — переглянути з власником (злиті 164 вже видалено; список SHA в Issue #61).
11. **Публікація stable:** stable-пакети 10.9-r10 мають імена `candidate_r10` (оригінальні перевірені збірки). Для майбутніх stable — домовитись про схему імен до збирання кандидата.

## УРОКИ СЕСІЇ 05.10.2026

- **Stable = версія, яку власник перевірив на реальних даних**, з її оригінальними пакетами. Не робити нових ревізій «перед stable» і не перезбирати stable.
- **Нічого не запускати на машині власника без його згоди** — перевірка лише в CI (інцидент із робочою БД).
- Нові функції — лише після закриття поточної задачі власника; спершу уточнити, що саме мається на увазі.

## DECISIONS — власник, 05.10.2026

1. **Stable:** `v10.10-r4` — рішення власника 03.11.2026. Попередня stable / rollback — `v10.9-r10`; `v10.3` лишається давнішим rollback.
2. **Мовні пакети:** лише документація; інтерфейс програми — українською.
3. **Гілки:** видалити гілки, повністю злиті в `main`; теги й releases не чіпати.
4. **Повна резервна копія за замовчуванням:** лише БД, з явним попередженням.
5. **PyMuPDF** заборонений назавжди (`PROJECT_RULES.md` §17); 10.10-r1 — без нього.
6. **Повне видалення працівника:** варіант «б» — видаляти все з попередженням-переліком і підтвердженням; резервна копія перед видаленням.
7. **Локальні запуски:** без згоди власника тести/програму на його машині не запускати; перевірка — лише CI.

## BLOCKED

- Правило СТОІР ТО-2 → ТО-1 — відкрите рішення власника; Stable не блокує.
- Історичні releases v8.64–v10.9-r9 містять PyMuPDF — рішення власника (бажано з юристом); Stable не блокує.

## DONE — 03.11.2026

- **Stable `v10.10-r4`** — виправлена версія в усіх вікнах, Windows 7 Setup + Portable, Windows 10/11 Setup + Portable, macOS ARM/Intel, START, SHA256; прийнято власником як stable.
- **Універсальна публікація** — один активний механізм замість окремих publish-файлів для кожної ревізії.

## DONE — 05.10.2026

- **Stable `v10.9-r10`** (Latest) — оригінальні перевірені CI-збірки 02.10 (Windows x64 Setup/Portable, Windows 7 Portable, macOS arm64/x86_64, START, SHA-256); тег на `5e179eab`.
- **Документація під stable** — PR #140 → main `17bc2040`: README (uk + 6 мов), індекси, статус, release notes, PROJECT_STATE, WORKLOG; виняток §17; перегляд посібників.
- **Тестова лінія 10.10 (prerelease):** r1 без PyMuPDF (PR #136), r2 CI hardening + ізоляція тестів (PR #137), r3 правильна версія + попередження «лише БД» (PR #138); r1 і r3 власник перевірив на робочій машині («працює»).
- **Аудит 05.10.2026** — PR #135; правило §17 (ліцензії залежностей, заборона PyMuPDF).
- **Репозиторій:** 72 одноразові workflow → `docs/history/workflows/`; видалено 164 злиті гілки.
- PR #139 (stable 10.10 з перезбиранням) — закрито без інтеграції.

## INCIDENT 05.10.2026

Локальний прогін регресії на машині власника записав тестові записи в робочу БД (`main.py` читає робоче сховище з `%APPDATA%\Taxo\workspace.json` при імпорті). Власник виправляє БД сам. Наслідок: ізоляція тестів у 10.10-r2 і правило «лише CI».


## 10.11-r10 — UX звіту табеля персоналу — 06.11.2026

- PR #198 злитий у `main`: `15a04d0a383cc74a0ce8c1bd5e374d3948127a7a`.
- У «Табелі робочого часу всіх працівників» PDF/Excel зведено до одного вибору формату + «Зберегти…».
- Загальна назва файла: `Табель_робочого_часу_YYYY-MM_усі-працівники.*`.
- Plan/fact, БД і розрахунки не змінювалися.
- PR-head CI після виправлення: Windows #42289176738, Win7 #42289176886, macOS #42289176734 — SUCCESS; обидві macOS архітектури зелені; Win7 full regression PASS.
- Pre-release docs checkpoint додає release notes і стає exact source для повторної main-перевірки перед immutable prerelease.
- Stable залишається `v10.10-r5`.


## 10.11-r10 — офіційний immutable prerelease — 06.11.2026

- PR #198: вузький UX slice у загальному табелі персоналу; selector PDF/Excel + одна дія «Зберегти…»; однозначне ім'я файла.
- Після першого CI падіння виправлено три точні причини: START identity r10, два історичні UX-contract тести та помилково зачеплений filename окремого balance-звіту.
- Повторний PR-head CI: Windows #42289176738 — SUCCESS; Win7 #42289176886 — SUCCESS; macOS #42289176734 — SUCCESS (ARM64 + Intel); regression — 888 tests.
- PR #198 merged: `15a04d0a383cc74a0ce8c1bd5e374d3948127a7a`.
- PR #199 додав release notes + WORKLOG; exact issued source = `b239bb0dda6a49878f5f06a0edd791710b62df9b`.
- Release-trigger PR #200 merged; trigger main = `500a1ee559a02e39bb1b8e5874688749fd84aaa4`.
- Publisher exact-source guard вимагає successful START + Windows + Win7 + macOS саме для issued SHA до створення release; `v10.11-r10` створено і tag target перевірено як `b239bb0dda6a49878f5f06a0edd791710b62df9b`.
- Publisher формує канонічний комплект 8 assets; stable marker лишився `10.10-r5`.
- Google Drive r10 START recovery-copy ще не створена; остання підтверджена recovery-copy — r9.
- За правилом версій після r10 наступна кодова ревізія — **10.12-r1**.


## 09.11.2026 — 10.15-r2: типові накази та інструктажі БДР/ОП

- Власник попросив наповнити модуль наказів/інструктажів реальними редагованими заготовками, з окремим акцентом на автобуси та зимову експлуатацію.
- Додано 17 програм інструктажів БДР/ОП і 11 заготовок наказів.
- «Інструктажі та журнали»: вибір типової заготовки, редагування повного тексту програми, збереження теми/програми/підстави/працівників у підготовчому CSV.
- «Накази»: вибір кількох готових текстів; заготовка змінює тему/вступ/пункти тільки після явної кнопки «Вставити заготовку».
- Нормативна межа: Taxo не підміняє паперовий журнал, фактичні підписи чи затверджену підприємством програму; квартал — лише робочий календар.
- Перший macOS live regression знайшов реальний UI-дефект: кнопка збереження інструктажу виходила за доступну висоту малого вікна. Компонування виправлено до merge; повторні Windows/Win7/macOS тести пройшли.
- PR #288 merged; exact main `a5c09ffefde06074dd5339386e8d7fef75581211`.
- Exact-main: START #2560, Windows #1424, Win7 #399, macOS #1324 — SUCCESS; Windows 1049 tests / OK.
- START: artifact #13699543226, 1 788 528 bytes, SHA256 `8a03ca6b3e2be245559bbdb0e1333348ef6738e66c6f810d3c93ea39bfe784aa`; ZIP 634 entries, no nested ZIP.
- Google Drive: `02_CURRENT_MAIN/Taxo_CURRENT_MAIN_v10.15-r2_2026-11-09_START.zip`, ID `1rmpW1SFVnzmvaMFWLfLBNrlEMnzWWgpB`.
- Stable лишається v10.14-r4. Manual acceptance r2 pending. Next code revision: 10.15-r3.

### Нові рішення власника для наступної розробки

- Створено Issue #289: єдиний каталог готових документів, сортування за датою/напрямом/типом та добровільне прикріплення сканів/фото паперових оригіналів. Скан не є обов'язковим і не означає автоматично «підписано».
- Створено Issue #290: припинити неконтрольоване зростання Python-монолітів. Поточний `main.py` ~848 КБ, `personnel_v91.py` ~194 КБ, `operations_orders_ui.py` ~84 КБ. Нові домени — окремими модулями; існуючі — дробити поступово, без big-bang rewrite.
- Issue #237 лишається відкритим: r2 дав тексти, але повний календар/строки/пропуски/історія програм — окремий наступний slice.


## 11.11.2026 — recovery checkpoint після 10.15-r10

- За рішенням власника уточнено критерій перебудови: скорочення `main.py` не є метою; Taxo має рости, але домени слід будувати в окремих зрозумілих модулях і оформлювати код так, щоб його могла нормально читати людина.
- Незлита структурна лінія доведена до 10.15-r10, draft PR #325, exact head `05cb7341146f46e2a2233b6966b85ed670b0b8f7`. Реєстр працівників і картку працівника винесено в `employee_registry_ui.py` із сумісними App-adapters.
- Після виправлення технічної помилки переносу й перенаправлення 7 старих source-location regression tests усі вимоги залишилися активними. Exact r10: Windows 42996976591 SUCCESS, 1097 tests; Win7 compatibility 42996977191 SUCCESS, 1097 tests; macOS 42996976642 Intel + ARM SUCCESS, 1097 tests кожна. Windows START preflight та incomplete-package guard SUCCESS.
- Окремий START artifact r10 не створено; ручні тестові архіви під час перебудови дозволено групувати більшими етапами. Не видавати START preflight за готовий архів.
- r7/r8/r9/r10 не merged і не stable. Stable лишається v10.15-r4; r5 — робоча rollback/reference точка. Наступна кодова ревізія — 10.16-r1.
- `HANDOFF_CURRENT.md` та `PROJECT_STATE.md` оновлено, бо попередній PROJECT_STATE помилково вказував r6 як наступну ревізію.


## 11.11.2026 — 10.16-r1: поділ центру наказів за відповідальностями

- На гілці `work/v10.16-r1-operations-center-modules` (draft PR #327) налаштування відповідальних/місця/нумерації винесено в `operations_settings_ui.py`, каталог типів наказів — у `order_type_catalog_ui.py`.
- Мета — не зменшення рядків, а запобігання другому моноліту. `operations_orders_ui.py` лишився координатором + реєстром наказів; нові модулі оформлено читабельно.
- Кодовий head `81fd6740bed0e1fe32a2503d45c924a5c8f98ac7`: Windows 42999564972 SUCCESS, 1103 tests; Win7 compatibility 42999565006 SUCCESS, 1103 tests; macOS 42999564999 Intel + ARM SUCCESS, 1103 tests. Після синхронізації форматування PROJECT_STATE поточний head PR #327 — `5971bd57c00d919c70247f7fb55298c9fe263add`; код не змінено, повторні regression-перевірки Windows/Win7 compatibility/macOS Intel+ARM також SUCCESS.
- Під час regression виявлено 4 старі source-location тести; їх перенаправлено без послаблення вимог. Також повернуто випадково втрачений історичний anchor Taxo 10.3 у PROJECT_STATE через docs PR #328.
- r1 не merged/stable. Stable v10.15-r4, r5 rollback/reference. Наступна кодова ревізія — 10.16-r2.


## 11.11.2026 — 10.16-r2: окремий реєстр наказів

- Від exact verified r1 створено `work/v10.16-r2-order-register`, draft PR #331; recovery docs синхронізовано перед кодовою зміною.
- Реєстр наказів (список, фільтр, дії, історія, preview/друк, зв'язок із закріпленнями та учасниками) винесено в `order_register_ui.py`. Через `OrderRegisterController` coordinator отримує лише чотири потрібні дії. `operations_orders_ui.py` тепер лише збирає спеціалізовані модулі й оформлений читабельніше.
- Перший regression знайшов реальну runtime-помилку: після перейменування відповідальної змінної один виклик editor лишив `operations_resp_var`; створення наказу падало з NameError й каскадом ламало живі тести закріплень. Виправлено; source-location tests перенаправлено на новий модуль без послаблення вимог.
- Exact final head `baf785b95bc32403e9b7a7a888dfc7b23766d1dc`: Windows 43002030779 SUCCESS, 1108 tests; Win7 compatibility 43002030767 SUCCESS, 1108 tests; macOS 43002030758 Intel + ARM SUCCESS, 1108 tests кожна. Windows START preflight та incomplete-package guard SUCCESS.
- Artifacts: Windows 13847301165; Win7 compatibility 13846587755; macOS ARM64 13847340326; macOS x86_64 13845959220.
- r2 не merged/stable. Stable v10.15-r4; r5 rollback/reference. Наступна кодова ревізія — 10.16-r3.


## 11.11.2026 — 10.16-r3: окремий реєстр і картка водія

- Від exact verified r2 створено `work/v10.16-r3-driver-registry-ui`, draft PR #333; recovery docs синхронізовано перед кодовою зміною.
- У `driver_registry_ui.py` винесено реєстр водіїв, картку, створення/редагування, завершення/виправлення ролі та базове завантаження. Табельні й атестаційні списки водіїв навмисно лишено поза модулем як окремі відповідальності.
- Стару стислу картку розгорнуто в читабельні секції та явні залежності. `main.py` приблизно 15857 → 15558 рядків лише як наслідок поділу; новий модуль близько 821 рядка.
- Перший regression знайшов 2 source-location checks (driver_form/build_drivers у main.App); їх перенаправлено на новий модуль без послаблення правил завершення ролі й `driver_end_date`.
- Exact final head `2caaafb390bb9040ec7c65b4ca5dbb7292d81a94`: Windows 43004222187 SUCCESS, 1114 tests; Win7 compatibility 43004222283 SUCCESS, 1114 tests; macOS 43004222630 Intel + ARM SUCCESS, 1114 tests кожна. Windows START preflight та incomplete-package guard SUCCESS.
- Artifacts: Windows 13847841763; Win7 compatibility 13846489953; macOS ARM64 13846744008; macOS x86_64 13847228709.
- r3 не merged/stable. Stable v10.15-r4; r5 rollback/reference. Наступна кодова ревізія — 10.16-r4.

## 11.11.2026 — 10.16-r4: окремий UI документів транспортних засобів

- Від exact verified r3 `2caaafb390bb9040ec7c65b4ca5dbb7292d81a94` створено `work/v10.16-r4-vehicle-documents-ui`, draft PR #335.
- CRUD-вікно документів ТЗ і загальний контроль документів винесено в `vehicle_documents_ui.py`. `vehicle_documents.py` лишив схему, статуси, строки дії, report data/export, копіювання файлів і сумісні точки входу; `vehicle_registry_ui.py` явно підключає UI-модуль.
- Мета — модульність і читабельність, не зменшення рядків. DB schema, backup/restore, формати робочих даних і правила документів не змінювались.
- Перший START regression виявив 24 історичні прив'язки: 19 version allowlists не знали r4, 5 source-location checks шукали UI у старому файлі. Тести перенаправлено/розширено без послаблення поведінкових вимог.
- Exact final head `a3509473ec3d884ec18bbbceb07fa78dd24ad3b3`: START/source 43015674097 SUCCESS, 1119 tests; Windows 43015867380 SUCCESS, 1119 tests; Win7 compatibility 43015867350 SUCCESS, 1119 tests на Python 3.8; macOS 43015867478 Intel + ARM SUCCESS, 1119 tests кожна. Windows START preflight та incomplete-package guard SUCCESS.
- Artifacts: START 13852362721; Windows 13852962058; Win7 compatibility 13851949739; macOS x86_64 13853106845; macOS ARM64 13852288612.
- Через docs-only divergence основного cumulative PR платформні PR-only workflows перевірено через тимчасовий validation PR #336 до exact r3; PR #336 закрито без merge після SUCCESS.
- r4 не merged/stable. Stable лишається v10.15-r4; r5 — rollback/reference. Наступна кодова ревізія — 10.16-r5.

## 11.11.2026 — 10.16-r5: документна межа інструктажів і детермінований каталог

- Від exact verified r4 `a3509473ec3d884ec18bbbceb07fa78dd24ad3b3` створено `work/v10.16-r5-safety-instruction-documents`, draft PR #338.
- У `safety_instruction_document_service.py` винесено документну операцію інструктажу: побудова існуючого editable DOCX, збереження через існуючий `paper_document_store` і відкриття через існуючий cross-platform handler. `safety_instructions_ui.py` лишився UI збору/редагування даних і делегує цю операцію сервісу.
- Це поділ відповідальності, а не скорочення коду. Формат DOCX, каталог `Data/PaperDocuments`, схема БД, backup/restore та правило «підготовлений документ не означає проведення чи підписання» не змінені.
- Перший macOS ARM64 regression виявив історичний live-test, прив'язаний до фізичного місця `safety_instructions_ui.document_store`. Тест перенаправлено на `instruction_documents.open_briefing_document`; реальне створення DOCX і перевірка файла в каталозі залишилися активними.
- Наступний Win7/Python 3.8 regression виявив реальний дефект: два швидко створені документи могли мати однаковий `created_at`, тому stable reverse-sort іноді ставив старіший append першим. `paper_document_store.list_documents()` отримав детермінований tie-breaker за append-позицією; додано окремий regression на однакові timestamps.
- Exact final head `8fa5687012abd6731327bbd65af8df572e017fa4`: Windows 43021465684 SUCCESS, 1125 tests; Win7 compatibility 43021465639 SUCCESS, 1125 tests на Python 3.8; macOS 43021467222 Intel + ARM SUCCESS, 1125 tests кожна. Windows START preflight та incomplete-package guard SUCCESS.
- Artifacts: Windows 13855272500 `Taxo-current-Windows-x64`; regression log 13854499080; Win7 13854479547 `Taxo-current-Windows7-x64`; Win7 build log 13855491714; macOS x86_64 13854264580; macOS ARM64 13855755743.
- Через docs-only divergence cumulative PR платформний CI запущено через validation base `validation/v10.16-r5-base-r4` і PR #339. Після повного SUCCESS PR #339 закрито **без merge**.
- 10.16-r5 не merged і не stable. `main` лишається 10.15-r5; stable — v10.15-r4; 10.15-r5 — rollback/reference. Наступна кодова ревізія — **10.16-r6**.

## 11.11.2026 — 10.16-r6: документна межа стажування

- Від exact verified r5 `8fa5687012abd6731327bbd65af8df572e017fa4` створено `work/v10.16-r6-driver-internship-documents`, draft PR #341.
- У `driver_internship_document_service.py` винесено документну операцію стажування/контрольної поїздки: побудова існуючого editable DOCX, збереження через існуючий `paper_document_store` і відкриття через існуючий cross-platform handler. `driver_internship_ui.py` лишився Tk-формою збору й перевірки даних та делегує документну операцію сервісу.
- Це поділ відповідальності, а не скорочення коду. Формат DOCX, каталог `Data/PaperDocuments`, схема БД, backup/restore та правило «підготовлений документ не означає фактично проведене стажування, підпис чи допуск» не змінені.
- Історичний live-test стажування лишив реальне створення DOCX і перевірку файла в тестовому каталозі, але open-file patch перенаправлено з фізичного `driver_internship_ui.document_store` на новий сервіс.
- Перший START push run `43024216657` виявив одну packaging-прогалину: новий сервіс не був внесений до package guard `START.bat`. Guard додано; бізнес-поведінка не змінювалася.
- Exact final head `21c11679892d47c61118517fe96dc5a3548267f8`: START/source 43024413444 SUCCESS, 1129 tests; Windows 43024422301 SUCCESS, 1129 tests; Win7 compatibility 43024422268 SUCCESS, 1129 tests на Python 3.8; macOS 43024422266 Intel + ARM SUCCESS, 1129 tests кожна. Windows START preflight та incomplete-package guard SUCCESS.
- Artifacts: START 13857285030 `Taxo_v10_16_candidate_r6_START`; Windows 13857145797; regression log 13857155379; Win7 13855789085; Win7 build log 13856487531; macOS x86_64 13857315862; macOS ARM64 13856552190.
- Через docs-only divergence cumulative PR платформний CI перевірено через validation base `validation/v10.16-r6-base-r5` і PR #342. Після повного SUCCESS PR #342 закрито **без merge**.
- Recovery evidence: PR #341 comment 6796510877; Issue #61 comment 6796511722.
- 10.16-r6 не merged і не stable. `main` лишається 10.15-r5; stable — v10.15-r4; 10.15-r5 — rollback/reference. Наступна кодова ревізія — **10.16-r7**.

## 11.11.2026 — визнання 10.15-r5 стабільною версією

- Власник уточнив, що вже прийнята робоча 10.15-r5 мала бути stable. Підтверджено існуючий release з 8 assets і SHA256 та незмінним source SHA `0a5420cb9285ae5a8fc085c2689303d3e070ffbb`.
- Docs/marker PR #346 інтегровано в `main` як `5425175b87c4f7c027bf99a97e23b79e648e97fb`. `.release/stable-current` = `10.15-r5`; release notes більше не називають r5 тестовою.
- Publish workflow 43037738240 — SUCCESS. GitHub API `releases/latest` та `releases/tags/v10.15-r5` підтвердили `Taxo 10.15-r5 — Stable`, prerelease=false, Latest=v10.15-r5. Тег та старі assets не переписувались.
- Для наступних 10.16 власник визначив тестові portable-only випуски (Windows/Win7/macOS Intel/ARM, START/source, SHA256), без публікації інсталяторів. Не інтегрувати код 10.16 у main без окремого рішення.

## 11.11.2026 — 10.16-r7: транзакційне збереження наказів і portable-only prerelease

- Від exact r6 `21c11679892d47c61118517fe96dc5a3548267f8` створено `work/v10.16-r7-order-editor-persistence`, draft PR #344; кодовий exact head `b0d848b86b8344d1064024ca1d3a3f7186adc27c`.
- Додано `order_editor_persistence.py`. Сервіс створює й редагує накази та перевіряє повний запис вибраних пар водій–ТЗ. Tk-редактор зберігає підготовку пар, повідомлення й транзакцію: commit тільки після перевірки, rollback при помилці. Існуючі API, структура БД, шаблони наказів і резервування не змінені.
- Нові regression на масові пари, неповний запис, редагування та створення загального наказу. Exact-head CI: Windows 43036224116 — SUCCESS 1135; Win7 compatibility 43036224099 — SUCCESS 1135 на Python 3.8; macOS Intel/ARM 43036224219 — SUCCESS 1135 на кожній архітектурі.
- START workflow 43036142029 двічі провалився при встановленні `python3-tk` через тимчасову DNS-помилку `azure.archive.ubuntu.com` / `security.ubuntu.com`; source/test stage не виконався, тому не називати цей workflow SUCCESS.
- Окремий release workflow `release/v10.16-r7-portable` перевірив exact code SHA, 3 зелені платформні workflow, сам створив START ZIP із exact SHA, перевірив його склад/чистоту й ZIP integrity. Перший запуск 43038310336 зупинився до публікації на SIGPIPE в release-shell; виправлено тільки isolated release workflow. Другий 43038435601 — SUCCESS.
- Опубліковано immutable [v10.16-r7](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.16-r7) як prerelease, tag `b0d848b86b8344d1064024ca1d3a3f7186adc27c`, рівно 6 assets: Windows x64 portable, Windows 7 x64 portable, macOS x86_64 portable, macOS arm64 portable, START/source ZIP, SHA256. **Без інсталяторів**. Перевірено: GitHub Latest лишається `v10.15-r5`.
- Тимчасовий validation PR #345 закрито без merge. Draft PR #344 залишається незлитим; main код і stable 10.15-r5 не змінені.
- Наступна нова кодова ревізія — **10.16-r8**.

## 11.11.2026 — 10.16-r8: окремий assignment-UI редактора наказу і portable-only prerelease

- На старті сесії live GitHub виявив, що переданий recovery-контекст відставав: після r5 уже були завершені r6 та r7. За правилом невикористання виданих ревізій роботу продовжено не повторним r6, а **10.16-r8** від exact verified r7 `b0d848b86b8344d1064024ca1d3a3f7186adc27c`.
- Створено `work/v10.16-r8-order-editor-assignments`, draft PR #349. У `order_editor_assignments_ui.py` винесено блок вибору/підготовки пар водій–ТЗ, відображення існуючих закріплень і переходу до менеджера. `order_editor_ui.py` лишився координатором форми; `order_editor_persistence.py` лишився місцем збереження. Схема БД, backup/restore, формати документів і правила парування не змінені.
- Збережено live-test hooks критичного bulk-сценарію. Додано r8 regression на делегування assignment-UI, збереження підготовлених пар після втрати виділення/фокусу та підтвердження порожнього наказу. Верхню частину координатора редактора розформатовано для читабельності без зміни логіки.
- Перший platform CI на проміжному head `b3f6aaa9019c010f104eb96fec0dd572ce88d444` завершив 1139 тестів з одним failure: історичний `test_v10_14_r4` не допускав r8 у version allowlist. Gate розширено без послаблення тесту; final exact head — `115df1c48f96e1e98d6ee3ae40e4ef48f34dacc6`.
- Final exact-head CI: Windows 43042553534 SUCCESS, 1139/1139, START preflight та incomplete-package guard SUCCESS; Win7 compatibility 43042553636 SUCCESS, 1139/1139 на Python 3.8; macOS 43042553516 — Intel і ARM SUCCESS, 1139/1139 кожна. Temporary validation PR #350 закрито без merge.
- START/source workflow 43042538213 **двічі** не дійшов до тестів через однаковий DNS GitHub runner-а під час apt (`Temporary failure resolving azure.archive.ubuntu.com / archive.ubuntu.com / security.ubuntu.com`, exit 100). Це infra incident, не помилка коду; цей workflow не приймався як доказ продукту.
- Ізольований release workflow 43043571230 — SUCCESS: перевірив exact source SHA та три зелені platform runs, завантажив тільки portable artifacts, сам створив і перевірив START ZIP, заборонив installer-файли та перевірив stable/latest.
- Опубліковано immutable [v10.16-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.16-r8) як prerelease, tag `115df1c48f96e1e98d6ee3ae40e4ef48f34dacc6`, рівно 6 assets: Windows x64 portable, Windows 7 x64 portable, macOS x86_64 portable, macOS arm64 portable, START/source ZIP і SHA256. **Інсталяторів у релізі нема; Latest лишається v10.15-r5.**
- Draft PR #349 не merged/stable. Наступна кодова ревізія — **10.16-r9**.


## 11.11.2026 — власник затвердив stable v10.16-r8 та повний комплект інсталяторів

- Рішення власника: видану тестову r8 перевести в Stable/Latest; додати інсталятори Windows x64 та Win7 x64, залишити portable Windows/Win7/macOS Intel/ARM, START/source, повний SHA256. R9 до релізу не включати; стару stable 10.15-r5 зберегти.
- Integrate PR #352 (exact r8 source `115df1c48f96e1e98d6ee3ae40e4ef48f34dacc6` + збережені recovery docs main) merged `890d9734a1de54020267ed0a08f789785508b803`. PR Windows run 43073483675 SUCCESS, Win7 compatibility 43073483820 SUCCESS, macOS Intel/ARM 43073483665 SUCCESS.
- Release promotion workflow 43077555581 спочатку зупинився на SIGPIPE `exit 141` у `git show | grep -Fq`; gate виправлено, failure не приховано. Повторний run [43077702929](https://github.com/RomanZavadaM/Taxo/actions/runs/43077702929) — **SUCCESS**, перевірив exact source/tag, оригінальні 6 assets і контрольні суми; витягнув Setup_Windows_x64.exe і Setup_Windows7_x64.exe з перевірених exact-r8 CI artifacts; оновив повний SHA256, перевів release у Stable/Latest; фінально завантажив усі 8 assets і перевірив SHA256.
- Release [v10.16-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.16-r8) — Stable/Latest, exact tag як і був. Реліз 10.15-r5 залишився незмінною rollback.
- Зауваження власника до типових документів: бібліотека повинна бути **своя редагована для кожного користувача**, підтримувати створення власних шаблонів; шаблон не є фінальним документом. Заповнювати конкретними датами, ПІБ, транспортом та іншими реквізитами з робочих даних; не вигадувати зайві положення для простих наказів про закріплення. Історичні накази власника (до 20 років) можуть використовуватися для аналізу за умови приватності. Детальна карта: `docs/planning/ORDER_TEMPLATE_LIBRARY_PLAN_2026-11-11.md`.

## 17.11.2026 — 10.20-r7 завершено та опубліковано

- Після обриву попереднього чату виконано live GitHub reconciliation; повторної реалізації або повторної публікації r7 не робилось.
- Product PR #471 merged як `48ef40c77aa43da4140a390dbc14cc3ef3483b47`.
- Release-notes PR #475 дав exact issued source `172cc44d863c60e63d89f45dcc11d31fa575db46`.
- r7 додає явне відкриття вибраного паперового скана тільки після свіжої перевірки цілісності. Якщо користувач закрив вікно під час фонової перевірки, результат ігнорується і файл не відкривається.
- Скан не означає «підписано»; КЕП, автоматичний статус підпису, міграція старих документів і нові бізнес-статуси не додавались.
- Exact-source checks: START `43918902181` — SUCCESS, **1408/1408**; Windows `43918902255` — SUCCESS; Win7 `43918902260` — SUCCESS; macOS Intel/ARM `43918902511` — SUCCESS; Defender/integrity PASS.
- Trigger PR #476 merged `3239e6dd87a44a7210ea7ae1f6d3d0deeffaf5c2`; publisher `44054730816` — SUCCESS.
- [v10.20-r7](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.20-r7) — Test prerelease, exact target `172cc44d863c60e63d89f45dcc11d31fa575db46`, рівно 6 assets: 4 Portable, START, SHA256.
- Stable/Latest лишається [v10.20-r5](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.20-r5), 8 assets.
- Issue #61 вже містить аварійний підсумок r7 після збою доставки.
- На момент recovery **10.20-r8 не розпочата**: відповідної гілки, PR або коду немає. Наступний крок — після цього docs checkpoint вибрати один обмежений r8 slice з чинного плану DocumentVault/сканів.

## 17.11.2026 — 10.20-r8: безпечне прибирання помилкового скана з історією

- Після повного recovery r7 створено `work/v10.20-r8-paper-scan-removal-history` від `77aca7f68823ec86a139223cc6e46246dc79e18f`; Product PR #478 merged як `05e3132003f21054e63707ec231b017bba9ec7b1`.
- r8 додає явне **«Прибрати»** для вибраного скана після підтвердження. Скан зникає з активного списку, але immutable-файл фізично не стирається.
- Дія записується в окрему перевірювану історію; **«Історія…»** показує прибрані скани. Збережені байти лишаються під SHA-256/integrity контролем і входять у чинний повний backup/restore.
- Прибирання/історія не змінюють бізнес-статус документа і не означають «підписано». КЕП/e-signature validation, auto signed status, physical purge та migration старих документів не додавались.
- Перший exact head `88b430e82dbd34b98e9fb8377fc6df9f8ac22d2d` виявив **один** legacy static regression із r7: тест вимагав зберегти точну форму керування кнопкою «Відкрити». Сумісну форму повернуто без зміни поведінки r8.
- Final product head `5591f01459c17277cf486b04047c2dfe1babd5b6`: START `44059242234`, Windows `44059242262`, Win7 `44059242222`, macOS `44059242233` — SUCCESS; **1414/1414**; Defender/integrity PASS.
- Release-notes PR #479 merged як exact issued source `5c8513af9ee6d919d5812ebc39ee9769a83b1c44`.
- Exact release-source CI: START `44061025151` — **1414/1414**; Windows `44061025064`; Win7 `44061025223`; macOS Intel/ARM `44061025032` — SUCCESS; Defender/integrity PASS.
- Trigger PR #480 semantic marker залишив `10.20-r5`; merged `6aa04d1229f18b9ac67409b2af34d5868353f5ec`. Publisher `44065537111` — SUCCESS.
- [v10.20-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.20-r8) — Test prerelease, exact target `5c8513af9ee6d919d5812ebc39ee9769a83b1c44`, рівно 6 assets: 4 Portable, START, SHA256.
- GitHub Latest/Stable лишається [v10.20-r5](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.20-r5), 8 assets.
- **10.20-r9 не розпочата.** Наступний slice визначати лише після fresh live verification; r8/tag/release не перевикористовувати.


## 20.11.2026 — 10.23-r3 інтегровано без публікації

- Live recovery виявив, що HANDOFF відставав: існував готовий PR #567 `feature/10.23-r3-documents-workspace`, хоча PROJECT_STATE ще казав «r3 не розпочата».
- r3 зібрано як один більший пакет за рішенням власника, а не як серію дрібних ревізій: #562 регульована область бланків/історії; #556 регульоване дерево каталогу та компактні дії; #553 накопичуваний вибір учасників/ТЗ, тема активного наказу, перехід до закріплень і підтвердження результату.
- Exact product head `149254b25da390892dcb09b8e2138fb0e88004cc`: START #44777829338, Windows #44777829188, Win7 #44777829261, macOS #44777829358 — SUCCESS; 36 strict runtime routes.
- Власник прямо вказав пропустити цю збірку й просунути проєкт далі. PR #567 інтегровано в main як `12a675a8f16c1f22190281339f62824aaad6a11d`; **release v10.23-r3 не створювати**. Stable лишається v10.23-r1, останній опублікований Test — v10.23-r2.
- Через Firefox warning для Windows artifact 14650119537 окремий diagnostic PR #568 перевірив exact outer SHA256, Microsoft Defender і ClamAV без запуску бінарників. Final run #44789160753 — SUCCESS; malware signature не знайдено. #568 закрито без merge.
- До початку 10.23-r4 обов'язково завершити документаційний резерв Google Drive та recovery-checkpoint; код/збірки на Drive більше регулярно не дублювати.


## 20.11.2026 — документаційний резерв Drive оновлено

- Створено `05_CURRENT_DOCS_2026-11-20_main-r3` у резервному комплекті Taxo.
- Скопійовано й контрольним читанням перевірено: START_HERE.md, PROJECT_RULES.md, HANDOFF_CURRENT.md, PROJECT_STATE.md, приватний TAXO_PROFILE.md і DEVELOPMENT_LOG.md.
- Старий великий `RECOVERY_CURRENT_MAIN` перейменовано на `RECOVERY_HISTORY — Taxo — legacy combined archive`; історію не видалено.
- `00_ОПИС` оновлено: main r3 інтегрований без release, наступна ревізія r4. Код, START, portable та Setup на Drive не дублювалися.
- Наступний кодовий крок: 10.23-r4, більший пов'язаний пакет залишкових UI-виправлень #556.


## 20.11.2026 — 10.23-r4: вузькі вікна наказів, Test prerelease

- Після recovery r3 та Drive-checkpoint виконано один більший r4 UI-пакет з #556: адаптивний «Перегляд наказу» і опис центру «Експлуатація», без зміни бізнес-логіки/БД/форматів документів.
- Перший candidate head `b05f30dc...` виявив технічний literal `\\n` у runtime registry; виправлено без зміни ревізії. Наступний head дійшов до live Tk-test, який виявив реальну проблему: при 760×560 основний Text міг витиснути всі форматні кнопки. Полю задано малий початковий розмір, але збережено expand.
- Final PR head `6cb683206afcef7d499afb8f6dde418ffab78249`: START #44802357872, Windows #44802357821, Win7 #44802357800, macOS #44802357875 — SUCCESS.
- Product PR #571 merged. Exact integrated product/main source для релізу: `a919ced6bc8665ced70ebb4d897808e4e2618667`.
- Exact-main CI: START #44803423646; Windows #44803423874; Win7 #44803423649; macOS Intel/ARM #44803423740 — усі SUCCESS; Defender/integrity PASS.
- За PROJECT_RULES повний exact-source набір не залишено внутрішнім checkpoint. Release-trigger PR #572 merged; publisher #44804999191 — SUCCESS.
- Опубліковано [v10.23-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.23-r4) як Test prerelease: exact target `a919ced6bc8665ced70ebb4d897808e4e2618667`, 8 assets (Windows Setup/Portable, Win7 Setup/Portable, macOS Intel/ARM Portable, START, SHA256).
- Stable/Latest не змінювався: [v10.23-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.23-r1).
- Recovery прибирає одноразовий `.release/full-current`. Наступний кодовий крок — 10.23-r5, live hardening малого viewport «Документи → Каталог» із залишку #556.


## 20.11.2026 — 10.23-r4 promoted to Stable/Latest

- Власник після ручного тестування повідомив, що 10.23-r4 працює, і прямо наказав зробити її Stable та синхронізувати всю документацію/README.
- Recovery PR #573 був повністю зелений і merged як `6152451d016fb408bad2e2b9fad69b5347b5f960`; одноразовий full publisher marker прибрано.
- Promotion PR #574 змінив лише stable markers на 10.23-r4 / exact source `a919ced6bc8665ced70ebb4d897808e4e2618667`. Його START/Windows/Win7/macOS checks — SUCCESS; PR merged як `e44bbeea4c61a5a1f8bf4ca31e39cfff76e1ea32`.
- Current publisher #44811800481 — SUCCESS. Historical stable promotion #44811800328 — SUCCESS.
- GitHub перевірено після promotion: [v10.23-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.23-r4) має `prerelease=false`, `draft=false`, 8 assets, exact tag target `a919ced6bc8665ced70ebb4d897808e4e2618667`; `releases/latest` = v10.23-r4. Тег не пересувався.
- Stable r4 має 37 strict live UI routes. Ручне приймання саме r4 виконано; ширші #553/#556 лишаються відкритими.
- Документаційний checkpoint переписує README, 6 перекладів, Quick Start, PRODUCT_STATUS, HANDOFF, PROJECT_STATE, release/maintenance docs та виправляє текст GitHub Release, де після promotion ще лишилося історичне слово «кандидат».
- Наступний кодовий пакет: 10.23-r5, малий viewport «Документи → Каталог» із залишку #556. Не робити окремий реліз на кожну дрібну UI-правку.


## 20.11.2026 — аудит актуальності документації після Stable r4

- Live GitHub: main `9f76e20d70ff0ed69d85187908d2d696c2491624`; Stable/Latest v10.23-r4, exact source `a919ced6bc8665ced70ebb4d897808e4e2618667`, 8 assets.
- Виявлено, що після stable/documentation checkpoint уже стартувала 10.23-r5: PR #576, head `3a084fa47784d9d7765f733a84e9f8951b0d4a03`; старі HANDOFF/STATE ще писали «r5 наступна».
- Stable-опис r4, release markers, release page, README, Quick Start та release index перевірені прямим читанням main і відповідають факту.
- Локалізації EN/DE/ES/FR/JA/KO описують Stable r4 узгоджено; для консистентності повертаються прапори в мовний рядок усіх перекладів. У FR виправляється очевидна граматика `du aperçu` → `de l’aperçu`.
- Issue #556 зберігає історичний первинний аудит; актуальний статус додається окремим коментарем, не переписуванням історії.
- r5 exact-head CI повністю SUCCESS, але PR #576 ще відкрита й не merged; Stable лишається r4 до окремого рішення власника.


## 20.11.2026 — r5 head reconciled after docs/main update

- PR #576 head moved from `ef1c9d543a8dce0fc902cbe8a36dffa1fc01e291` to `3a084fa47784d9d7765f733a84e9f8951b0d4a03` by merging the same r5 product head into newer main after README/docs updates; no new r5 functionality was added by that merge commit.
- Current head `3a084fa47784d9d7765f733a84e9f8951b0d4a03` passed START, Windows, Win7 and macOS Intel/ARM. PR #576 remains open/unmerged; Stable remains v10.23-r4.


## 21.11.2026 — 10.23-r5 Test опубліковано; AI-ready архів зафіксовано

- Product PR #576 «Документи → Каталог — малий viewport» після синхронізації з актуальним main пройшов START/Windows/Win7/macOS Intel/ARM і merged. Product merge `50fc49adcc194623b517ea0e36a875f9778fdada`.
- Для чистого release source release-marker було прибрано; commit `dc5dcaa3aa86b4d42cfdec8019fbc73c73f2be3a` має те саме файлове дерево, що перевірений product source `50fc49a…` (compare: zero file differences).
- Перша marker-only спроба PR #581 не запускала publisher, бо `.release/full-current` не входить до push paths workflow. Release/tag у цей момент не створювалися.
- PR #582 прибрав marker і відновив clean tree. Guarded trigger PR #583 одним комітом додав marker + змінив службовий рядок `publish-current.yml`, тому publisher на push взяв `github.event.before = dc5dcaa…` як exact issued source.
- Publisher #44927558482 — SUCCESS. [v10.23-r5](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.23-r5) — Test prerelease, 8 assets, immutable tag/source `dc5dcaa3aa86b4d42cfdec8019fbc73c73f2be3a`. Stable/Latest лишається v10.23-r4.
- r5 додає small-viewport 760×470 для «Документи → Каталог» і strict route `documents.catalog_small_viewport`; разом 38 live routes. Бізнес-логіка, DocumentVault, фізичні файли й БД не змінені.
- Власник додав обов'язкову вимогу: механізм збереження/сортування має бути придатним для ШІ, який безпечно розбере існуючу базу документів. Принципи зафіксовані у #543/#61; нормативний документ підготовлено у draft PR #580.
- Цільова схема: immutable originals; metadata/logical folders замість копій; staging INVENTORY → ANALYZE → PROPOSE → REVIEW → APPLY → VERIFY; SHA256 exact duplicates; окремі види дат; AI confidence/reason/review; idempotent rescan; import_batch + rollback.
- Наступний вузький кодовий крок після інтеграції документації: **10.23-r6 read-only inventory** існуючої папки документів. Без OCR/AI/move/delete на першому етапі.


## 21.11.2026 — 10.23-r6: read-only inventory існуючого архіву

- Нормативна AI-ready специфікація документів інтегрована через PR #584: незмінні оригінали, stable document identity + metadata + links, staging INVENTORY→ANALYZE→PROPOSE→REVIEW→APPLY→VERIFY, SHA256 exact duplicates, окремі semantic dates, deterministic sort keys, confidence/review, batch/rollback, dry-run.
- r6 prep PR #587 додав read-only inventory core і тести без version bump; exact head після reconciliation `3942af5d7273a529acbc4635f9d4b787e0cb1f0a` пройшов START/Windows/Win7/macOS.
- Product candidate PR #588 підняв identity до 10.23-r6 і синхронізував історичні version guards. Final candidate head `dd1896c4bb86c74a8f4cd7b4c20d280c62a2ef13` — START/Windows/Win7/macOS Intel/ARM SUCCESS; Defender/integrity PASS.
- Integrated exact release source: `5a321e98c39443f3d37c89837352402df4542551`. Exact-main CI: START #44932279502, Windows #44932280241, Win7 #44932279586, macOS Intel/ARM #44932279465 — SUCCESS; Defender/integrity PASS.
- Guarded trigger PR #589 merged; publisher #44933358679 SUCCESS.
- [v10.23-r6](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.23-r6) — Test prerelease, 8 assets, exact target `5a321e98c39443f3d37c89837352402df4542551`. Stable/Latest лишається v10.23-r4.
- r6 inventory читає regular files, фіксує source/relative path, name, size, MIME, mtime, SHA256, stable candidate_id, versioned machine-readable manifest; exact duplicates лише за однаковим SHA256; symlink-и не проходяться. Жодного move/rename/delete/copy, OCR, AI-класифікації або APPLY.
- Наступний кодовий slice: 10.23-r7 — атомарне збереження dry-run inventory/report у workspace як import batch, без змін source-архіву.


## 21.11.2026 — 10.23-r7 Test published

- Product source `a60d1933ddde090f0cb5e8672c5070030647301d` implements atomic dry-run inventory batches in managed workspace.
- Exact-source main CI: START #44943282760, Windows #44943282736, Win7 #44943282765, macOS Intel/ARM #44943282733 — SUCCESS; Defender/integrity PASS.
- Guarded release-trigger PR #593 passed START/Windows/Win7/macOS and merged as `3439b327778bfa2fe241a60e86ceb896513a0737`.
- Publisher #44944448052 — SUCCESS. `v10.23-r7` is prerelease with 8 canonical assets; tag target remains exact product source `a60d193...`. Stable/Latest remains v10.23-r4.
- r7 stores `inventory.json` and `report.json` atomically under `Data/DocumentLibrary/import_batches/<batch_id>`, verifies checksum, supports idempotent reuse and fails closed on conflicting content. Source archive remains read-only.
- Next slice: 10.23-r8 verified batch reader + deterministic sorting preview. No OCR/AI APPLY or physical sorting.


## 22.11.2026 — 10.23-r8 Test published і recovery

- Product PR #596 merged; exact issued source `d3d34f7a0fc3de88280324eaeb2d97a72c172359`.
- Exact-source CI: START #44947743150, Windows #44947743153, Win7 #44947743132, macOS Intel/ARM #44947743115 — SUCCESS.
- Windows і Win7 mandatory Microsoft Defender malware gate та post-scan package integrity verification — SUCCESS.
- Guarded release trigger PR #597 merged; publisher #44948759163 — SUCCESS.
- [v10.23-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.23-r8) — Test prerelease, 8 canonical assets. Stable/Latest лишається [v10.23-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.23-r4).
- r8 verified read-only batch reader перевіряє format/batch/checksum і будує deterministic sorting preview за date/number/category/source зі stable identity tie-breaker; empty/unknown values last; natural number sort.
- Source archive і saved batch не змінюються; OCR, зовнішні AI-виклики, AI APPLY, registry write та move/rename/delete/copy відсутні.
- Recovery після r8 синхронізує HANDOFF/STATE/README/localizations/PRODUCT_STATUS/CHECKPOINT/RELEASE_INDEX. Наступна кодова ревізія — 10.23-r9: read-only ANALYZE→PROPOSE contract + deterministic metadata hints, без APPLY.


## 22.11.2026 — 10.23-r9 Test published і recovery

- Prep PR #599 реалізував read-only ANALYZE→PROPOSE metadata hints; один regression-тест упіймав хибний збіг номерного маркера всередині слова, після чого правило звужено до явної межі токена.
- Product candidate issued as exact source `9f41c46a4745815cfc7518f7319f6c6f941ba559`; VERSION = 10.23-r9.
- Exact-source CI: START #45043933564, Windows #45043933540, Win7 #45043933535, macOS Intel/ARM #45043933592 — SUCCESS.
- Windows і Win7 mandatory Microsoft Defender malware gate та post-scan package integrity verification — SUCCESS.
- Guarded release trigger PR #601 merged as `439619e19e61c59c6ca70068ff36203c7fb8e793`; publisher #45045127128 — SUCCESS.
- [v10.23-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.23-r9) — Test prerelease, 8 canonical assets, immutable target `9f41c46a4745815cfc7518f7319f6c6f941ba559`. Stable/Latest лишається [v10.23-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.23-r4).
- r9 формує deterministic proposals для document_date/document_number/document_kind/category/title з confidence/reason/rule version; ambiguity не вгадується і переходить у needs_review; existing structured metadata не перезаписується.
- Source files не перечитуються; saved batch, DocumentVault/БД, паперовий підпис і source archive не змінюються. OCR, зовнішні AI-виклики, APPLY та move/rename/delete/copy відсутні.
- Наступна ревізія — 10.23-r10: REVIEW layer з окремим versioned confirm/reject/needs_review state без APPLY. Після r10 — окремий модуль вхідної/вихідної кореспонденції.


## 22.11.2026 — 10.23-r9 Test published і recovery

- Recovery r8 закрито PR #598; public main після нього: `338b40781ad800409909ed90e0d8547f84961e80`.
- Prep PR #599 додав read-only ANALYZE→PROPOSE layer і regression-тести. Один false-positive number-marker boundary був знайдений тестом до merge і виправлений; фінальна prep-head `c8c11e3e7d38f96fcca372294b4477012fd58ef6` пройшла START 1615/1615 та Windows/Win7/macOS gates. PR #599 merged як `3b5dec528b6cee033b47885223ebf92f02c1c047`.
- Candidate PR #600 видав identity 10.23-r9, release notes і version/package guards; final head `5619d34413a0a5e4706180978f09588b8af953d6` пройшла START #45043464933, Windows #45043464864, Win7 #45043464870, macOS #45043464902 — SUCCESS.
- Product PR #600 merged; exact immutable issued source: `9f41c46a4745815cfc7518f7319f6c6f941ba559`.
- Exact-source CI: START #45043933564, Windows #45043933540, Win7 #45043933535, macOS Intel/ARM #45043933592 — SUCCESS.
- Windows і Win7 mandatory Microsoft Defender malware gates та post-scan package integrity — SUCCESS.
- Guarded release-trigger PR #601 merged як `439619e19e61c59c6ca70068ff36203c7fb8e793`; publisher #45045127128 — SUCCESS.
- [v10.23-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.23-r9) — Test prerelease, 8 canonical assets; tag target точно `9f41c46a4745815cfc7518f7319f6c6f941ba559`. Stable/Latest лишається [v10.23-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.23-r4).
- r9: versioned deterministic metadata proposals для дати/номера/виду/категорії/title, confidence/reason/rule version, ambiguity→needs_review, existing structured metadata не переписуються.
- Source archive і persisted batch не змінюються; OCR, external AI, APPLY, DocumentVault/DB write і move/rename/delete/copy відсутні.
- Наступна 10.23-r10: людський REVIEW proposals і versioned decision ledger без APPLY; після r10 — окремий модуль вхідної/вихідної кореспонденції.


## 22.11.2026 — 10.23-r10 Test published і recovery

- Prep PR #603 реалізував окремий REVIEW store без APPLY. Початковий macOS regression виявив лише платформну різницю `/var` ↔ `/private/var` у тестовому порівнянні шляху; тест виправлено через canonical resolved path без послаблення production-логіки.
- Prep final head `1ea4586e2e2b84b52b9485d1b680c7b0ce96d153` пройшов START/Windows/Win7/macOS, Defender/integrity PASS; merged as `27c00038242e3d71c45c253c837035f22c076741`.
- Candidate PR #604 оформив один атомарний version-guard package; merged exact issued source `f87991c624a971fe3ffd4112e5dfde9fd9e4b6cd`.
- Exact-source CI: START #45048321322, Windows #45048321299, Win7 #45048321313, macOS Intel/ARM #45048321471 — SUCCESS; Windows/Win7 Defender + post-scan integrity PASS.
- Guarded release-trigger PR #605 merged as `8b4236ef47bd3f7d987eaa55b6d87d6c0e6e9245`; publisher #45049398522 — SUCCESS.
- [v10.23-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.23-r10) — Test prerelease, 8 canonical assets, immutable target `f87991c624a971fe3ffd4112e5dfde9fd9e4b6cd`. Stable/Latest лишається [v10.23-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.23-r4).
- r10 зберігає REVIEW окремо у `import_reviews/<batch_id>/review.json`, підтримує confirm/reject/needs_review, exact proposal fingerprint, candidate/hash binding, atomic persistence, restart restore та fail-closed stale/tampered state.
- REVIEW має `applies_changes=false`; source/import batch, DocumentVault/БД і паперовий підпис не змінюються. OCR, зовнішні AI-виклики, APPLY та фізичні move/rename/delete/copy відсутні.
- Цикл r6–r10 закриває безпечну перед-APPLY основу старого архіву. APPLY не починати без окремого рішення власника.
- Після r10 наступна ревізія — **10.24-r1**: окремий модуль ділової кореспонденції (incoming/outgoing registry, separate numbering, correspondent, subject, deadlines/control, replies/related links, готові документи).


## 22.11.2026 — 10.24-r1 Test published: фундамент ділової кореспонденції

- Після повного recovery r10 відкрито нову ревізійну лінію 10.24 без зміни Stable.
- Prep PR #607 додав `correspondence_registry` + `correspondence_service`: incoming/outgoing journals, independent annual sequences, stable correspondence ID, semantic dates, correspondent/subject/control metadata, response/related links, document_ref без byte copy та atomic registry.
- Перший START prep упіймав лише нереалістичний backup-fixture без SQLite-БД; production-вимогу full backup не послаблювали. Fixture виправлено мінімальною Taxo DB. Final prep head `122eaf25dc0477e27bb1fe82008891a9d999c973`: START 1640/1640, Windows, Win7, macOS Intel/ARM — SUCCESS; Defender/integrity PASS.
- Product PR #608 підняв VERSION/main/START/.release до 10.24-r1, додав release notes, START guards для correspondence modules та синхронізував 75 historical version-guards. Final PR head `a9a060b9f2c55ec6ff97a5314d62f27766e375bd` — повний CI SUCCESS.
- Exact issued source після merge: `adb6ae40e966d77018c6dc8c1c4fdcbde6a6a827`.
- Exact-source CI: START #45052687870, Windows #45052687839, Win7 #45052687867, macOS Intel/ARM #45052687880 — SUCCESS; Windows/Win7 Defender + post-scan integrity PASS.
- Guarded release trigger PR #609 merged as `382da5cdb0a54a37769711edf04b1cafd8c3bf61`; publisher #45053863942 — SUCCESS.
- [v10.24-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r1) — Test prerelease, 8 canonical assets, immutable target `adb6ae40e966d77018c6dc8c1c4fdcbde6a6a827`. Stable/Latest лишається [v10.23-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.23-r4).
- Registration ≠ delivery: outgoing без sent_date має status registered; incoming можна зареєструвати без scan/file. External counterparty number не є Taxo registration number.
- Full workspace backup/restore зберігає Correspondence registry і next-number state; tampered sequence fail-closed, parallel same-process registration не повторює номер.
- Наступна ревізія 10.24-r2: контрольовані files/attachments + backup/restore, без автоматичного e-mail, OCR/AI та без дублювання ready-document archive.


## 22.11.2026 — 10.24-r2 Test published і recovery

- Prep PR #611 додав окремий `Data/CorrespondenceAttachments` store поверх уже перевіреного r1 registry.
- Immutable copied files мають stable `ca-...` ID, SHA256, MIME, size, original filename; фізичні об'єкти content-addressed, тому однакові байти зберігаються один раз.
- Підтримано live `vault:vd-...` link лише на реально наявний DocumentVault без копіювання bytes.
- PDF/JPG/PNG/TIFF/DOCX перевіряються за вмістом; macro DOCX, symlink source, fake extension, unsafe archive path, orphan/missing/tampered object fail-closed.
- `remove` лише додає history event; immutable bytes не видаляються і далі проходять integrity verification.
- Attachment presence не змінює correspondence status/sent_date/received_date і не означає delivered/signed.
- Prep final SHA `ad1108a2c02a2fc03791a20f9486ae1e7aaf04a0`: START #45061620559, Windows #45061620569, Win7 #45061620603, macOS Intel/ARM #45061620648 — SUCCESS.
- Exact issued source `d07f26d8e9e9db6d33278cac5a0199e2d8ae4b50`: START #45063475205, Windows #45063475214, Win7 #45063475185, macOS Intel/ARM #45063475161 — SUCCESS; Windows/Win7 Defender + post-scan integrity PASS.
- Guarded release trigger merged; publisher #45064537526 — SUCCESS. [v10.24-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r2) — Test prerelease, 8 canonical assets. Stable/Latest лишається v10.23-r4.
- Наступна ревізія — **10.24-r3**: UI журналів і картка кореспонденції поверх r1+r2 API. Без автоматичного sent/received, e-mail automation, OCR/AI або cases.


## 22.11.2026 — 10.24-r2 Test published і recovery

- Prep PR #611 додав окремий `Data/CorrespondenceAttachments`: immutable copied files або live DocumentVault link, SHA256/MIME/size/name/stable attachment ID, content-addressed dedupe, history-only removal, integrity guards і full backup/restore.
- Prep exact head `ad1108a2c02a2fc03791a20f9486ae1e7aaf04a0`: START #45061620559, Windows #45061620569, Win7 #45061620603, macOS #45061620648 — SUCCESS; Defender/integrity PASS.
- Candidate PR #612 синхронізував VERSION/main/START/.release та історичні version guards; merged exact product source `d07f26d8e9e9db6d33278cac5a0199e2d8ae4b50`.
- Exact-source main CI: START #45063475205, Windows #45063475214, Win7 #45063475185, macOS Intel/ARM #45063475161 — SUCCESS; Windows/Win7 Defender + integrity PASS.
- Guarded release trigger PR #613 merged as `14a280f865ec789e14fdc1ff83602925618ba854`; publisher #45064537526 — SUCCESS.
- [v10.24-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r2) — Test prerelease, 8 canonical assets, immutable target `d07f26d8e9e9db6d33278cac5a0199e2d8ae4b50`. Stable/Latest лишається [v10.23-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.23-r4).
- PDF/JPG/PNG/TIFF/DOCX перевіряються за вмістом; macro DOCX, symlink source, missing/orphan/tampered object — fail-closed. Один SHA фізично зберігається один раз, але може бути явно пов'язаний із різними листами.
- Remove лише додає історичну подію; байти не видаляються. Attachment не означає sent/received/delivered/signed і не переписує correspondence state.
- Наступна ревізія **10.24-r3** за release notes r2 і останнім планом #543: journal UI/card поверх уже перевірених registry + attachment APIs. Фактичні mark-sent/mark-received, розширені state transitions, справи/threads та e-mail automation — окремими наступними ревізіями.

## 23.11.2026 — 10.24-r3 Test published і recovery

- Prep UI package інтегровано через PR #615; фінальний prep SHA `29866a5ed6fbbfa93de9b55cad73ba9e6fd82d8e` пройшов START/Windows/Win7/macOS, Defender/integrity.
- Product candidate PR #616 exact head `eb5d5ac856bfac5e5910bc856707a23d5cbba1e6` пройшов START #45067948303, Windows #45067948314, Win7 #45067948315, macOS #45067948301 і merged.
- Exact issued product source після merge: `c9cb6b7787d991c5ce612ceec1efb32ecc90891d`.
- Exact-source main CI: START #45139752722, Windows #45139752725, Win7 #45139752551, macOS Intel/ARM #45139752538 — SUCCESS; Windows/Win7 Defender + post-scan integrity PASS.
- r3 додає окремий `correspondence_ui.py`, feature-layer navigation, strict route `correspondence.center`, resizable Incoming/Outgoing UI, search/date/calendar, sorting, detail card, create/reply/attachments/open-document actions, unsaved-change guard і 760×520 reachability.
- Порожній `sent_date` не переводить вихідний лист у фактичне sent; attachment UI використовує r2 integrity/history API; відкладений Tk search callback після закриття прибрано.
- Guarded release trigger PR #617 merged як `2ff35228a641de8efc1c63a100815cf9280126cd`; publisher #45141326182 — SUCCESS.
- [v10.24-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r3) — Test prerelease, 8 canonical assets, exact target `c9cb6b7787d991c5ce612ceec1efb32ecc90891d`. Stable/Latest лишається [v10.23-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.23-r4).
- Наступна ревізія **10.24-r4**: explicit actual sent/received, deadlines/overdue і safe state transitions/history. Без automatic e-mail; cases/threads, OCR/AI APPLY і physical attachment purge — окремими пізнішими ревізіями.

## 23.11.2026 — 10.24-r3 promoted to Stable/Latest

- Owner explicitly requested promotion of already published Test 10.24-r3 to Stable/Latest.
- Exact stable product source remains `c9cb6b7787d991c5ce612ceec1efb32ecc90891d`; tag was not moved.
- Promotion PR #620 changed only stable markers. Its START #45146984711, Windows #45146984611, Win7 #45146984624 and macOS Intel/ARM #45146984616 checks all succeeded.
- PR #620 merged as `c739f37e6a4a2ecc6be6c6302548cf8f83b479cc`.
- Publisher #45147941030 promoted the existing release; guarded historical-stable workflow #45147941048 independently re-read the promotion target, verified exact-source successful build runs, reassembled the canonical 8 assets, published/clobbered only by canonical names and verified tag/source/assets/Latest — SUCCESS.
- GitHub release [v10.24-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r3) is now `prerelease=false`, `draft=false`, name `Taxo 10.24-r3 — Stable`, and `/releases/latest` points to it.
- Previous Stable is v10.23-r4.
- No newer published Test exists after promotion.
- 10.24-r4 prep remains separate in PR #619 and is not merged. First CI caught one UI reachability regression at 760×520: «Отримано…» was not mapped. Do not weaken the test; fix layout before continuing r4.

## 23.11.2026 — 10.24-r4 Test published і recovery

- r4 додає явні фактичні дії «Отримано…» та «Надіслано…» з обов'язковою датою. Реєстрація або attachment самі по собі не створюють sent/received.
- Safe forward-only state matrix зберігає лише дозволені переходи; closed/cancelled не повертаються назад. Фактичні sent/received не можна поставити через загальний status picker.
- Append-only state history зберігає from/to/action_date/changed_at в тому самому атомарному registry; пошкоджений або нелогічний chain fail-closed.
- Legacy registry v1 читається і мігрує у новий формат без втрати нумерації. Реєстрація наступного листа не стирає вже накопичену історію.
- due date дає лише read-only ознаку «Прострочено» для відкритих записів; статус автоматично не змінюється.
- Перший r4 START зловив реальний UI-regression у 760×520: кнопка «Отримано…» існувала, але могла бути витіснена resizable card-pane. Тест не послаблювали; action rows винесено у постійну нижню панель вкладки.
- Prep PR #619 після виправлення: START #45157632285, Windows #45157632313, Win7 #45157632280, macOS Intel/ARM #45157632297 — SUCCESS; Windows/Win7 Defender + post-scan integrity PASS.
- Candidate PR #622: START #45159393780, Windows #45159393870, Win7 #45159393814, macOS #45159393725 — SUCCESS.
- Exact issued source `e1616ea0063575b2c989d684934364f38f995966`: START #45160194606, Windows #45160194713, Win7 #45160194576, macOS Intel/ARM #45160194864 — SUCCESS; Windows/Win7 Defender + integrity PASS.
- Guarded release-trigger PR #623 merged as `ee4958f3cf1470f120e3b28f853640fea272c803`; publisher #45162074730 — SUCCESS.
- [v10.24-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r4) — Current Test prerelease, 8 canonical assets, exact target `e1616ea0063575b2c989d684934364f38f995966`. Stable/Latest лишається [v10.24-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r3).
- Межі r4: без automatic e-mail, cases/threads, OCR/AI APPLY і physical attachment purge. Наступний bounded slice визначити окремо після recovery.

## 23.11.2026 — 10.24-r5 Test published і recovery

- r5 додає logical **справи/теми** кореспонденції зі stable `cc-...` ID у окремому `Data/CorrespondenceCases/cases.json`.
- Case membership містить тільки ID уже зареєстрованих листів. Файли, скани, attachment bytes, registration numbers, sent/received, status і due date не копіюються та не переписуються.
- Один лист у bounded slice r5 належить максимум одній справі. Переміщення між справами / «Без справи» атомарне; archive робить справу read-only до explicit restore.
- Existing response_to/related links будують graph кандидатів ланцюжка; «Додати пов'язані» спочатку показує список і потребує явного підтвердження.
- UI: третя вкладка «Справи», create/rename/archive/restore, «Справа…» у картці листа, case/thread browser, open letter back to journal, remove from case without deleting letter; actions залишаються reachable при 760×520.
- Перший prep START виявив, що strict r1 registry справедливо відхиляє `cases.json` у `Data/Correspondence`. Guard не послаблювали: store перенесено в sibling `Data/CorrespondenceCases`. Також historical r3 tab guard розширено до «Вхідні / Вихідні / Справи».
- Другий START знайшов stale test path та неоднозначну hidden кнопку «Оновити» у reachability test. Path виправлено, case refresh перейменовано на «Оновити справи»; тест не послаблено.
- Prep PR #625 final cycle: START #45169334073, Windows #45169334161, Win7 #45169334164, macOS Intel/ARM #45169334069 — SUCCESS; Windows/Win7 Defender + integrity PASS.
- Candidate PR #626: START #45190123472, Windows #45190123183, Win7 #45190124279, macOS #45190123566 — SUCCESS; Windows/Win7 Defender + integrity PASS.
- Exact issued source `6d697a641b4f546dc533c8f55379696ad827b278`: START #45191514761, Windows #45191514632, Win7 #45191514666, macOS Intel/ARM #45191514659 — SUCCESS; Windows/Win7 Defender + post-scan integrity PASS.
- Guarded release-trigger PR #627 merged as `53127f27929b7f1c72c6876ce4a048c9955d02de`; trigger checks START #45192571617, Windows #45192571441, Win7 #45192571278, macOS #45192571563 — SUCCESS.
- Publisher #45193506957 — SUCCESS.
- [v10.24-r5](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r5) — Current Test prerelease, 8 canonical assets, exact target `6d697a641b4f546dc533c8f55379696ad827b278`. Stable/Latest лишається [v10.24-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r3).
- Межі r5: без automatic e-mail/mailbox sync, external integrations, OCR/AI APPLY і physical attachment purge. Наступний bounded slice визначити окремо після recovery.

## 23.11.2026 — 10.24-r6 Current Test published

- r6 is a control-only revision over correspondence r1–r5; it does not change the registry/attachments/state/cases data model.
- 16 new critical correspondence routes were added on top of `correspondence.center`; Taxo now has 55 strict live routes, 17 for correspondence.
- Each correspondence route is mapped to a live Tk activation test and must prove mapped + onscreen + usable + activation.
- Prep #629 final head `1d9a2f3de70eed3a27bf488cbbae7c6f29ddbecf`: START #45204102723, Windows #45204102869, Win7 #45204102379, macOS #45204102369 — SUCCESS; Defender/integrity PASS.
- Candidate #631 head `1824bf567e9e186f3b92a71d05b6c4e67a92153e`: START #45206383953, Windows #45206384077, Win7 #45206384595, macOS #45206384273 — SUCCESS.
- Candidate merged as exact issued main `d713dd2b085216d8ec764fb16a3ab057f01f07ec`; exact-source START #45207404713, Windows #45207404491, Win7 #45207404242, macOS #45207404447 — SUCCESS; Defender/integrity PASS.
- Release-trigger #632 merged `4dec0786d2dfc50e718f52901f8a012bf08d58e8`; trigger START #45208494055, Windows #45208494039, Win7 #45208494062, macOS #45208494429 — SUCCESS.
- Publisher #45209524416 — SUCCESS. Release `v10.24-r6`: prerelease=true, 8 canonical assets, target `d713dd2b085216d8ec764fb16a3ab057f01f07ec`. Stable/Latest remains `v10.24-r3`.
- PR #630 is intentionally not part of r6. It is the next separate order-participant control slice and must be rebased/retested after r6 recovery.

## 23.11.2026 — 10.24-r7 Current Test published і recovery

- r7 закриває наскрізний контроль структурованого блоку «Учасники / ТЗ» без зміни бізнес-правил наказів.
- Prep PR #630 після rebase на r6 recovery: START #45213479378, Windows #45213479658, Win7 #45213479371, macOS Intel/ARM #45213479464 — SUCCESS; Windows/Win7 Defender + post-scan integrity PASS. Prep merged as `31153fb3c706c746b711c5382c37edc2ecddab53`.
- Додано strict routes для «Додати ТЗ…», «Прибрати вибрані» та live preview sync; разом із search/select і edit role/note блок «Учасники / ТЗ» має 5 live routes. Taxo — 58 strict live routes загалом; correspondence contract r6 лишається exact 17 routes.
- Add/edit/remove працівників і ТЗ оновлюють уже відкритий preview; історія фіксує зрозумілу entity_update подію.
- DOCX/PDF перевіряються проти одного frozen participant snapshot; full backup/restore зберігає entity identity, role, note, snapshot і sequence.
- Candidate PR #634 exact head `a3889723b58bdbbf1fd174cb14024a3e3beaadb3`: START #45216365054, Windows #45216364728, Win7 #45216364723, macOS #45216364729 — SUCCESS.
- Exact issued source `4221b8baaeae4fad6ca8b6ebf4640a4a34050e2d`: START #45217452473, Windows #45217452461, Win7 #45217452456, macOS Intel/ARM #45217452990 — SUCCESS; Windows/Win7 Defender + integrity PASS.
- Guarded release-trigger PR #635 merged as `ee7bdbb5e50e3b47e42da46fc7b47eee2991523e`. Publisher #45220620129 — SUCCESS.
- [v10.24-r7](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r7) — Current Test prerelease, 8 canonical assets, exact target `4221b8baaeae4fad6ca8b6ebf4640a4a34050e2d`. Stable/Latest лишається [v10.24-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r3).
- Перший Win7 trigger check на PR-head мав старий non-reproducible catalog-reader timing failure; rerun того самого незміненого head пройшов regression/build/Defender/integrity, а post-merge Win7 #45220619879 також SUCCESS.
- Межі r7: correspondence r1–r6 не змінено; automatic e-mail/mailbox sync, external integrations, OCR/AI APPLY і physical attachment purge не входять.


## 28.11.2026 — 10.25-r6 manual-acceptance fixes published

- Owner manual acceptance of 10.25-r5 exposed three connected UX gaps: the briefing editor did not actually consume the real TemplateLibrary, program text organization was too manual, and prepared DOCX lacked a proper approval-quality header.
- r6 connects verified TemplateLibrary categories «Інструктажі» / «Навчальні програми» and eligible CompanyTemplates to «Основа програми»; unrelated orders/acts are filtered out.
- Program list is grouped into planned annual cycle / initial-introductory / target-before-work / event lines. Editable working I–IV quarter topics were added for repeated BDR and labour-safety briefings without claiming automatic legal periodicity.
- Event briefing keeps the immutable base program and adds a separate concrete-case/problem addendum.
- Prepared briefing DOCX now carries «ЗАТВЕРДЖЕНО», approved_by, signature/date placeholders, exact program revision and an event-specific section. Prepared still never means conducted or paper-signed.
- One old r2 UI test had become date-sensitive on 28.11.2026 because its synthetic 27.11.2026 session correctly became overdue. The historical test date was frozen; product overdue logic was not weakened.
- Prep exact SHA `639329d8aff54020b2b1bf09be709edd13beeeaa`: START #46126867841; Windows #46126867911; Win7 #46126867844; macOS #46126867862 — SUCCESS.
- Candidate #678: START #46127530499 = 1743 tests PASS; Windows #46127530498; Win7 #46127530508; macOS #46127530503 — SUCCESS.
- Exact issued source `f4950ddb7efcada08f8fe73a5bc9470776163462`: START #46127933006; Windows #46127933023; Win7 #46127933027; macOS #46127932975 — SUCCESS; Defender/integrity PASS.
- Release trigger #679 merged `64d664b67f84ebfb5676d45b79c37bd155191687`; publisher #46128959017 SUCCESS.
- [v10.25-r6](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r6) — Test prerelease, 8 canonical assets, exact target `f4950ddb7efcada08f8fe73a5bc9470776163462`. Stable/Latest remains v10.24-r9.
- Real owner workspace was not opened. Issue #237 remains OPEN until repeated manual owner UI acceptance of r6.


## 28.11.2026 — 10.25-r7 library/briefing UX published

- Owner acceptance r6 виявив практичні UX-проблеми: повторне «Створити власну копію» давало червону помилку для вже наявної копії; вкладка полів не пояснювала, де їх заповнювати; бібліотека показувала технічні типи; prepared DOCX потребував A4/людської редакції/зручнішого листа підписів.
- PR #683 реалізував r7: existing-copy open path; прямий «Заповнити поля / підготувати»; людські document-kind labels; збереження старих видимих дій; signer suggestion для нової програми; A4; ПІБ + посада у листі підписів; людська `rN` редакція на новому планувальному шляху.
- Candidate exact head `8498b91f794a402d13ef2b6c2f855e5694003730`: START #46149046990 — 1749 tests PASS; Windows #46149046880; Win7 #46149046913; macOS #46149046865 — SUCCESS; Defender/integrity PASS.
- PR #683 merged exact issued source `76f2f7c8868154374457dc7c094a2c25ed2547d2`.
- Exact-source CI: START #46149545768 — 1749 tests PASS; Windows #46149545770; Win7 #46149545728; macOS #46149545741 — SUCCESS; Defender/integrity PASS.
- Release trigger #684 merged `d5ee59f84fbc3d1d28e835978ca3eff87ee9555a`; publisher #46150624080 SUCCESS.
- [v10.25-r7](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r7) — Test prerelease, 8 canonical assets, exact target `76f2f7c8868154374457dc7c094a2c25ed2547d2`. Stable/Latest remains v10.24-r9.
- Issue #237 remains OPEN until manual owner UI acceptance of r7. Unified document storage is explicitly not started.


## 28.11.2026 — 10.25-r8 owner-facing template UX published

- Додатковий віртуальний прохід r7 показав, що функції працюють, але користувач бачив технічні слова in-memory / preview / snapshot / immutable та внутрішні ID/типи полів.
- r8 не змінює persistence/provenance: внутрішні PreparedDocuments snapshot, SHA-256 та exact-source контроль залишились.
- Користувацький шлях спрощено до «Заповніть дані для документа» → «Перевірити документ» → «Зберегти підготовлений документ» → «Зберегти DOCX у Taxo» / «Зберегти копію DOCX…».
- UI surface gate навмисно не послаблено: чотири перейменування записані як явні approved replacements; будь-яке інше зникнення дій лишається failure.
- Candidate `76518b0ddfcdef4c44bfb7986492e9cc0ce4fb10`: START #46170060819 — 1754 tests PASS; Windows #46170060824; Win7 #46170060813; macOS #46170060829 — SUCCESS; Defender/integrity PASS.
- Product PR #686 merged exact issued source `c9fb6c5da62ddb95bf45d753d99d9d5870e4511c`.
- Exact-source CI: START #46170541611 — 1754 tests PASS; Windows #46170541555; Win7 #46170541606; macOS #46170541577 — SUCCESS; Defender/integrity PASS.
- Release trigger #687 merged `dbf2f556296b2c2bd80d73127eae73efae55638f`; publisher #46171346030 SUCCESS.
- [v10.25-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r8) — Test prerelease, 8 canonical assets, exact target `c9fb6c5da62ddb95bf45d753d99d9d5870e4511c`. Stable/Latest remains v10.24-r9.
- Issue #237 remains OPEN until manual owner UI acceptance r8. Unified document storage remains not started.


## 28.11.2026 — 10.25-r10 atomic registry/Diia import published

- Owner clarified that TCC-statement employee may differ from operational driver; r9 was published separately with explicit TCC worker↔vehicle assignment.
- Audit of government XLSX/Diia import confirmed the current Data Center route reaches the latest registry preview/apply path.
- Base apply already committed canonical employee/military values, but raw lossless XLSX snapshot and reconciliation historically formed separate transaction boundaries.
- r10 moves canonical fields, employee military profile, documents, history, raw XLSX and reconciliation into one rollback boundary and verifies every applied field by DB read-back before commit.
- A second audit found a remaining edge case: a completely new employee card was still committed before the atomic apply. r10 now creates that identity/profile inside the same transaction; failure leaves no half-created card and restores the in-memory preview.
- Legacy employee schemas without `created_at` are supported.
- Candidate `1d2b1ec7f439fc8bb85383304f2d30980db90569`: START #46189166208 — 1771 tests PASS; Windows #46189166294; Win7 #46189166202; macOS #46189166417 SUCCESS; Defender/integrity PASS.
- Product PR #691 merged exact source `020d507ba40f565eb2e225d8dcb538188a3909a0`.
- Exact-source CI: START #46189742934 — 1771 PASS; Windows #46189742883; Win7 #46189742879; macOS #46189742953 SUCCESS; Defender/integrity PASS.
- Release trigger #692 merged `35f9734fbc0ead92fb14960e864c74ec3ac29756`; publisher #46190311313 SUCCESS.
- v10.25-r10 published as Test prerelease with 8 canonical assets, exact target `020d507ba40f565eb2e225d8dcb538188a3909a0`. Stable remains v10.24-r9.
- Issue #237 remains OPEN; unified document storage remains not started.
- Version rule: after 10.25-r10, next completed product revision is 10.26-r1.


## 29.11.2026 — 10.25-r10 promoted to Stable/Latest + TCC UX acceptance
- Owner decision: promote existing immutable v10.25-r10 to Stable/Latest.
- Promotion PR #694 merged as `6ad07f953e840472f4cc235259983370ba6a33d6`.
- Promotion verification head `594d132e9636b9112a4b88ece3417cae97ff794c`: START #46289013149 — 1771/1771 PASS; Windows #46289013131, Win7 #46289013175, macOS #46289013219 — SUCCESS; Defender/integrity PASS.
- Publisher #46289575653 — SUCCESS. Release v10.25-r10: prerelease=false, draft=false, GitHub Latest, 8 assets, tag target remains `020d507ba40f565eb2e225d8dcb538188a3909a0`.
- Owner acceptance finding: TCC employee↔vehicle relation exists and remains independent from operational driver, but the edit path is hidden inside the statement window. Next product revision 10.26-r1 must expose «Працівники для ТЦК…» from the selected vehicle context.
- Unified document storage remains not started.


## 29.11.2026 — 10.26-r1 TCC vehicle-context assignment / Current Test

- Owner screenshot acceptance of Stable 10.25-r10 showed that explicit TCC worker↔vehicle data existed but its edit path was hidden inside the statement window.
- Added direct «Працівники для ТЦК…» to the selected vehicle toolbar; reuses the same TCC assignment dialog/store.
- Operational driver↔vehicle assignment remains separate; no automatic substitution; «Взяти робоче закріплення» remains explicit.
- Candidate head `6cb059e61c636a578bdef8b18219b1c61b7d3cd3`: START #46291451834 — 1776/1776 PASS; Windows #46291451741, Win7 #46291451617, macOS #46291451619 — SUCCESS; Defender/integrity PASS.
- Product PR #696 merged → exact source `38bee1cfe3ff18172a634bb972384cc89cc1c24e`.
- Exact-source CI: START #46291940290 — 1776/1776 PASS; Windows #46291940374, Win7 #46291940350, macOS #46291940315 — SUCCESS; Defender/integrity PASS.
- Trigger PR #697 merged `d6b3f579ec7684955043c632276e954d1059423d`; publisher #46293063554 SUCCESS.
- [v10.26-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r1) published with 8 canonical assets, prerelease=true, exact target `38bee1cfe3ff18172a634bb972384cc89cc1c24e`.
- Stable/Latest remains v10.25-r10.
- Issue #237 stays open until manual owner acceptance of 10.26-r1. Unified document storage remains not started.


## 29.11.2026 — 10.26-r1 pre-acceptance static review
- Current Test remains v10.26-r1; Stable/Latest remains v10.25-r10.
- Direct «Працівники для ТЦК…» is present in the selected vehicle context and reuses the explicit TCC assignment store/dialog.
- Static acceptance gap: no in-place Edit action or double-click edit handler for an existing TCC assignment; validity dates/note require remove + add again.
- Remove confirmation says «лише з цієї відомості», which may imply statement-local scope although the same explicit TCC employee↔vehicle relation is reused.
- Findings recorded in Issue #237; no 10.26-r2 started because manual owner acceptance remains the next permitted action.


## 29.11.2026 — 10.26-r1 promoted to Stable/Latest
- Owner reported that the expected new Stable was not visible on the Releases page.
- Live reconciliation confirmed v10.26-r1 was still prerelease=true while v10.25-r10 remained Latest.
- Promotion PR #701 updated only the Stable marker, release notes and stale Stable regression expectations; product exact source remained immutable `38bee1cfe3ff18172a634bb972384cc89cc1c24e`.
- Promotion head `635cbde41c8154d4ca152f6826955f60a82a168b`: START #46298544046, Windows #46298544109, Win7 #46298543982, macOS #46298544175 — SUCCESS; Defender/integrity PASS.
- PR #701 merged `bcc78dae69422b7638f904ba38766ff59d9d07c3`; publisher #46299110501 SUCCESS.
- GitHub release v10.26-r1 now has 8 canonical assets, prerelease=false, draft=false, GitHub Latest, tag target still `38bee1cfe3ff18172a634bb972384cc89cc1c24e`.
- Previous Stable / rollback is v10.25-r10.
- Known TCC in-place edit UX gap remains tracked in Issue #237.


## 30.11.2026 — 10.26-r7: Issue #289 third slice — tachograph scans

- Recovery started strictly from START_HERE/HANDOFF/PROJECT_STATE/CHECKPOINT/private profile/live GitHub. Confirmed main `554c79252c81c0ad9e99343a87e198ada6844b33`, Stable/Latest r4 and Current Test r6; no pre-existing r7 release/tag at start.
- Inventory recorded in `docs/maintenance/INVENTORY_DOCUMENT_SOURCES_v10.26-r7.md`. Briefings/instructions/prepared outputs already map through PaperDocuments/DocumentVault; STOIR has no own managed file tree; tacho protocols are DB history; waybill outputs were deferred until exact persistent file↔row ownership can be proven.
- Selected one logical r7 slice: existing tachograph scan bytes in `Data/TachographScans`, metadata owner `tachograph_test.sqlite3/discs`, stable identity `discs.id`.
- Added read-only catalog adapter `tachograph_scan`: managed-path boundary, current size/SHA256, stable logical key, no byte copy/move/rename/delete.
- Added exact source navigation: catalog → Tachograph tab → exact `discs.id`; navigation explicitly disables legacy auto-recognition so it does not mutate intervals/status.
- Added My Folders support for `tachograph_scan:<id>` and regression for no-copy/no-write, path boundary, exact navigation, logical folder membership and full backup/restore.
- Product PR #739 merged as `4d7a40c84df103162c4a02bc4fc19c4188dd9fa0`. Product candidate `14a649d33f36f736707943447be67901d33a4672`: START #46465249536, Windows #46465249745, Win7 #46465249592, macOS #46465249965 — SUCCESS; Defender/integrity PASS.
- Exact-main merge checks: START #46466571813, Windows #46466571943, Win7 #46466571912, macOS #46466571806 — SUCCESS.
- Release-notes PR #740 merged as final immutable release source `b411ba4e982a97fa2892e8b9dfcef7785959cb05`. Final exact-source: START #46471877930, Windows #46471878052, Win7 #46471878583, macOS #46471878116 — SUCCESS; Defender/integrity PASS.
- Guarded publisher trigger PR #741 merged as `a09916b021db42463a7ed03382cbf2db299533ef`; publisher #46474095549 SUCCESS.
- `v10.26-r7` verified prerelease=true, exact tag target `b411ba4e982a97fa2892e8b9dfcef7785959cb05`, exactly 8 canonical assets. GitHub Latest remains Stable `v10.26-r4`.
- Started post-release multilingual public docs/recovery closeout. r7 recovery remains OPEN until private profile and new Drive checkpoint are synchronized/read back.


## 30.11.2026 — 10.26-r7 recovery checkpoint ready to close

- Public multilingual docs/recovery PR #742 first failed START because PROJECT_STATE had accidentally dropped the immutable historical Taxo 10.3 / v10.3 rollback anchor.
- Restored the exact historical anchor `7d2044d2cad00acdd7d6fccdad2ffc037dc2bf60`; regression was not weakened.
- Corrected #742 head `d664be3718c7d11c148fef1c702523c597fb0007`: START #46476287398, Windows #46476287247, Win7 #46476287287, macOS #46476287297 — SUCCESS.
- #742 merged as `6bdc2a1d4154a4980deea9b9f39f988af4aeabf1`.
- Private profile/log synchronized through `4ae2fcf43f529442374867fc16ce271772313764`.
- Drive checkpoint `30_CURRENT_DOCS_2026-11-30_10.26-r7_TEST` (folder `1UL3WtNzRX087bAxGQ5TBz3v_O6E4HF25`) contains exactly 10 recovery documents.
- Full read-back of all 10 documents succeeded. Current version-bearing recovery copies confirm r7 exact source `b411ba4e982a97fa2892e8b9dfcef7785959cb05`, publisher #46474095549 and Stable/Latest r4. START_HERE is version-neutral and was read successfully.
- This final recovery refresh records all verified external anchors in public current-state files. After merge, the changed recovery docs are mirrored back to the same Drive checkpoint before starting any new product revision.


## 30.11.2026 — 10.26-r7 final private/Drive recovery reconciliation

- Final public recovery closeout was already marked COMPLETE, but a live cross-check found one stale sentence in private `TAXO_PROFILE.md` that still said r7 was “not CLOSED yet”.
- Private profile was corrected without product changes; private `profile/taxo` final anchor is `53c76192db52d2f1f9177f130ad57cf41af23cdf` after the final private Drive read-back record.
- Public HANDOFF / PROJECT_STATE / CHECKPOINT were refreshed to that final private anchor. Product, release tag, assets and Stable marker are unchanged.
- Drive checkpoint remains `30_CURRENT_DOCS_2026-11-30_10.26-r7_TEST` / `1UL3WtNzRX087bAxGQ5TBz3v_O6E4HF25`; after PR #744 merge, HANDOFF_CURRENT / PROJECT_STATE / CHECKPOINT_CURRENT / WORKLOG and corrected TAXO_PROFILE were refreshed in place. Folder count remained exactly 10; read-back confirmed r7 exact source, publisher, Stable r4, final private anchor and CLOSED / COMPLETE state. The historical phrase “not CLOSED yet” remains only inside this audit note describing the stale sentence that was fixed.


## 30.11.2026 — 10.26-r8: STOIR event documents / Current Test

- Recovery began from START_HERE, public current-state files, private profile/taxo, live GitHub and r7 Drive checkpoint. Initial anchors matched: public main `884df5fab29c78d9b6edb5cdddc881000d9bd2a4`, private `53c76192db52d2f1f9177f130ad57cf41af23cdf`, Stable r4, Current Test r7.
- Verified 10.26-r8 was free before coding.
- Fresh inventory excluded generated/export `Output` as a source by itself. Pre-r8 STOIR had only text `document_ref`; repair requests had no attachment model; OTK protocols already belonged to vehicle documents; returned paper scans already belonged to DocumentVault; tachograph control protocols are DB history.
- Selected one slice: real files attached to an already recorded STOIR maintenance/repair event.
- Added managed bytes `Data/STOIRDocuments` and metadata table `vehicle_maintenance_documents` in the existing main DB. Stable document ID, event/vehicle ownership, size/SHA-256, content/path validation and symlink boundary are enforced. Original user-selected file is copied, not moved/deleted.
- Added one read-only catalog source `stoir_document`, logical `stoir_document:<id>` My Folders key and exact vehicle+maintenance-event navigation.
- Full workspace backup/restore now includes and validates STOIR documents. Generated Output forms remain outside the source model.
- Product candidate `e5e74d27140676b0bde78f01372a29e0559709c9`: START #46492039819 — 1823/1823 PASS; Windows #46492039697; Win7 #46492039838; macOS #46492039851 — SUCCESS; Defender/integrity PASS.
- PR #748 merged as immutable product source `a4e135f5a620b131d981649090dd31f7da731103`.
- Final exact-source: START #46493101879 — 1823/1823 PASS; Windows #46493100956; Win7 #46493100866; macOS #46493101025 — SUCCESS; Defender/integrity PASS.
- Guarded publisher PR #749 merged as `2d4014b699c16da8505736f9292b079cfb35d955`; publisher #46495365505 — SUCCESS.
- [v10.26-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r8) published prerelease=true with 8 canonical assets, exact tag target `a4e135f5a620b131d981649090dd31f7da731103`. Stable/Latest remains v10.26-r4.
- Private profile/log synchronized through `d66379b965371a3911d07c8614fbcdb3f873ac0f`.
- Drive folder `30_CURRENT_DOCS_2026-11-30_10.26-r8_TEST` / `1jym0jnGW06M2MuEDIMdJnkJP59DAZxI1` created under the same recovery parent.
- Public multilingual docs/guides/storage/release index are being updated. Recovery r8 remains OPEN until the docs merge, exactly 10 Drive recovery docs are populated and all are read back.


## 30.11.2026 — 10.26-r8 recovery fully closed

- Public multilingual docs/recovery PR #750 merged as `98b30343bde92a8fc282b2c4bcc44a2c3b60ca3d`; product source/tag/assets were unchanged.
- Drive checkpoint `30_CURRENT_DOCS_2026-11-30_10.26-r8_TEST` / `1jym0jnGW06M2MuEDIMdJnkJP59DAZxI1` was populated with exactly 10 standard recovery documents.
- Full read-back of all 10 succeeded. Version-bearing copies confirm Current Test r8, exact source `a4e135f5a620b131d981649090dd31f7da731103`, publisher #46495365505 and Stable/Latest r4; START_HERE is version-neutral by design.
- Private TAXO_PROFILE / DEVELOPMENT_LOG final recovery anchor is `5b6e2a9f995f25476a3cb4ea0f254c56e74868ee`.
- This final public status-marker update records recovery CLOSED / COMPLETE. After merge, HANDOFF_CURRENT / PROJECT_STATE / CHECKPOINT_CURRENT / WORKLOG and TAXO_PROFILE are refreshed in the same Drive checkpoint and read back once more.
- Issue #289 remains OPEN for a later fresh-inventory slice. No 10.26-r9 work was started. Stable/Latest remains v10.26-r4.


## 01.12.2026 — 10.26-r9: STOIR repair-request documents / Current Test

- Recovery started from fully closed r8: main `5891e73991c3679304d2492a7ee355f0e5a722f0`, private `5b6e2a9f995f25476a3cb4ea0f254c56e74868ee`, Stable r4, Current Test r8, Drive r8 checkpoint 10/10 PASS.
- Verified r9 was free before coding.
- Fresh inventory again excluded generated `Output` forms. Remaining concrete gap was repair/defect requests: stable `vehicle_repair_requests.id` existed, but no attachment files/IDs/backup contract.
- Selected one slice: photo/damage evidence, defect act/list, diagnostics/conclusion, estimate/invoice and other real files attached to exact repair request.
- Added `vehicle_repair_request_documents` metadata in existing main DB and managed bytes in `Data/STOIRDocuments/request_<id>`; no second document DB.
- Added content/path/size/SHA256 integrity, one read-only catalog source `stoir_request_document`, exact request navigation, My Folders key and verified backup/restore.
- Modularization was part of the slice: file persistence moved to `stoir_request_documents.py`; all STOIR file dialogs moved to `stoir_documents_ui.py`; r9 feature hookup is separate. `main.py` changed only version. `vehicle_maintenance_ui.py` became smaller.
- First candidate START correctly failed the UI surface safeguard because old event-document buttons moved to another module. The safeguard was not weakened: an explicit old-file/action → new-module mapping was added and verifies the same buttons exist in the destination.
- Final candidate head `28a6374812249177fb781b7bfc5d46abb8c04c6d`: START #46607836663 — 1831/1831 PASS; Windows #46607836486; Win7 #46607836608; macOS #46607836482 — SUCCESS; Defender/integrity PASS.
- Product PR #752 merged as immutable product source `c2e3b26c0c7a172ce697886930f8a5135eebe722`.
- Exact-source: START #46608734785 — 1831/1831 PASS; Windows #46608734640; Win7 #46608734649; macOS Intel/ARM #46608734653 — SUCCESS; Defender/integrity PASS.
- Guarded trigger PR #753 merged as `90c62e29f1adbe30a6d9ebcab0c07c66110e2c5c`; publisher #46610755341 — SUCCESS.
- [v10.26-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r9) published prerelease=true with 8 canonical assets, exact tag target `c2e3b26c0c7a172ce697886930f8a5135eebe722`. Stable/Latest remains v10.26-r4.
- Public multilingual documentation/recovery closeout now begins. Recovery r9 remains OPEN until public docs, private profile and a new 10-document Drive checkpoint are finalized/read back.


## 01.12.2026 — 10.26-r9 recovery fully closed

- Current Test remains `v10.26-r9`, exact immutable product/tag target `c2e3b26c0c7a172ce697886930f8a5135eebe722`, 8 canonical assets, publisher #46610755341 SUCCESS.
- Stable/Latest remains `v10.26-r4`; no Stable promotion was performed.
- Public multilingual documentation/recovery PR #754 merged as `3994cd67ee0873795f2a09b3f126fde0c66517dd`.
- Private `profile/taxo` recovery anchor: `1a7fadf2dd9f1122df63a9f13f50d45573b12d36`.
- Drive checkpoint `31_CURRENT_DOCS_2026-12-01_10.26-r9_TEST` / `1rwnov_ZiQ0j-1eE-EHmHMZKgKdAVC4Ej` contains exactly 10 standard recovery documents.
- First full 10/10 read-back PASS: version-bearing copies confirm r9 exact source, publisher and Stable r4; START_HERE is version-neutral by design.
- This recovery-only change marks HANDOFF_CURRENT / PROJECT_STATE / CHECKPOINT_CURRENT / WORKLOG CLOSED / COMPLETE. After merge those changed public copies plus TAXO_PROFILE are refreshed in the same Drive checkpoint and read back again.
- Issue #289 remains OPEN. No 10.26-r10 product work was started.


## 01.12.2026 — 10.26-r10: first architecture extraction / Current Test

- Recovery started from fully closed r9: public main `2e707641908d6638d2c2400b1255a35c891212ca`, private `1a7fadf2dd9f1122df63a9f13f50d45573b12d36`, Stable r4, Current Test r9, Drive r9 checkpoint 10/10 PASS.
- Fresh post-r9 document inventory found no additional honest file-bearing source domain. Issue #289 was closed completed; generated `Output` remains excluded from source discovery.
- Selected Issue #290 as the next line because new business code must not keep growing monolithic `main.py`.
- r10 is architecture-only: waybill odometer/mileage parsing, forecast/display, consistency warnings and persistence were extracted to `src/taxo/waybill_odometer.py`.
- Historical `main.<function>` names remain available by import/re-export; schema, plan/fact, user data and storage contracts are unchanged.
- `main.py` reduced from 15,738 to 15,617 lines. New regression locks ownership, no Tk/`main` dependency and the post-extraction no-growth budget.
- Candidate PR #756 head `8d7f4db459a4ee90a0114a32ee5ced5334856987`: START #46637419029 — 1835/1835 PASS; Windows #46637419044; Win7 #46637418941; macOS #46637418969 — SUCCESS; Defender/integrity PASS.
- PR #756 merged as immutable product source `8fd14f9a1fea053176e7d71422e79eb95cea7b90`.
- Exact-source checks: START #46638430057 — 1835/1835 PASS; Windows #46638429997; Win7 #46638429939; macOS #46638429926 — SUCCESS; Defender/integrity PASS.
- Guarded release trigger PR #757 merged as `9e1180218a9f28bbacf4fdff0fdfa82fa5a10e5a`; publisher #46639423269 — SUCCESS.
- [v10.26-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r10) published prerelease=true with exactly 8 canonical assets, exact tag target `8fd14f9a1fea053176e7d71422e79eb95cea7b90`.
- Stable/Latest remains [v10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), exact source `956f7804a34218f7264561a3c1e07a7965965cf0`.
- Public documentation/recovery closeout begins. Recovery r10 remains OPEN until public docs, private `profile/taxo` and a new 10-document Drive checkpoint are synchronized/read back.
- Issue #290 remains OPEN for later incremental extractions. By version rule the next code revision is 10.27-r1, but it must not start before r10 recovery CLOSED / COMPLETE.

## 01.12.2026 — 10.26-r10 recovery fully closed

- Public multilingual docs/recovery PR #758 merged as `0a3c2d1d7371b0e38a36257f2ca34ce54c94fed6`.
- Private `profile/taxo` recovery/history anchor: `ee18b00f7912a665763b02b55dd6f3ef644998e5`.
- Drive checkpoint `31_CURRENT_DOCS_2026-12-01_10.26-r10_TEST` / `1KUB1DSjLaEl2c-69XPXl8HyUNuoKVz3B` contains exactly 10 standard recovery documents.
- First validation was not accepted because stale WORKLOG and TAXO_PROFILE copies were detected; stale CHECKPOINT/RELEASE_INDEX/DOCUMENT_STORAGE copies were also reconciled.
- Repeated full 10/10 read-back PASS: all documents readable; version-bearing copies confirm r10 exact source `8fd14f9a1fea053176e7d71422e79eb95cea7b90`, publisher #46639423269 and Stable/Latest r4; START_HERE is version-neutral.
- Recovery r10 is CLOSED / COMPLETE. Stable/Latest remains v10.26-r4. No 10.27-r1 code was started.
- Next: new chat, fresh live reconciliation, Issue #290, 10.27-r1, one small behavior-preserving architecture extraction.


## 01.12.2026 — 10.27-r1: second architecture extraction / Current Test

- Recovery started from fully closed r10: public main `1ebeac8472fb21fad6676a66a31f86ae1599f351`, private `ee18b00f7912a665763b02b55dd6f3ef644998e5`, Stable r4, Current Test r10, Drive r10 checkpoint 10/10 PASS.
- Fresh Issue #290 inventory: `main.py` 15,617 lines; `personnel_v91.py` 3,817; `correspondence_ui.py` 2,415; `document_catalog_ui.py` 2,026; `tachograph.py` 1,581.
- Selected one small behavior-preserving slice: `waybill_date_range_label` + `waybill_time_label` moved to `src/taxo/waybill_datetime.py`.
- Old `main.<function>` names remain available by import/re-export. No DB/schema/plan-fact/storage/user-data/business behavior change. Route-schedule parser extraction was deliberately deferred because it still depends on shared `time_to_minutes`.
- `main.py` reduced 15,617 → 15,597 lines; regression locks ownership and no-growth budget 15,597.
- PR #761 merged as immutable product source `2aed24532792c5c94a6a235ab69961891f1e30da`.
- Exact-source CI: START #46646174114 — 1839/1839 PASS; Windows #46646174016; Win7 #46646173968; macOS Intel/ARM #46646173956 — SUCCESS; Defender/integrity PASS.
- Guarded trigger PR #762 merged as `76a201062279bdb482a89131d122304981fca2e7`; publisher #46648148140 — SUCCESS.
- [v10.27-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1) published prerelease=true with exactly 8 canonical assets, exact tag target `2aed24532792c5c94a6a235ab69961891f1e30da`.
- Stable/Latest remains [v10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4).
- Recovery r1 is OPEN until public docs, private `profile/taxo` and a new 10-document Drive checkpoint are synchronized/read back.
- Next free code revision after recovery closeout is 10.27-r2; do not start it before CLOSED / COMPLETE.


## 01.12.2026 — 10.27-r1 recovery Drive checkpoint verified; final status marker

- Public multilingual docs/recovery PR #763 merged as `363b9a8aecd79494715f095e65d74f4ac845b5f5`.
- Private `profile/taxo` synchronized and recovery checkpoint closed in `8099b7bf5743486425122e584a6315672bf93cf9`.
- Created Drive checkpoint `31_CURRENT_DOCS_2026-12-01_10.27-r1_TEST` / `1FdndgPnBIw_iVXYxJo723HLEWT1RWLmb` under the established Taxo recovery parent.
- Folder contains exactly 10 standard recovery documents: WORKLOG, TAXO_PROFILE, CHECKPOINT_CURRENT, PROJECT_STATE, HANDOFF_CURRENT, DOCUMENT_STORAGE_AND_AI_CLASSIFICATION, RELEASE_INDEX, PRODUCT_STATUS, README, START_HERE.
- First complete 10/10 read-back PASS: all files readable; version-bearing copies confirm Current Test `v10.27-r1`, exact source `2aed24532792c5c94a6a235ab69961891f1e30da`, publisher #46648148140 and Stable/Latest `v10.26-r4`; START_HERE is version-neutral by design.
- This final public status-marker changes only HANDOFF_CURRENT / PROJECT_STATE / CHECKPOINT_CURRENT / WORKLOG. Product/tag/assets and Stable are unchanged.
- After merge, these changed public docs are refreshed in the same Drive folder, TAXO_PROFILE remains from final private anchor, and the folder is read back again 10/10.
- No 10.27-r2 product work was started.


## 01.12.2026 — v10.27-r1 promoted to Stable/Latest by owner decision

- Owner explicitly accepted v10.27-r1 for Stable.
- Promotion branch updated the Stable marker and synchronized README/documentation/localizations; no product code, tag target, release workflow or asset bytes were changed.
- First promotion CI exposed 16 historical tests that hard-coded Stable r4. Only their `.release/stable-current` expectations were updated to r1; historical r4 business/data fixtures were left intact.
- Final promotion branch `4c44eda9baa384befdd58b1fa02c8a6ccfdb747e`: START #46680971367 — SUCCESS; Windows #46680971292 — SUCCESS; Win7 #46680971386 — SUCCESS; macOS #46680971237 — SUCCESS; Windows/Win7 Defender and integrity — PASS.
- PR #765 merged to main as `0f08c573dbc8f03848573f6bd8e518304c6a33b2`.
- Stable publisher #46683654237 — SUCCESS.
- Live release read-back: v10.27-r1 is prerelease=false, draft=false and GitHub Latest; immutable tag target remains `2aed24532792c5c94a6a235ab69961891f1e30da`; all 8 existing asset IDs/digests are unchanged.
- Previous Stable v10.26-r4 remains rollback.
- Public README and current documentation were synchronized; public README translations remain UA/EN/DE/ES/FR/KO/JA. Runtime UI remains Ukrainian; Windows installer UA/EN.
- Created Drive folder `32_CURRENT_DOCS_2026-12-01_10.27-r1_STABLE` / `1z0BTgch6kFWJyEJRxiltEgLV1MtVCMZs`.
- Stable closeout remains OPEN until private profile/history and exactly 10 Drive recovery documents are populated/read back.
- No 10.27-r2 product work started.


## 01.12.2026 — v10.27-r1 Stable recovery first-pass CLOSED / COMPLETE

- Public closeout foundation PR #766 merged as `b6d49f13ed69355397c3f2a4d24851d101606dfc`.
- Private profile/history final Stable anchor: `1fa72d8b952b1f6b7b2276fe048704b4e3092bd9`.
- Drive checkpoint `32_CURRENT_DOCS_2026-12-01_10.27-r1_STABLE` / `1z0BTgch6kFWJyEJRxiltEgLV1MtVCMZs` contains exactly 10 standard recovery documents.
- First full 10/10 read-back PASS: every document readable; all version-bearing copies confirm Stable/Latest r1 and exact product source `2aed24532792c5c94a6a235ab69961891f1e30da`; START_HERE is version-neutral.
- Stable recovery marked CLOSED / COMPLETE. After this final public status-marker merge, refresh the changed public recovery docs and TAXO_PROFILE in the same folder and repeat 10/10 read-back as final mirror verification.
- No 10.27-r2 product work started.


## 01.12.2026 — 10.27-r2 architecture extraction published
- Recovery started from fully closed Stable r1, public main `46c7e0c51a4fd5186c88ef14fcb6acb032b0f65c`.
- Fresh Issue #290 inventory: main.py 15,597 lines. Route parser was rechecked but still shared `time_to_minutes`, so it was not moved and time logic was not duplicated.
- Selected smaller behavior-preserving slice: `parse_attestation_period` + `format_attestation_period` → `src/taxo/attestation_period.py`.
- `main.py` reduced 15,597 → 15,579. Compatibility `main.<function>` remains.
- Candidate CI exposed hard-coded r1 current-version expectations. They were synchronized without changing the Stable r1 boundary; one accidental adjacent Stable expectation was caught and restored before acceptance.
- PR #768 merged as exact product source `689813d2faa67a8e46a6f1c25e696841d9fa2a4a`.
- Exact-source proof: START #46703479214 — 1843/1843 PASS; Windows #46703478995; Win7 #46703478956; macOS #46703479192 — SUCCESS; Windows/Win7 Defender + integrity PASS.
- Release trigger PR #770 merged as `845961f1ea632b597df01f778eb1b9fc8ae0cc4f`; publisher #46706005312 SUCCESS.
- `v10.27-r2` published prerelease=true with exactly 8 canonical assets and tag target `689813d2faa67a8e46a6f1c25e696841d9fa2a4a`. Stable/Latest remains `v10.27-r1`.
- Owner set next priority: full runtime/installer/current-doc localization for uk/en/de/es/fr/ko/ja plus zh-CN; tracked as Issue #769.
- Recovery r2 remains OPEN until public docs, private profile and Drive 10/10 are synchronized and read back.


## 01.12.2026 — 10.27-r2 recovery first-pass CLOSED / COMPLETE

- Public recovery/docs PR #771 merged as `275d290e1e881481957d98dfe0943b5833c15caa`.
- Private profile/history anchor: `68568c6ea4f5a2d19d5be25a14ab6103c56f3278`.
- Drive checkpoint `33_CURRENT_DOCS_2026-12-01_10.27-r2_TEST` / `1j9NQhAzW5K26_qXbtMD8n32YpO1BrCz9` contains exactly 10 standard recovery documents.
- First full 10/10 read-back PASS: every document readable; version-bearing copies confirm Current Test `v10.27-r2`, exact product source `689813d2faa67a8e46a6f1c25e696841d9fa2a4a`, publisher #46706005312 and Stable/Latest `v10.27-r1`; START_HERE is version-neutral.
- After this final public status-marker merge, refresh the changed public recovery docs and TAXO_PROFILE in the same Drive folder and repeat 10/10 before starting localization r3.


## 2026-12-02 — 10.27-r3 localization CI recovery

- PR #773 localization pass continued after chat input-stream interruption; live GitHub remained the source of truth.
- Restored the localization catalog test contract, kept the existing `main.py` no-growth limit, and reduced the previously reported visible UI localization residue from 47 known literals with safe phrase-level and explicit dynamic-value localization.
- Dynamic user/business values remain canonical: names, identifiers, dates, vehicle data and stored database values are not translated or rewritten.
- Stable remains `10.27-r1`; `10.27-r3` remains a test candidate until START + Windows + Win7 + macOS checks are green.


## 02.12.2026 — 10.27-r3 localization Test published
- Issue #769 localization product merged through PR #773 as exact immutable source `4a13bae3ef4790f01ae65e8da0717d7ea014aac7`; final green PR tree and merged tree are identical.
- Runtime UI, persistent language selector, Windows/Win7 installer and current docs support uk/en/de/es/fr/ko/ja/zh-CN.
- Localization remains display-only: persisted canonical business values, schema, plan/fact, user data and files are not translated or migrated. Arbitrary entity/user text is excluded from phrase translation. Official Ukrainian output forms remain Ukrainian.
- Exact-source checks: START #46957941240 — 1875/1875 PASS; Windows #46957941216; Win7 #46957941325; macOS #46957941162 — SUCCESS; Windows/Win7 Defender and integrity PASS.
- Initial publisher attempts failed before release creation only because GitHub artifact storage returned HTTP 503 `Egress is over the account limit` for macOS artifacts.
- Maintenance PR #776 merged as `c6df0135662f4bf745a408daf6395e3690a21c31`: bounded per-artifact retries + explicit exact-product-source selection; product bytes/source unchanged.
- Final release trigger PR #777 merged as `0b0006ab80b1c8717afb8ee7343c6053c6325b59`. One PR Win7 check retry was needed only because Defender signature update on the hosted runner hit transient install/network errors; retry on the same SHA passed regression, Defender and integrity.
- Publisher #46969384618 SUCCESS.
- [v10.27-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r3) is prerelease=true, draft=false, exact tag target `4a13bae3ef4790f01ae65e8da0717d7ea014aac7`, exactly 8 canonical assets with GitHub SHA-256 digests.
- Stable/Latest remains [v10.27-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1), exact target `2aed24532792c5c94a6a235ab69961891f1e30da`.
- Recovery r3 remains OPEN until public docs merge, private `profile/taxo`, canonical Drive folder `34_CURRENT_DOCS_2026-12-02_10.27-r3_TEST` exactly-10 population and repeated 10/10 read-back are complete.

## 03.12.2026 — 10.27-r3 recovery CLOSED / COMPLETE

- Live reconciliation confirmed PR #778 merged as `210b57791f4dad72fcef68d27d7d4b4f96d80107`; START, Windows, Windows 7 and macOS checks are SUCCESS.
- Stable/Latest remains `v10.27-r1`; Current Test remains `v10.27-r3`, exact immutable product source `4a13bae3ef4790f01ae65e8da0717d7ea014aac7`, 8 canonical assets.
- Private recovery anchor: `4a109d9d8bc13d8605f3c96e1b284945ab7a895a`.
- Canonical Drive checkpoint `34_CURRENT_DOCS_2026-12-02_10.27-r3_TEST` / `11WCWiHYiZDiOA7uOOLBgMdwMQydCNAEj` contains exactly 10 standard recovery documents.
- Full first read-back 10/10 PASS. TAXO_PROFILE was then refreshed from the synchronized private branch, and the repeated full read-back also passed 10/10.
- All ten Drive documents are readable and semantically match their current public/private sources; version-bearing copies confirm r3 exact source and Stable r1. START_HERE remains version-neutral.
- Recovery `10.27-r3 TEST` is CLOSED / COMPLETE. No Stable promotion and no post-r3 product code occurred in this closeout.

## 03.12.2026 — 10.27-r4 candidate: active-order guard for order participants

- Started from fully closed r3 recovery main `9f10ce0b356a8d5100325e66bc1c4f5a25c8d905`; Stable/Latest remains `v10.27-r1`.
- Fresh Issue #553/#556 audit confirmed existing coverage for participant/vehicle add, search-selection persistence, role/note edit, remove, reopen, preview, DOCX/PDF/JPG and backup→restore.
- Remaining defect: an already-open «Змінити роль / примітку» dialog could save into its original order after the register active order changed.
- r4 adds an active-order check immediately before save. A stale dialog refuses the write, keeps the original participant row unchanged and asks the user to reopen editing.
- Added live UI regression and 8-language display translation for the new message.
- Candidate identity synchronized to `10.27-r4`; `.release/stable-current` remains `10.27-r1`.
- Full START/Windows/Win7/macOS candidate CI is required before merge; no Stable promotion is implied.

## 03.12.2026 — 10.27-r4 Test published

- Started from fully closed r3 recovery main `9f10ce0b356a8d5100325e66bc1c4f5a25c8d905`; Stable/Latest remained `v10.27-r1`.
- Fresh Issue #553/#556 audit confirmed the existing participant/vehicle path already covers add, cumulative search selection, role/note edit, remove, reopen, preview, DOCX/PDF/JPG and backup→restore.
- r4 fixes the remaining stale-edit risk: before saving role/note, Taxo re-checks the active order. If the register moved to another order while the edit dialog remained open, the old dialog refuses the write and tells the user to reopen it.
- Live UI regression proves the original participant role/note remain unchanged after an active-order switch. The new visible message is available in all 8 display locales.
- Candidate PR #780 passed START/Windows/Win7/macOS and merged as exact immutable product source `10ee33ff66d8f79757ab40291ea7f709951421bb`.
- Exact-source checks: START #47072541871 — 1876/1876 PASS; Windows #47072541751; Win7 #47072542166; macOS #47072541783 — SUCCESS; Windows/Win7 Defender + integrity PASS.
- Release-trigger PR #781 merged as `d32857b2b3fcf044d7a898b815893cac6db098e0`.
- Publisher #47074674630 SUCCESS.
- `v10.27-r4` live read-back: prerelease=true, draft=false, exact target `10ee33ff66d8f79757ab40291ea7f709951421bb`, exactly 8 canonical assets with GitHub SHA-256 digests.
- Stable/Latest remains `v10.27-r1`; no Stable promotion occurred.
- Issue #553 remains OPEN because its acceptance rule requires manual owner acceptance.
- Recovery r4 remains OPEN until public docs, private `profile/taxo` and a new 10-document Drive checkpoint are synchronized and repeatedly read back.

## 03.12.2026 — 10.27-r4 recovery CLOSED / COMPLETE

- Public recovery/docs PR #782 merged as `5c9848e192cfe77f7ac2001ac1a710c3bb332e40` after final START/Windows/Win7/macOS SUCCESS.
- Stable/Latest remains `v10.27-r1`; Current Test remains `v10.27-r4`, exact immutable product source `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 canonical assets.
- Private recovery anchor: `30afb85b4d0132e6497e1a642e7a782dc951cebd`.
- Canonical Drive checkpoint `35_CURRENT_DOCS_2026-12-03_10.27-r4_TEST` / `1K17r2NQjjY8XN8TaBYPwEUuCXAfuI0Yk` contains exactly 10 standard recovery documents.
- Full first read-back 10/10 PASS. TAXO_PROFILE was refreshed from private `profile/taxo`; repeated full read-back also passed 10/10.
- Recovery `10.27-r4 TEST` is CLOSED / COMPLETE. Final same-folder refresh after this public closeout is mirror verification only.
- No Stable promotion and no post-r4 product code occurred in this closeout.

## 03.12.2026 — v10.27-r4 promoted to Stable/Latest

- Owner explicitly approved the existing `v10.27-r4` release for Stable/Latest.
- Promotion PR #784 passed START/Windows/Win7/macOS and merged as `273dc268c8b40fee2362060bd96ede66644fc2e3`.
- Publisher #47096686322 SUCCESS. Live release read-back: `v10.27-r4` is prerelease=false, draft=false, GitHub Latest; exact immutable target remains `10ee33ff66d8f79757ab40291ea7f709951421bb`.
- The same 8 asset IDs and SHA-256 digests were preserved; no rebuild, tag move or product-source change.
- `.release/stable-current = 10.27-r4`; `.release/full-current = 10.27-r4`.
- Previous Stable / rollback is `v10.27-r1`.
- Issue #553 closed as completed because the owner explicitly accepted r4 via Stable promotion.
- Public README/current documentation synchronization in all 8 project languages follows; Stable recovery remains OPEN until private profile/history and a separate exactly-10 Drive checkpoint pass repeated 10/10 read-back.

## 03.12.2026 — Stable r4 public documentation synchronization complete

- Live Stable/Latest is `v10.27-r4`, exact immutable source `10ee33ff66d8f79757ab40291ea7f709951421bb`; publisher #47096686322 SUCCESS; existing 8 asset IDs/SHA-256 unchanged.
- Current public README, product/system/storage/admin/user/operations/personnel/reports/tachograph/troubleshooting/quick-start/release/recovery documentation is synchronized to Stable r4.
- Top-level and nested README, PRODUCT_STATUS and Quick Start trees are synchronized for uk/en/de/es/fr/ko/ja/zh-CN.
- Historical release notes, architecture inventories and prior recovery records remain historical and were not rewritten as current state.
- Issue #553 is CLOSED / completed after explicit owner acceptance.
- Stable recovery remains OPEN only for private profile/history + separate exactly-10 Drive Stable checkpoint and repeated 10/10 read-back.

## 03.12.2026 — Stable 10.27-r4 recovery CLOSED / COMPLETE

- Public Stable docs/recovery foundation merged as `46b65366ab7213a41a065a6f00f365f65710273b`.
- Private recovery anchor: `288704c0eeb27b745552e5c4603837aafbf4eec3`.
- Drive checkpoint `36_CURRENT_DOCS_2026-12-03_10.27-r4_STABLE` / `1-5sVQtpDVX5-XGcg2f8AjuT2s8ocv4z0` contains exactly 10 standard documents.
- Full first 10/10 read-back PASS. TAXO_PROFILE was refreshed from private `profile/taxo`; repeated full read-back also passed 10/10.
- Stable recovery `10.27-r4` is CLOSED / COMPLETE. Final same-folder refresh after this public closeout is mirror verification only.
- No 10.27-r5 product code occurred during closeout.

## 03.12.2026 — maintenance: Issue #251 docs-only CI scope

- Fresh evidence: docs/recovery PR #785 changed only documentation but still ran START, Windows, Windows 7 and macOS full workflows.
- Root cause in workflow triggers: `docs/releases/**` was explicitly re-enabled after `!docs/**`; Windows PR classifier also excluded `docs/releases/**` from docs-only classification.
- Maintenance branch `maintenance/ci-docs-only-r1` removes release notes/index from heavy START/Win7/macOS triggers.
- Windows PR check remains present for every PR, but all heavy product/build/security steps stay skipped when the changed files are only root documentation or `docs/**`; multilingual documentation verification still runs and now explicitly includes zh-CN.
- Workflow/build/security/test changes remain product-sensitive and still trigger full platform CI.
- Added `tests/test_ci_docs_only_scope.py` to prevent release docs from silently re-enabling heavy builds.
- No Taxo product version, product source, schema, plan/fact, user data or Stable/Latest marker is changed by this maintenance slice.

## 03.12.2026 — 10.27-r5: P-5 filename scope / Issue #164

- Після повного Stable r4 recovery виконано fresh live backlog audit. #562 і #246 уже фактично реалізовані/закриті; #556 лишається широким manual UI audit, тому для r5 взято один конкретний незакритий UX gap з #164.
- Підтверджено: «Табель П-5» має два режими вибірки — «Тільки активні працівники» та всі працівники — але обидва пропонували однакове ім'я `Табель_П5_YYYY_MM.pdf/.xlsx`.
- Новий `src/taxo/personnel_p5_filename.py` формує `Табель_П5_YYYY-MM_активні-працівники.*` або `Табель_П5_YYYY-MM_усі-працівники.*`.
- `personnel_v91.py` лише викликає helper; нову логіку не додано в `main.py`.
- Зміст П-5, plan/fact, DB/schema/storage/backup та режим active-only не змінюються.
- Додано regression `tests/test_v10_27_r5_p5_filename_scope.py`; candidate identity = `10.27-r5`, `.release/full-current = 10.27-r5`, Stable boundary лишається `.release/stable-current = 10.27-r4`.
- PR #789 — product candidate. Цей запис навмисно без `[skip ci]`, щоб exact final head пройшов START/Windows/Win7/macOS перед merge/release.

### 10.27-r5 — first CI correction

- First exact-head START run #47132988948 reached the full regression suite and failed only on 57 legacy version-identity guards that still treated `10.27-r4` as the current candidate.
- No P-5 behavior failure was reported.
- Those guards were synchronized so current `APP_VERSION` / `VERSION.txt` / `.release/full-current` expectations are `10.27-r5`, while every `.release/stable-current` boundary remains `10.27-r4`.
- No tests were removed or weakened; the next exact-head CI reruns the same full regression and platform/security gates.

## 03.12.2026 — 10.27-r5 Current Test published

- Bounded Issue #164 slice: P-5 filename now distinguishes active-only vs all-employees and includes YYYY-MM.
- Product PR #789 merged as `a1032921903ad47d95474209e4810b6942b3aa9a`; exact product source `5555ec71fd1b08a01b68e0bc66e812448451933d`.
- Exact PR-head START/Windows/Win7/macOS SUCCESS; no P-5 behavior regression.
- Release-trigger #790 merged as `d675c836b4286029a6f846bc3fd960ff464d8b05`.
- Publisher #47139184537 SUCCESS.
- Live `v10.27-r5`: prerelease=true, draft=false, exact target `5555ec71fd1b08a01b68e0bc66e812448451933d`, exactly 8 canonical assets.
- Stable/Latest remains `v10.27-r4`.
- Recovery r5 is OPEN until public docs, private profile/history and separate exactly-10 Drive checkpoint pass repeated/final 10/10 read-back.

## 03.12.2026 — 10.27-r5 public docs/recovery synchronization ready

- Live Current Test: `v10.27-r5`, exact product source `5555ec71fd1b08a01b68e0bc66e812448451933d`, 8 canonical assets, prerelease=true; publisher #47139184537 SUCCESS.
- Stable/Latest remains `v10.27-r4`.
- Public current-state README, product/release/recovery indexes, P-5 personnel/report guides and uk/en/de/es/fr/ko/ja/zh-CN README/PRODUCT_STATUS trees are synchronized to the r5 Test state.
- Historical r1-r4 release/recovery records remain historical and are not rewritten as current.
- Recovery remains OPEN until private profile/history + separate exactly-10 Drive r5 TEST checkpoint pass first/repeated/final 10/10 read-back.

## 03.12.2026 — 10.27-r5 recovery CLOSED / COMPLETE

- Public docs/recovery foundation: `79d3ee4d921f06892d26e5b99ca3994b6052d4d6`.
- Private profile close anchor: `74ea71c6de3fd15e126aa85b6ec5d318872a7952`.
- Drive checkpoint `37_CURRENT_DOCS_2026-12-03_10.27-r5_TEST` / `1pPJ0Z36Yp2wyfxnFOex0_BEWitdog9Xn` contains exactly 10 standard documents.
- First full 10/10 read-back PASS; after TAXO_PROFILE refresh, repeated full 10/10 read-back PASS.
- Current Test remains `v10.27-r5`, exact source `5555ec71fd1b08a01b68e0bc66e812448451933d`, 8 assets; Stable/Latest remains `v10.27-r4`.
- Final same-folder refresh after this public closeout is mirror verification only.
- No next product revision started during recovery closeout.

## 03.12.2026 — 10.27-r6 candidate identity finalized

- Після fully CLOSED / COMPLETE recovery r5 продовжено Issue #556 одним вузьким UI slice.
- `src/taxo/order_entities_ui.py`: picker hint і identity у edit-dialog динамічно підлаштовують wraplength під фактичну ширину контейнера.
- Live Tk regression перевіряє picker на 760×520 і edit-dialog на 520×240; основні кнопки лишаються видимими в межах вікна.
- Pre-version head `a46a4e361132ddf6844e85d4120450cd746822ce` пройшов START/Windows/Win7/macOS SUCCESS.
- Усі current-version guards синхронізовані на `10.27-r6`; Stable/Latest лишається `v10.27-r4`.
- DB/schema/business logic/storage/official forms не змінюються; нової логіки в `main.py` немає.

## 03.12.2026 — 10.27-r6 candidate CI guard correction

- First versioned candidate START reached the full regression suite and found 10 legacy version-allowlist assertions that still stopped at `Version: 10.27-r5`.
- No functional/UI regression failed.
- Those 10 allowlists were extended to current `Version: 10.27-r6`; historical identities and test names remain unchanged.
- Full exact-head CI is rerun now; merge remains blocked until START/Windows/Win7/macOS are all green.

## 03.12.2026 — 10.27-r6 Current Test published

- Bounded Issue #556 slice: dynamic wrap in order participant/vehicle picker and edit-dialog identity for narrow windows.
- Product PR #793 merged as `92d6c7fa575ca40d771bb85f636ec21d7df530a1`; exact immutable product source `5bf5b40001dc24d09600c4b0af9085038494cc64`.
- Exact product head: START **1888/1888 PASS**; Windows/Win7/macOS SUCCESS; security/integrity gates PASS.
- Release-trigger #794 merged as `270fd2069c00868edba0147bc707e279cb1ff034`; publisher #47151689394 SUCCESS.
- Live `v10.27-r6`: prerelease=true, draft=false, exact target `5bf5b40001dc24d09600c4b0af9085038494cc64`, exactly 8 canonical assets.
- Stable/Latest remains `v10.27-r4`.
- Issue #556 remains OPEN for the wider/manual DPI/navigation acceptance line.
- Recovery r6 is OPEN until public/private/Drive repeated/final 10/10 closeout.

## 03.12.2026 — 10.27-r6 public documentation synchronization complete

- Live Current Test is `v10.27-r6`, exact immutable source `5bf5b40001dc24d09600c4b0af9085038494cc64`, 8 canonical assets, prerelease=true; publisher #47151689394 SUCCESS.
- Exact product PR head passed START **1888/1888**, Windows, Windows 7 and macOS; platform/security boundaries remain unchanged.
- r6 scope is UI-only: dynamic wrapping and primary-button reachability in **Накази → Учасники / ТЗ** at narrow window sizes; DB/schema/business/storage/output forms unchanged.
- Current README/product/release/recovery/operations documentation is synchronized to r6.
- Top-level and nested status documentation for uk/en/de/es/fr/ko/ja/zh-CN now reports r6 as Current Test.
- Issue #556 remains OPEN for the broader manual DPI/navigation acceptance line.
- Recovery r6 remains OPEN until private profile/history and a separate exactly-10 Drive checkpoint pass first/repeated/final 10/10 read-back.

## 03.12.2026 — 10.27-r6 recovery CLOSED / COMPLETE

- Public docs/recovery foundation: `ebe12b1cae342221bf5c73feef5e42e86f5759e6`.
- Private recovery anchor: `2a8584a287a7526ccb5630e32356e935442a1a66`.
- Drive checkpoint `38_CURRENT_DOCS_2026-12-03_10.27-r6_TEST` / `1bchkjihjLfkRxN4PEHGLBmiB7mgQj5fO` contains exactly 10 standard documents.
- First full 10/10 read-back PASS; after TAXO_PROFILE refresh, repeated full 10/10 read-back PASS.
- Current Test remains `v10.27-r6`, exact source `5bf5b40001dc24d09600c4b0af9085038494cc64`, 8 assets; Stable/Latest remains `v10.27-r4`.
- Final same-folder refresh after this public closeout is mirror verification only.
- No r7 product code occurred during recovery closeout.

## 03.12.2026 — 10.27-r7 Current Test published

- Bounded Issue #164 slice: vehicle-document status report filenames now encode date + vehicle scope + status scope, preventing collisions between the four filter combinations.
- Product PR #797 final head `433542e47398319117b21047a2d5e0ceb9a6819b` passed START **1892/1892**, Windows, Win7 and macOS.
- Product PR #797 merged as `f63c9fbf7530e562c60bd1cd9499aa4d531bb27f`; PR head and merge source share identical tree `b58d4c2fcab22e4d6c7b38d247e8aa8e30bbe424`.
- Merge-source push START/Windows/Win7/macOS also SUCCESS; release target is therefore the verified merge source `f63c9fbf…`.
- Release-trigger #798 merged as `bb9db295f87788ec6e1afa5b0b27d4b91fc3c80e`; publisher #47165097397 SUCCESS.
- Live `v10.27-r7`: prerelease=true, draft=false, exact target `f63c9fbf7530e562c60bd1cd9499aa4d531bb27f`, exactly 8 canonical assets.
- Stable/Latest remains `v10.27-r4`.
- Report contents/filters, DB/schema/business/storage/backup and official Ukrainian output forms are unchanged.
- Recovery r7 is OPEN until public/private/Drive repeated/final 10/10 closeout.

## 03.12.2026 — 10.27-r7 public documentation synchronization ready

- Live Current Test: `v10.27-r7`, exact immutable source `f63c9fbf7530e562c60bd1cd9499aa4d531bb27f`, 8 canonical assets, prerelease=true; publisher #47165097397 SUCCESS.
- Final PR head `433542e47398319117b21047a2d5e0ceb9a6819b` passed START **1892/1892**, Windows, Win7 and macOS; merge source has identical product tree and its push matrix also passed.
- r7 is a bounded Issue #164 UX slice: vehicle-document report filenames encode date + vehicle scope + status scope, preventing collisions across all four filter combinations; report contents/filters and DB/schema/business/storage remain unchanged.
- Current README/product/release/recovery docs and uk/en/de/es/fr/ko/ja/zh-CN status trees are synchronized to r7.
- The reports guide in all 8 project languages documents the new filename contract.
- Recovery remains OPEN until private profile/history + separate exactly-10 Drive r7 TEST checkpoint pass first/repeated/final 10/10 read-back.

## 03.12.2026 — 10.27-r7 recovery CLOSED / COMPLETE

- Public docs/recovery foundation: `faa86bcf68c3b9ed30b169499d0d6acf8f5ab5e5`.
- Private recovery anchor: `8242fc9362bbd25d8652328fbd380a5f02dd80a8`.
- Drive checkpoint `39_CURRENT_DOCS_2026-12-03_10.27-r7_TEST` / `1v4XaRakzWmKbJ6lIjKS-rybmZvS-WLuJ` contains exactly 10 standard documents.
- First full 10/10 read-back PASS; after TAXO_PROFILE refresh, repeated full 10/10 read-back PASS.
- Current Test remains `v10.27-r7`, exact source `f63c9fbf7530e562c60bd1cd9499aa4d531bb27f`, 8 assets; Stable/Latest remains `v10.27-r4`.
- Final same-folder refresh after this public closeout is mirror verification only. No r8 product code started during recovery closeout.

## 03.12.2026 — 10.27-r8 candidate identity started

- Fresh backlog audit після fully CLOSED / COMPLETE r7 recovery залишив #164 як активну автоматизовану UX-лінію; #556 лишається ширшим manual DPI/navigation acceptance.
- Виявлено конкретний filename gap у «Контроль №340 / баланс одного водія»: UI називає документ «Контроль №340», а default PDF був `Аналіз_340_<ПІБ>_YYYY_MM.pdf`.
- Bounded r8 slice змінює лише suggested filename на `Контроль_340_YYYY-MM_<ПІБ>.pdf`.
- Розрахунки, PDF content, DB/schema, plan/fact, storage/backup та official forms unchanged; нової логіки в `main.py` немає.
- Pre-version head `df25430fa85f910e58db40a174f42827722c9a18` пройшов START/Windows/Win7/macOS SUCCESS після виправлення лише test-harness import.
- Candidate identity synchronized to `10.27-r8`; Stable marker залишається `10.27-r4`.
- Exact candidate validation starts now; current-version guards may require mechanical synchronization, tests must not be removed or weakened.

## 03.12.2026 — 10.27-r8 final candidate validation

- Candidate identity is fully synchronized to `10.27-r8`; Stable marker remains `10.27-r4`.
- Control №340 default PDF filename contract is `Контроль_340_YYYY-MM_ПІБ.pdf`.
- Final docs formatting audit fixed a literal escaped newline in REPORTS_GUIDE; no product behavior changed.
- This commit intentionally triggers exact-head START/Windows/Win7/macOS validation. Merge/release only after the final head is green.

## 03.12.2026 — 10.27-r8 guard reconciliation complete

- Final-head START failure on `96dd4ae687e14a3cb345cca7b3c6cf0c9d4ad28e` was identity-only: 74 legacy current-version guards still expected `10.27-r7`; r8 feature tests did not identify a business-logic failure.
- The exact 74 failing test modules from the CI log were synchronized mechanically to current candidate `10.27-r8`; Stable marker expectations remain `10.27-r4`.
- A stale `Starting Taxo 10.27-r5...` launch echo in START.bat was aligned to r8.
- No feature assertion was removed or weakened; no DB/schema/business/storage change.
- This commit triggers a fresh full exact-head START/Windows/Win7/macOS validation.

## 03.12.2026 — 10.27-r8 reconciled tree ready for release validation

- Failed validation head `fe231193eac972423431e6a32581b0055fd1ce80` exposed only stale identity guards: 74 tests still expected r7, plus START had an old secondary `Starting Taxo 10.27-r5...` echo.
- Exactly the 74 failing modules from the CI log were mechanically synchronized to candidate r8; Stable expectations remain r4.
- START now has one consistent r8 identity.
- Feature assertions, report calculation logic, PDF contents, DB/schema/plan-fact/storage contracts and Stable marker were not weakened or changed.
- This commit is the final non-skip exact-head validation trigger after reconciliation.

## 03.12.2026 — 10.27-r8 Current Test published

- Bounded Issue #164 slice: «Контроль №340 / баланс одного водія» now suggests `Контроль_340_YYYY-MM_<ПІБ>.pdf`.
- Product PR #801 merged as exact immutable source `a1f2eb2a045e44a86e55f0e6cb83077bcf0bbd48`.
- Exact-source START/Windows/Win7/macOS SUCCESS.
- Release-trigger PR #802 merged as `b4c0ee8a2d2d5aa19ef70ac1761ebb5b0646f07d`; publisher #47188508045 SUCCESS.
- Live `v10.27-r8`: prerelease=true, draft=false, exact target `a1f2eb2a045e44a86e55f0e6cb83077bcf0bbd48`, exactly 8 canonical assets.
- Stable/Latest remains `v10.27-r4`.
- Calculations/PDF contents, DB/schema, plan/fact, storage/backup and official Ukrainian forms are unchanged.
- Recovery r8 is OPEN until public/private/Drive repeated/final 10/10 closeout.

## 03.12.2026 — 10.27-r8 public documentation synchronization ready

- Live Current Test: `v10.27-r8`, exact immutable source `a1f2eb2a045e44a86e55f0e6cb83077bcf0bbd48`, 8 canonical assets, prerelease=true; publisher #47188508045 SUCCESS.
- Exact-source START #47184439040 — **1892/1892 PASS**; Windows/Win7/macOS SUCCESS.
- r8 changes only the suggested Control №340 PDF filename to `Контроль_340_YYYY-MM_<ПІБ>.pdf`; calculations/PDF contents and data contracts are unchanged.
- Current README/product/release/recovery docs and uk/en/de/es/fr/ko/ja/zh-CN README/PRODUCT_STATUS/REPORTS_GUIDE trees are synchronized to r8.
- Historical release notes/recovery records remain historical.
- Recovery remains OPEN until private profile/history + separate exactly-10 Drive r8 TEST checkpoint pass first/repeated/final 10/10 read-back.

## 03.12.2026 — 10.27-r8 recovery CLOSED / COMPLETE

- Public docs/recovery foundation: `1ba795120eedcd535e176ddf0344887e15209036`.
- Private recovery anchor: `175bb3ad89ddb4ee265eb2289c0827e23866588b`.
- Drive checkpoint `40_CURRENT_DOCS_2026-12-03_10.27-r8_TEST` / `1vlsGKuD-RHSnUE-SgO1iktUU2Lk7eKpp` contains exactly 10 standard documents.
- First full 10/10 read-back PASS; after TAXO_PROFILE refresh, repeated full 10/10 read-back PASS.
- Current Test remains `v10.27-r8`, exact source `a1f2eb2a045e44a86e55f0e6cb83077bcf0bbd48`, 8 assets; Stable/Latest remains `v10.27-r4`.
- Final same-folder refresh after this public closeout is mirror verification only. No r9 product code started during recovery closeout.

## 03.12.2026 — 10.27-r9 candidate: human-readable simple schedule fallback

- After fully CLOSED / COMPLETE r8 recovery, Issue #164 continues with one bounded filename-only slice.
- `src/taxo/personnel_month_schedule_r8.py`: when a selected employee has no name, suggested simple-schedule filename now uses `працівник-<personnel_no>`; if both name and personnel number are absent, it uses `працівник-<Taxo employee_id>` instead of technical `ID-...`.
- Existing named-employee and multi-employee filename contracts are unchanged.
- Added regressions for personnel-number and Taxo-ID fallback.
- First r9 START reached all 1894 tests; feature tests passed. The only failures were legacy current-version guards still expecting r8. Those guards were synchronized to r9 without business-logic changes.
- Stable/Latest remains `v10.27-r4`; no DB/schema/plan-fact/storage/output-content change; Issue #164 remains OPEN for wider UX/report naming.


## 04.12.2026 — 10.27-r9 Test published; recovery started

- Product PR #805 merged as exact immutable source `4529ee2b3e8fee2b8a402ec3036882e30dca0efa`; START reached **1894/1894 PASS** and exact-source Windows/Win7/macOS matrix succeeded.
- Release-trigger PR #806 initially hit a transient Microsoft Defender signature-update timeout on its Win7 check; rerun of the same exact head passed regression, build, Defender and post-scan integrity without product-code changes.
- PR #806 merged as `4d050e525b5769396a1c97d3ece77c28bf6b9907`; publisher #47288274106 SUCCESS.
- Live `v10.27-r9`: prerelease=true, draft=false, exact target `4529ee2b3e8fee2b8a402ec3036882e30dca0efa`, exactly 8 canonical assets. Stable/Latest remains `v10.27-r4`.
- r9 slice: simple monthly schedule filename fallback for a single employee without ПІБ is human-readable: `працівник-<personnel_no>` or `працівник-<Taxo employee_id>`; named and multi-employee contracts unchanged.
- Public multilingual docs/recovery synchronization started. Next: merge docs foundation, synchronize private profile/history, create separate exactly-10 Drive r9 TEST checkpoint and complete first/repeated/final 10/10 read-backs. No r10 before closeout.


## 04.12.2026 — 10.27-r9 recovery reached final-mirror checkpoint

- Separate Drive checkpoint `41_CURRENT_DOCS_2026-12-04_10.27-r9_TEST` / `1j4FTX6PhD40Ci7PY58I-yMQs_HU98_tS` contains exactly 10 standard recovery documents.
- First full read-back passed 10/10 against current public/private sources.
- TAXO_PROFILE was refreshed from the private branch; repeated full read-back again passed 10/10.
- This public marker records the verified closeout state before the required same-folder final mirror. Stable/Latest remains `v10.27-r4`; Current Test remains `v10.27-r9` exact source `4529ee2b3e8fee2b8a402ec3036882e30dca0efa`.
- Final action only: refresh HANDOFF_CURRENT / PROJECT_STATE / WORKLOG / CHECKPOINT_CURRENT plus TAXO_PROFILE in the same Drive folder, then final mirror 10/10. No r10 before PASS.


## 04.12.2026 — 10.27-r9 recovery CLOSED / COMPLETE

- Final public recovery checkpoint PR #808 merged as `73b2a153d7a9338af700d9bc0cb3d6cee2b31c42` after docs-only validation SUCCESS.
- HANDOFF_CURRENT / PROJECT_STATE / WORKLOG / CHECKPOINT_CURRENT plus TAXO_PROFILE were refreshed in Drive checkpoint `41_CURRENT_DOCS_2026-12-04_10.27-r9_TEST`.
- Final same-folder mirror read-back passed **10/10**; folder remains exactly 10 standard documents and all copies semantically match their current public/private sources.
- Recovery `10.27-r9 TEST` is **CLOSED / COMPLETE**. Stable/Latest remains `v10.27-r4`; Current Test remains `v10.27-r9`, exact product source `4529ee2b3e8fee2b8a402ec3036882e30dca0efa`, 8 assets, prerelease=true.
- Next: fresh live backlog audit, then one narrow r10 functional slice. No big-bang rewrite; keep new logic out of `main.py`.


## 04.12.2026 — 10.27-r10 candidate: українська назва копії DOCX для редагування

- Після fully CLOSED / COMPLETE recovery r9 fresh live backlog audit вибрав один bounded slice Issue #164.
- До зміни candidate identity pre-version exact head `88fd5641092d7b86be84d951acc52400321307e1` пройшов START **1898/1898 PASS**, Windows, Windows 7 і macOS Intel/ARM; Defender/security gates PASS.
- `src/taxo/document_copy_filename.py`: людський suggested filename для копії підготовленого DOCX; відомий оригінал → `<stem>_копія-для-редагування.docx`, fallback → `Підготовлений_документ_копія-для-редагування.docx`.
- `document_catalog_ui.py` лише викликає малий helper; нову функціональну логіку в `main.py` не додано.
- DB/schema, snapshot/catalog/storage, DOCX content, plan/fact та Stable/Latest не змінені.
- Після green pre-version gate candidate identity механічно синхронізовано на `10.27-r10`; 104 legacy current-version guards оновлені без ослаблення feature assertions.


## 04.12.2026 — 10.27-r10 Test published; recovery started

- Fresh backlog audit selected one bounded Issue #164 filename-only slice after r9 recovery CLOSED / COMPLETE.
- Product PR #810 exact source `57a22e7a3456afb5763748b1daa9de6de986b0eb`: START 1899/1899 PASS; Windows, Win7, macOS Intel/ARM and Defender/security gates PASS.
- Release-trigger PR #811 merged as `9ad963bf9b9f694efd4caaa36f097b7f1bbb204c`; publisher #47354066832 SUCCESS.
- Live `v10.27-r10`: prerelease=true, draft=false, exact target `57a22e7a3456afb5763748b1daa9de6de986b0eb`, exactly 8 canonical assets. Stable/Latest remains `v10.27-r4`.
- r10 removes user-facing `_edit` / `Taxo_document_edit.docx` from editable prepared-DOCX copy filenames, using Ukrainian `копія-для-редагування` naming. Storage/content and business data are unchanged.
- Public multilingual docs/recovery synchronization started. No next revision before full recovery closeout.


## 04.12.2026 — 10.27-r10 recovery reached final-mirror checkpoint

- Separate Drive checkpoint `42_CURRENT_DOCS_2026-12-04_10.27-r10_TEST` / `1kUeRo3SQx5mLPMsvGhfiimUf9PcrYP3j` contains exactly 10 standard recovery documents.
- First full read-back passed 10/10 against current public/private sources.
- TAXO_PROFILE was refreshed from the private branch; repeated full read-back again passed 10/10.
- This public marker records the verified closeout state before the required same-folder final mirror. Stable/Latest remains `v10.27-r4`; Current Test remains `v10.27-r10` exact source `57a22e7a3456afb5763748b1daa9de6de986b0eb`.
- Final action only: refresh HANDOFF_CURRENT / PROJECT_STATE / WORKLOG / CHECKPOINT_CURRENT plus TAXO_PROFILE in the same Drive folder, then final mirror 10/10. No next product revision before PASS.


## 04.12.2026 — 10.27-r10 recovery CLOSED / COMPLETE

- Final public recovery checkpoint PR #813 merged as `61d0684d35432c70b3056f03cca488dcf3eb5442` after docs-only multilingual validation SUCCESS.
- HANDOFF_CURRENT / PROJECT_STATE / WORKLOG / CHECKPOINT_CURRENT plus TAXO_PROFILE were refreshed in Drive checkpoint `42_CURRENT_DOCS_2026-12-04_10.27-r10_TEST`.
- Required final same-folder mirror read-back passed **10/10**; folder remains exactly 10 standard documents and all copies semantically matched their current public/private sources at the closeout checkpoint.
- Recovery `10.27-r10 TEST` is **CLOSED / COMPLETE**. Stable/Latest remains `v10.27-r4`; Current Test remains `v10.27-r10`, exact product source `57a22e7a3456afb5763748b1daa9de6de986b0eb`, 8 assets, prerelease=true.
- Next: fresh live backlog audit, then one narrow product slice. No big-bang rewrite; keep new logic out of `main.py`.


## 04.12.2026 — 10.28-r1 candidate: читабельне ім’я підготовленого DOCX

- Після fully CLOSED / COMPLETE recovery 10.27-r10 fresh live backlog audit вибрав один bounded slice Issue #164.
- До зміни candidate identity pre-version exact head `30c414bc9abed9f0d2870ef4248007604a932749` пройшов START **1903/1903 PASS**, Windows, Windows 7 і macOS Intel/ARM; Defender/security gates PASS.
- `prepared_document_docx.suggested_docx_name` більше не додає останні 8 символів internal snapshot_id. Новий suggested filename: `<title>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx`; legacy/unparseable time має людський fallback `дата-невідома`.
- Обидва екрани експорту передають verified snapshot `created_at` та `edit_revision`; snapshot ID/provenance всередині документа, storage/catalog, DB/schema та DOCX content не змінені.
- Після green pre-version gate candidate identity механічно синхронізовано на `10.28-r1`; 105 legacy current-version guards оновлені без ослаблення feature assertions.


## 04.12.2026 — 10.28-r1 Test published; recovery started

- After 10.27-r10 recovery CLOSED / COMPLETE, fresh backlog audit selected one bounded Issue #164 filename-only slice.
- Product PR #815 exact source `170a7fa48aabf40c2707aca0d5c604034f62b1a8`: exact-source START 1904/1904 PASS; Windows, Win7, macOS Intel/ARM and Defender/security gates PASS.
- Release-trigger PR #816 merged as `654572ca4e2d9e16454a60ae2b91bcd751659669`; publisher #47368111404 SUCCESS.
- Live `v10.28-r1`: prerelease=true, draft=false, exact target `170a7fa48aabf40c2707aca0d5c604034f62b1a8`, exactly 8 canonical assets. Stable/Latest remains `v10.27-r4`.
- r1 removes internal snapshot ID from user-facing prepared-DOCX filenames and uses readable timestamp + edit revision; snapshot/provenance/content/storage remain unchanged.
- Public multilingual docs/recovery synchronization started. No 10.28-r2 before full recovery closeout.


## 04.12.2026 — 10.28-r1 recovery reached final-mirror checkpoint

- Separate Drive checkpoint `43_CURRENT_DOCS_2026-12-04_10.28-r1_TEST` / `1xOj2HknJN0jDUZZ4DRMEaFdZorL4Zo3j` contains exactly 10 standard recovery documents.
- First full read-back passed 10/10 against current public/private sources.
- TAXO_PROFILE was refreshed from the private branch; repeated full read-back again passed 10/10.
- This public marker records the verified closeout state before the required same-folder final mirror. Stable/Latest remains `v10.27-r4`; Current Test remains `v10.28-r1` exact source `170a7fa48aabf40c2707aca0d5c604034f62b1a8`.
- Final action only: refresh HANDOFF_CURRENT / PROJECT_STATE / WORKLOG / CHECKPOINT_CURRENT plus TAXO_PROFILE in the same Drive folder, then final mirror 10/10. No r2 before PASS.


## 04.12.2026 — 10.28-r1 recovery CLOSED / COMPLETE

- Required same-folder final Drive mirror after public checkpoint PR #818 passed **10/10**; folder remains exactly 10 standard recovery documents.
- Recovery `10.28-r1 TEST` is **CLOSED / COMPLETE**. Stable/Latest remains `v10.27-r4`; Current Test remains `v10.28-r1`, exact product source `170a7fa48aabf40c2707aca0d5c604034f62b1a8`, 8 assets, prerelease=true.
- Next: fresh live backlog audit, then one narrow 10.28-r2 slice. No big-bang rewrite; keep new logic out of `main.py`.


## 04.12.2026 — 10.28-r2 candidate: читабельне ім’я prepared PDF

- Після CLOSED / COMPLETE recovery 10.28-r1 fresh live backlog audit продовжив Issue #164 одним bounded filename-only slice.
- Початковий pre-version PR випадково синхронізував legacy identity guards на r2 до actual version bump, через що 100 тестів очікували r2 при фактичному r1. Branch був безпечно перебудований від live main, залишивши лише функціональний diff.
- Чистий pre-version exact head `fe37ed5b077434aac3ae07196c972016b18a5f6d` пройшов START **1905/1905 PASS**, Windows, Windows 7, macOS Intel/ARM та Defender/security gates.
- Функціональна зміна: suggested prepared PDF filename більше не містить внутрішні 8 символів document ID; використовується `<title>_YYYY-MM-DD_HH-MM-SS_редакція-N.pdf`, legacy timestamp fallback — `дата-невідома`.
- PDF content, controlled revision, snapshot/provenance, catalog/store/index, DB/schema, plan/fact і Stable/Latest не змінені.
- Після green pre-version gate candidate identity механічно синхронізовано на `10.28-r2`; legacy current-version guards повернуті без ослаблення feature assertions.


## 04.12.2026 — 10.28-r2 Test published; recovery started

- Fresh post-r1 backlog audit selected one bounded Issue #164 filename-only slice for prepared PDF.
- An early pre-version branch mistakenly changed 100 identity guards before actual version identity; branch was rebuilt from live main, leaving only the 2-file functional diff. Clean pre-version head `fe37ed5b077434aac3ae07196c972016b18a5f6d` passed START 1905/1905 + Windows/Win7/macOS/security.
- Candidate head `bf3be0aed6bf99c3433639e3d1fcd111c2f8c23c` passed all gates; PR #820 merged as exact immutable source `22b0a5c01f2945b8ce6716474295a01472d2b25a` with identical tree.
- Trigger PR #821 merged as `6df299eaa75643344c0fdc8259b3a26bfb82f72e`. Publisher #47385836304 attempt 1 raced exact-source Windows push-build and failed before publication; after that build succeeded, the same publisher attempt 2 succeeded.
- Live `v10.28-r2`: prerelease=true, draft=false, exact target `22b0a5c01f2945b8ce6716474295a01472d2b25a`, exactly 8 canonical assets. Stable/Latest remains `v10.27-r4`.
- r2 removes the internal ID fragment from prepared PDF suggested filenames and uses timestamp + `редакція-N`; content/storage/business data unchanged.
- Public multilingual recovery synchronization started. No r3 before CLOSED / COMPLETE.


## 04.12.2026 — 10.28-r2 recovery reached final-mirror checkpoint

- Separate Drive checkpoint `44_CURRENT_DOCS_2026-12-04_10.28-r2_TEST` / `1wxauEKo7mNp7Oi58IGXLEqF6cDO6uE9D` contains exactly 10 standard recovery documents.
- First full read-back passed 10/10 against current public/private sources.
- TAXO_PROFILE was refreshed from the private branch; repeated full read-back again passed 10/10.
- This public marker records the verified closeout state before the required same-folder final mirror. Stable/Latest remains `v10.27-r4`; Current Test remains `v10.28-r2` exact source `22b0a5c01f2945b8ce6716474295a01472d2b25a`.
- Final action only: refresh HANDOFF_CURRENT / PROJECT_STATE / WORKLOG / CHECKPOINT_CURRENT plus TAXO_PROFILE in the same Drive folder, then final mirror 10/10. No r3 before PASS.


## 04.12.2026 — 10.28-r2 recovery CLOSED / COMPLETE

- Final public recovery checkpoint PR #823 merged as `eac20ad56c3e73b0fbb05d142f18cfd9eefd5530` after docs-only multilingual validation SUCCESS.
- HANDOFF_CURRENT / PROJECT_STATE / WORKLOG / CHECKPOINT_CURRENT plus TAXO_PROFILE were refreshed in Drive checkpoint `44_CURRENT_DOCS_2026-12-04_10.28-r2_TEST`.
- Required final same-folder mirror read-back passed **10/10**; folder remains exactly 10 standard recovery documents and all copies semantically match their current public/private sources.
- Recovery `10.28-r2 TEST` is **CLOSED / COMPLETE**. Stable/Latest remains `v10.27-r4`; Current Test remains `v10.28-r2`, exact product source `22b0a5c01f2945b8ce6716474295a01472d2b25a`, 8 assets, prerelease=true.
- Next: fresh live backlog audit before one narrow 10.28-r3 slice. No big-bang rewrite; keep new logic out of `main.py`.


## 04.12.2026 — 10.28-r3 candidate: route schedule parser винесено з main.py

- Після CLOSED / COMPLETE recovery 10.28-r2 виконано fresh live backlog audit; нового чесного вузького filename-gap у поточних Save As шляхах не знайдено, тому Issue #164 штучно не розтягувався.
- Для Issue #290 обрано один behavior-preserving architecture slice: `time_to_minutes`, `parse_hhmm`, `ROUTE_POINT_TYPES`, `parse_route_schedule_text`, `route_schedule_to_text` винесено у чистий `src/taxo/route_schedule.py`.
- Старі `main.<name>` лишаються доступні через import/re-export; Tk, DB/schema, plan/fact, storage, файли користувача та UI/business behavior не змінені.
- `main.py`: 15 580 → 15 473 рядки; новий модуль не імпортує Tk або `main`.
- Чистий pre-version exact head `310b4320113a30d4c4e19b38adda027ae2f3eee6` пройшов START **1909/1909 PASS**, Windows, Windows 7, macOS Intel/ARM; Defender/integrity PASS.
- Лише після повністю green pre-version gate candidate identity механічно синхронізовано на `10.28-r3`; Stable/Latest лишається `v10.27-r4`.


## 04.12.2026 — 10.28-r3 published / recovery started

- Product PR #825 merged; exact immutable product source: `18a3109524e5ca935d05e89f65baf6f9171d1747`.
- Exact-source START **1912/1912 PASS**; Windows/Win7/macOS Intel/ARM SUCCESS; Windows/Win7 Defender + post-scan integrity PASS.
- Release-trigger PR #826 merged as `8d79a97e5ac0ffb81d7af3afaa80dcf455768555`.
- Publisher #47402635644 SUCCESS; `v10.28-r3` published as prerelease=true, draft=false, exact target `18a31095…`, exactly 8 canonical assets.
- GitHub Latest remains Stable `v10.27-r4`; no promotion was performed.
- Recovery closeout opened: public multilingual docs → private profile/history → Drive checkpoint №45 exactly 10 docs + repeated read-backs → final public marker → final/post-close Drive mirror.
- No 10.28-r4 product code before CLOSED / COMPLETE.

## 04.12.2026 — 10.28-r3 promoted to Stable/Latest

- Owner explicitly approved v10.28-r3 for Stable.
- Live Test release already existed on exact immutable product source `18a3109524e5ca935d05e89f65baf6f9171d1747` with 8 canonical assets and publisher #47402635644 SUCCESS.
- Promotion PR #829 merged as `628720b4567133e53ea97a3f184a0cf1fbc8c617`; publisher #47406626938 SUCCESS.
- Release read-back: v10.28-r3 prerelease=false, draft=false, GitHub Latest; tag target unchanged `18a3109524e5ca935d05e89f65baf6f9171d1747`; all 8 asset IDs/SHA-256 unchanged.
- Promotion initially exposed 23 historical tests hard-coded to stable marker 10.27-r4; only those release-boundary expectations were synchronized to 10.28-r3. Feature assertions/business code were not weakened or changed. Final promotion head passed START/Windows/Win7/macOS + Defender/integrity.
- Public complete docs sync started: README/status/release/recovery + all user/admin guides in all project languages. No product code change in docs closeout.


## 04.12.2026 — 10.28-r3 Stable recovery Drive checkpoint 46

- Separate Stable checkpoint created: `46_CURRENT_DOCS_2026-12-04_10.28-r3_STABLE` / `128xqwFDI6zr80hFmxIb84HCiQZt9-_Qp`; TEST checkpoint #45 was left historical and unchanged.
- Folder contains exactly 10 standard recovery documents.
- First full Google Drive read-back: **10/10 PASS** against current public/private sources.
- After TAXO_PROFILE was updated with checkpoint identity and refreshed in the same folder, repeated full read-back initially returned 9/10 because Google Docs left one separate trailing `.` paragraph.
- The artifact was deleted; repeated full read-back then passed **10/10** and folder count remained 10.
- Private profile/history anchor: `58849995ddbc7e3da391726b44cbe365a827425d`.
- Next: merge final public recovery checkpoint, refresh changed recovery copies + TAXO_PROFILE into the same folder, run final 10/10 mirror, then mark recovery CLOSED / COMPLETE.


## 04.12.2026 — 10.28-r3 Stable recovery CLOSED / COMPLETE

- Public final recovery checkpoint PR #831 merged as `b4ad5aaf2079e0f82fee16b68d65e1d5273bb37a`.
- Private recovery anchor: `44cc4c34dea0b99ba5ec219eef338a60a676e981`.
- Stable Drive checkpoint: `46_CURRENT_DOCS_2026-12-04_10.28-r3_STABLE` / `128xqwFDI6zr80hFmxIb84HCiQZt9-_Qp`; exactly 10 standard recovery documents.
- First full read-back: **10/10 PASS**.
- Repeated full read-back after TAXO_PROFILE refresh: **10/10 PASS**.
- Required same-folder final mirror after PR #831: **10/10 PASS**.
- Stable/Latest remains v10.28-r3, exact immutable product source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 unchanged assets, prerelease=false, GitHub Latest.
- Recovery CLOSED / COMPLETE. A post-close Drive refresh will mirror this CLOSED marker as an extra consistency safeguard; it does not reopen recovery.


### 2026-12-04 — старт 10.28-r4: duration-values extraction

- Fresh backlog audit після CLOSED / COMPLETE Stable 10.28-r3 обрав один bounded Issue #290 slice.
- Pre-version PR #833 виніс 7 helper-функцій тривалості у чистий `src/taxo/duration_values.py`; `main.py` 15 473 → 15 414.
- Pre-version exact head `27035616a618144f221750f7bae6c39b6355486b`: START 1918/1918 PASS; Windows/Win7/macOS Intel+ARM SUCCESS; Defender/integrity PASS.
- Окремий living-doc audit PR #834 merged as `9430bd56d649a3bdb75babfb23def2dc77224c4e`.
- Candidate 10.28-r4 створюється від цього свіжого main; Stable marker лишається 10.28-r3 до прямого рішення власника.


### 2026-12-04 — 10.28-r4 Test published; docs/recovery closeout started

- Product PR #835 merged as exact source `2e08336a507d2599d666b3354870964e8a7f40df`; candidate and merged trees are identical.
- Exact-source START #47423273125 — 1918/1918 PASS.
- Windows #47423273917 / Win7 #47423272451 / macOS #47423272629 — SUCCESS; Windows/Win7 Defender + post-scan integrity PASS.
- `v10.28-r4` published by #47425411982 as prerelease=true with exactly 8 canonical assets and exact tag target `2e08336a507d2599d666b3354870964e8a7f40df`.
- Stable/Latest remains `v10.28-r3`; stable marker was not moved.
- Input-stream interruption occurred after publisher trigger; live reconciliation confirmed the release already existed and duplicate PR #837 was closed without merge.
- Full multilingual living-doc sync and separate TEST recovery checkpoint are now in progress.


### 2026-12-04 — Recovery 10.28-r4 TEST CLOSED / COMPLETE

- Public multilingual living-doc sync PR #838 merged as `41e5d5d98727c5464a9c1f89053e8b6f4a1aa7ca`.
- Private recovery readiness anchor: `038b6dabd1cbd41d8bc9ad831c9b3f399555fd3a`.
- Drive checkpoint: `47_CURRENT_DOCS_2026-12-04_10.28-r4_TEST` / `1GKJgN-_8jv5dGNjX83tU9Sz6O2rfuRpn`.
- Exactly 10 standard recovery documents.
- First full Drive read-back: **10/10 PASS**; every non-empty Google Docs paragraph matches its GitHub source in order.
- Stable/Latest remains v10.28-r3; Current Test remains v10.28-r4; exact product source `2e08336a507d2599d666b3354870964e8a7f40df` and 8 release assets unchanged.
- Recovery marked CLOSED / COMPLETE. Required post-marker same-folder refresh/read-back remains mirror verification only.
- No 10.28-r5 product work started during closeout.


## 05.12.2026 — fresh detailed audit #164 / #556

- Live base: main `d2aa29186d6fbde5fa397e839e6015729cec97b5`; Stable v10.28-r3; Current Test v10.28-r4; no product code started.
- Re-read complete live Issues #164/#556, current UX/navigation audits, Function Registry, current report/save-dialog code and relevant live-Tk regressions.
- #164: recent filename slices are real and current; fresh scan found no new confirmed filename collision/internal-ID leak in audited main save-dialog defaults. Confirmed residuals are broader UX: duplicate entry paths and inconsistent report flow. P-5 and vehicle-document reports still expose parallel PDF/Excel actions.
- #556: original 8 body defects are historical baseline and are addressed by code/regressions. Document Catalog 760×470, Order Preview 760×560, Order Entities 760×520 / 520×240 are protected.
- #556 remains open because full physical DPI/platform Scenario B and whole-app Scenario C have no manual PASS; unsaved-change warning policy is not globally uniform.
- Fresh risk recorded: vehicle-document report fixed horizontal top/footer at minimum 900×540 has no dedicated small-viewport live test; classify as risk, not confirmed FAIL.
- Created `docs/maintenance/AUDIT_164_556_2026-12-05.md`. No DB/schema/plan-fact/storage/release/version change.
- Recommended bounded candidates: #164 P-5 one format selector + one Save; #556 vehicle-document-report small-viewport live gate. Do not mix into a broad cleanup.


## 05.12.2026 — 10.28-r5 Issue #164 report UX, release checkpoint in progress

- Owner selected the confirmed #164 report-flow/terminology block; duplicate navigation cleanup deliberately deferred.
- PR #843 merged as `7619b26772fde44ea2388252645b953199b9ef8d`: P-5, vehicle-document report and work-report surfaces now use format selector + one Save; P-5 also has one Open Last; Control №340 wording normalized.
- No report content/calculation, DB/schema, plan/fact, storage/backup, filename-helper or navigation-route change.
- Release-finalization found missing exact-tree release notes before publisher; corrected safely in PR #844 by adding `RELEASE_NOTES_v10.28-r5.md` plus regression, without product behavior change.
- PR #844 full head gate: START 1918/1918 PASS; Windows/Win7/macOS Intel+ARM SUCCESS; Defender/integrity PASS.
- PR #844 merged as `0e225accbfcf37a19fffc6e6608a8e1e351967e7`; merge tree equals green head tree.
- Post-merge exact-source runs: START #47531133928, Windows #47531133919, Win7 #47531133894, macOS #47531133896.
- At this marker v10.28-r5 is NOT yet published; published Current Test remains v10.28-r4, Stable remains v10.28-r3.
- Stop-rule: no new product revision before r5 publisher + docs/recovery/Drive closeout.


## 05.12.2026 — 10.28-r5 Current Test published; recovery sync

- Issue #164 bounded UX slice implemented without navigation cleanup.
- Product PR #843 merged as `7619b26772fde44ea2388252645b953199b9ef8d`; release-finalization PR #844 produced exact product source `0e225accbfcf37a19fffc6e6608a8e1e351967e7`.
- r5 scope: P-5 format selector + one Save + one Open-last; vehicle-document report one format selector + one Save; selected-person and legacy work report bars one format selector + one Save; Control №340 terminology normalized.
- Exact-source START #47531133928 — 1918/1918 PASS.
- Windows #47531133919 / Win7 #47531133894 / macOS #47531133896 — SUCCESS; Windows/Win7 Defender + post-scan integrity PASS.
- Test publisher #47532974349 — SUCCESS; `v10.28-r5` prerelease=true, exactly 8 assets, tag target `0e225accbfcf37a19fffc6e6608a8e1e351967e7`.
- Stable/Latest remains v10.28-r3; `.release/stable-current=r3`, `.release/full-current=r5`.
- Chat input-stream interruption occurred after publication; live reconciliation recovered the actual published state from GitHub rather than repeating release work.
- Public multilingual documentation/recovery synchronization started; no r6 product code.


## 05.12.2026 — Recovery 10.28-r5 TEST CLOSED / COMPLETE

- Public multilingual documentation sync #848 merged as `1c68cd63c0764b4775d09c0046dec02cf1e26ec3`.
- Missing current-state line in document-storage guide corrected by #849 → `43de69aaf3df31cc513aa23f9075b93bde94e6bb`.
- Private recovery readiness anchor: `ca54a5bf292f422388b47230403ffbfaf064113c`.
- Drive checkpoint: `48_CURRENT_DOCS_2026-12-05_10.28-r5_TEST` / `1Cqme8-_SuW9iqMYzIDlsZMu0a5vo8llG`.
- Exactly 10 standard recovery documents.
- First full Drive read-back: **10/10 PASS**; every non-empty Google Docs paragraph matches its GitHub source in order.
- Stable/Latest remains v10.28-r3; Current Test remains v10.28-r5; exact product source `0e225accbfcf37a19fffc6e6608a8e1e351967e7`, tag and 8 assets unchanged.
- Recovery marked CLOSED / COMPLETE. Required post-marker same-folder refresh/read-back remains mirror verification only.
- No 10.28-r6 product code started.


## 05.12.2026 — 10.28-r6 Current Test published

- Issue #164 bounded navigation slice completed: one visible top-level «Працівники» entry; internal Реєстр / Планування / Табель / Звіти; existing driver schedule through Працівники → Планування; legacy/core/service routes preserved.
- Product PR #851 merged as `4a408a0409a55c2111016bf1cae38051d308d876`; release-finalization PR #852 produced exact immutable product source `b67b9b5a1019d84afdb2fa5533aa712003bd3b6c`.
- Exact-source START #47540355765 — 1924/1924 PASS.
- Windows #47540355856 / Win7 #47540355722 / macOS #47540355794 — SUCCESS; Windows/Win7 Defender + post-scan integrity PASS.
- Publisher-trigger PR #853 merged as `330c10474f96e8dddcb4a38c82c791692f472a20`; publisher #47541771131 SUCCESS.
- `v10.28-r6`: prerelease=true, exactly 8 canonical assets, exact tag target `b67b9b5a1019d84afdb2fa5533aa712003bd3b6c`.
- Stable/Latest remains v10.28-r3; `.release/stable-current=r3`, `.release/full-current=r6`.
- Parallel duplicate publisher-trigger PR #854 was reconciled and closed without merge after #853 had already published r6.
- Public multilingual documentation/recovery synchronization started; no r7 product work before recovery closeout.


## 05.12.2026 — Recovery 10.28-r6 TEST CLOSED / COMPLETE

- Public multilingual documentation foundation PR #855 merged as `f9560c68dea5b2fec2f52ed42a05cf9fdb97d48f`.
- Private recovery anchor: `a47dcca2ac8589e82843f11d242a2d8295ddcb17`.
- New separate Drive checkpoint: `49_CURRENT_DOCS_2026-12-05_10.28-r6_TEST` / `1uLIHnKruU9eOkCDHEbUKoWwlpbpNEu2S`; historical #48 was not modified.
- Folder contains exactly 10 standard recovery documents.
- First full source-vs-Drive read-back: **10/10 PASS**.
- TAXO_PROFILE was refreshed in the same #49 checkpoint; repeated full read-back: **10/10 PASS**.
- Stable/Latest remains v10.28-r3; Current Test remains v10.28-r6; exact product source `b67b9b5a1019d84afdb2fa5533aa712003bd3b6c`, release tag and 8 assets are unchanged.
- Recovery status is **CLOSED / COMPLETE**.
- Required same-folder post-marker refresh/final 10/10 follows as mirror verification only.
- No 10.28-r7 product work started during recovery closeout.


## 05.12.2026 — 10.28-r7 Current Test published

- Fresh live audit after r6 confirmed r6 sidebar behavior and identified one bounded #164 residue: the application menu «Розділи» still exposed legacy personnel section entries.
- Pre-version PR #857 merged as `35e5ce441df52339f11d4911e7705904b19d06b4`; bounded regression reached 1928/1928.
- Candidate PR #858 merged as `75f8683ecbd6583f186147134fa430f47fa27825`; candidate START #47546962709 — 1929/1929 PASS; Windows/Win7/macOS + Defender/integrity PASS.
- Release-finalization PR #859 produced immutable exact product source `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`.
- Exact-source START #47548536547 — 1929/1929 PASS.
- Exact-source Windows #47548536597 / Win7 #47548536613 / macOS #47548536540 — SUCCESS; Windows/Win7 Defender + post-scan integrity PASS.
- Publisher-trigger PR #861 merged as `50addf806100dd97261f21e7b827ecf1eca3985f`; publisher #47552575001 SUCCESS.
- `v10.28-r7`: prerelease=true, exactly 8 canonical assets, exact tag target `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`.
- Scope: menu «Розділи» → one canonical Працівники → Реєстр; duplicate ordinary Табель / Графік водіїв entries removed from this menu only; legacy/core/service and underlying functions preserved.
- Stable/Latest remains v10.28-r3; `.release/stable-current=10.28-r3`, `.release/full-current=10.28-r7`.
- Public multilingual documentation/recovery synchronization started; no r8 product work before recovery closeout.


## 05.12.2026 — Recovery 10.28-r7 TEST CLOSED / COMPLETE

- Public multilingual documentation foundation PR #862 merged as `7a2774111074a3f5f57c6a7aabe0f99e68a0e834`.
- Private recovery readiness anchor after repeated Drive verification: `0a1e325841b129a84e8c94223852a514f5b39670`.
- New separate Drive checkpoint: `50_CURRENT_DOCS_2026-12-05_10.28-r7_TEST` / `1LMVJ3DwY9T9riuOs-bXAfHHOImwUD6wP`; historical #49 was not modified.
- Folder contains exactly 10 standard recovery documents.
- First full source-vs-Drive read-back: **10/10 PASS**.
- TAXO_PROFILE was refreshed in the same #50 checkpoint; repeated full read-back: **10/10 PASS**; TAXO_PROFILE 160/160 and WORKLOG 2329/2329 non-empty paragraphs.
- Stable/Latest remains v10.28-r3; Current Test remains v10.28-r7; exact product source `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`, release tag and 8 assets are unchanged.
- Recovery status is **CLOSED / COMPLETE**.
- Required same-folder post-marker refresh/final 10/10 follows as mirror verification only.
- No 10.28-r8 product work started during recovery closeout.

## 2026-12-06 — Taxo 10.28-r8 Test: vehicle-document report small viewport

- Fresh recovery from START_HERE/live GitHub reconciled stale chat state: PR #865 had already advanced beyond the remembered `83b3486...` head.
- Pre-version PR #864 reproduced the confirmed clipping with a deterministic live-Tk 900×540 stress guard and merged the layout-only fix as `f38ae0d77fbeff8f2caed9a1b32f052800bd913d`; pre-version gate: START #47560110137 — 1930/1930 PASS; Windows #47560110116 / Win7 #47560110093 / macOS #47560110088 — SUCCESS; Defender/integrity PASS.
- Candidate PR #865 final head `5decce8849db1d75b587e8d28a0c613dab4b485c` passed START #47562040171 — 1931/1931, Windows #47562040122, Win7 #47562040115 and macOS #47562040134; merged as `c0c7a69a335952f893ac81ef969c40cd10e810ec`.
- Release-finalization PR #866 synchronized `.release/full-current = 10.28-r8` and merged as immutable exact product source `1c033aaacb8f725de4b4c70b57b6499303db5765`.
- Exact-source gate: START #47563680029 — 1931/1931 PASS; Windows #47563680023 / Win7 #47563680043 / macOS #47563680025 — SUCCESS; Windows/Win7 Defender + post-scan integrity PASS.
- Publisher-trigger PR #867 merged as `8ccca867f1b850aaf7320acb733a1f3038f59c83` with the explicit exact-source resolver token; publisher #47681414488 — SUCCESS.
- `v10.28-r8` is published as prerelease=true with exactly 8 canonical assets and tag target `1c033aaacb8f725de4b4c70b57b6499303db5765`. Stable/Latest remains `v10.28-r3` at `18a3109524e5ca935d05e89f65baf6f9171d1747`.
- r8 changes layout only in «Стан документів транспортних засобів»: date/calendar, filters, summary and actions are separated into rows. DB/schema, plan/fact, document-expiry rules, PDF/XLSX content, filename helper, storage/backup and official forms are unchanged.
- Issue #556 remains OPEN for physical/manual DPI 100/125/150%, 1024×768 / 1366×768, full open→change→cancel→save→reopen, keyboard/focus, scroll reachability and common unsaved-changes policy. #164/#290 were not mixed into r8.
- Public multilingual docs/recovery closeout started on `docs/10.28-r8-recovery`; no r9 product work before recovery closure.

### 2026-12-06 — r8 Drive #51 repeated 10/10 PASS; recovery close marker

- Created separate checkpoint `51_CURRENT_DOCS_2026-12-06_10.28-r8_TEST` / `1QXtixFs0tGFm6VD6cinkv0RZaH6Pxgkk`; historical #50 was not modified.
- Folder contains exactly 10 standard recovery documents: TAXO_PROFILE, HANDOFF_CURRENT, PROJECT_STATE, WORKLOG, CHECKPOINT_CURRENT, RELEASE_INDEX, PRODUCT_STATUS, START_HERE, README, DOCUMENT_STORAGE_AND_AI_CLASSIFICATION.
- Initial copied documents inherited one trailing legacy paragraph `.`; it was removed before comparison.
- First full source-vs-Drive read-back passed **10/10** against public docs foundation `3ed1950aba37bb499330e3f72be575514d73ffb9` and the then-current private profile.
- TAXO_PROFILE was updated with checkpoint identity/result, refreshed in the same #51 folder, and repeated full read-back passed **10/10**; readiness profile source `95d1db52411b1ed5088102ec2b8faa2e6acceec3` is exact **153/153** non-empty paragraphs; WORKLOG remains **2351/2351**.
- This docs-only marker closes recovery r8 as **CLOSED / COMPLETE**. After merge, refresh HANDOFF_CURRENT / PROJECT_STATE / WORKLOG / CHECKPOINT_CURRENT plus TAXO_PROFILE in the same #51 folder and run the final full 10/10 mirror verification; that verification does not reopen recovery.
- Stable/Latest remains v10.28-r3; Current Test remains v10.28-r8; exact product source/tag/8 assets unchanged. No r9 product work started.

## 2026-12-06 — Taxo 10.28-r9 Test: worklog segment architecture extraction

- Fresh reconciliation after r8 recovery rejected stale #164/#556 candidates already completed in live code and selected one bounded Issue #290 behavior-preserving extraction.
- PR #870 moved 12 pure worklog-segment normalization/integrity helpers from `main.py` to `src/taxo/worklog_segments.py`; `main.py` 15 414 → 15 172 lines; compatibility preserved by import/re-export. No Tk/SQL/workspace paths or product behavior change.
- One new architecture-test assertion was corrected: work intervals overlapped by 15 minutes while drive intervals only touched; product behavior was not weakened.
- Final pre-version head `3e289699599166fa42c0b2e48a8b7f7c90c7fe3d`: START #47684139806 — 1938/1938 PASS; Windows #47684139751 / Win7 #47684139741 / macOS #47684139867 — SUCCESS; Defender/integrity PASS. PR #870 merged as `4afb05cec2d15d982b3e38a370d5cdd83ca73e7d`.
- Candidate PR #871 exposed 111 historical version guards, then 40 residual identity assertions. They were synchronized without changing product logic or moving `.release/full-current` early.
- Final candidate head `8bc7e47c8636e76019b6466e038fa020e6f8b625`: START #47687881550 — 1938/1938 PASS; Windows #47687881545 / Win7 #47687881573 / macOS #47687881588 — SUCCESS; Defender/integrity PASS. PR #871 merged as `5901c0f63e131094ea076044d93cf5cf1c5fd9fa`.
- Finalization PR #872 changed only `.release/full-current=r9`, 34 dependent marker guards and release evidence; merged as exact product source `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`.
- Exact-source gate: START #47689400026 — 1938/1938 PASS; Windows #47689400004 / Win7 #47689399986 / macOS #47689399989 — SUCCESS; Defender/integrity PASS.
- Publisher-trigger PR #873 passed its protected checks and merged as `4a3ccc704a3b21a141943d54011e5ababc007edd`; publisher #47690626094 SUCCESS.
- `v10.28-r9`: prerelease=true, exact tag target `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`, exactly 8 canonical assets. Stable/Latest remains `v10.28-r3`.
- Public multilingual documentation/recovery closeout started; no r10 product work before recovery closure.

### 2026-12-06 — r9 Drive #52 repeated 10/10 PASS; recovery close marker

- Created separate checkpoint `52_CURRENT_DOCS_2026-12-06_10.28-r9_TEST` / `12X2sLDIv8wgPMOlCR2Eg5uNKf6LrGKlR`; historical #51 was not modified.
- Folder contains exactly 10 standard recovery documents: TAXO_PROFILE, HANDOFF_CURRENT, PROJECT_STATE, WORKLOG, CHECKPOINT_CURRENT, RELEASE_INDEX, PRODUCT_STATUS, START_HERE, README, DOCUMENT_STORAGE_AND_AI_CLASSIFICATION.
- First full source-vs-Drive read-back passed **10/10** against public docs foundation `9dbb0ec2b201fa742bf0b566619cff61616aaea3`.
- TAXO_PROFILE was updated with checkpoint identity/result, refreshed in the same #52 folder, and repeated full read-back passed **10/10**; readiness profile source `01ed0dbf2facb41205334e18e8f6023a86688ca2` is exact **154/154** non-empty paragraphs; WORKLOG remains **2371/2371**.
- This docs-only marker closes recovery r9 as **CLOSED / COMPLETE**. After merge, refresh HANDOFF_CURRENT / PROJECT_STATE / WORKLOG / CHECKPOINT_CURRENT plus TAXO_PROFILE in the same #52 folder and run the final full 10/10 mirror verification; that verification does not reopen recovery.
- Stable/Latest remains v10.28-r3; Current Test remains v10.28-r9; exact product source/tag/8 assets unchanged. No r10 product work started.


## 07.12.2026 — Taxo 10.28-r10 Test: datetime interval architecture extraction

- Після повністю закритого r9 recovery fresh live audit обрав один bounded Issue #290 behavior-preserving slice.
- PR #877 виніс `_merge_dt_intervals` та `_subtract_dt_intervals` з `main.py` у `src/taxo/datetime_intervals.py`; `main.py` 15 172 → 15 141; compatibility збережено import/re-export; UI/business/DB/schema/plan-fact/attestation/storage/forms не змінені.
- Pre-version exact head `33f00811d09a3d2b164dd0b5d1f529c305ee5393`: START #47700196984 — 1944/1944 PASS; Windows #47700196958 / Win7 #47700197018 / macOS #47700196930 — SUCCESS; Defender/integrity PASS. PR #877 merged as `36572691d442ae637a77686e78dfc8e4330b38f2`.
- Candidate PR #878 final head `b4facfa2f680216590316eaab3bf00f6fd34f452`: START #47702237961 — 1944/1944 PASS; Windows #47702237880 / Win7 #47702237878 / macOS #47702237943 — SUCCESS; Defender/integrity PASS. Candidate merged as `f8ed37bb4faa9531a3e507d576e63ad33c242bc5`.
- Release-finalization PR #879 changed `.release/full-current=r10` plus dependent marker guards and merged as immutable exact product source `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`.
- Exact-source gate: START #47786821260 — 1944/1944 PASS; Windows #47786821269 / Win7 #47786821231 / macOS #47786821243 — SUCCESS; Windows/Win7 Defender + integrity PASS.
- Publisher-trigger PR #880 passed protected checks and merged as `c5eb89346d1ed2582843419f802968817156adef`; publisher #47789161383 SUCCESS.
- `v10.28-r10`: prerelease=true, exact tag target `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`, exactly 8 canonical assets. Stable/Latest remains `v10.28-r3`.
- Public multilingual documentation/recovery foundation started; recovery remains **IN PROGRESS** until private profile + separate Drive #53 + full read-back are complete. No 10.29-r1 product work before closeout.


### 07.12.2026 — 10.28-r10 TEST recovery CLOSED / COMPLETE marker

- Public multilingual documentation foundation PR #881 merged as `0881897a2eb32591b11c2a7bc641b57c62318c94`.
- Separate Drive checkpoint #53: `53_CURRENT_DOCS_2026-12-07_10.28-r10_TEST` / `1IGk0BlCvTibU6vFCu7pmCQ16AMCvuWRh`; historical #52 was not modified; folder contains exactly 10 standard recovery documents.
- First full source-vs-Drive read-back: **10/10 PASS**.
- TAXO_PROFILE source `f826eecd992bccd73cd479d6aa92ac1d60ed22b4` was refreshed in #53; repeated full read-back: **10/10 PASS**.
- Repeated counts: TAXO_PROFILE **151/151**, WORKLOG **2388/2388** non-empty paragraphs; all other standard documents exact-match.
- Stable/Latest remains v10.28-r3; Current Test remains v10.28-r10; exact product source `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`, release tag and 8 assets are unchanged.
- Recovery status is **CLOSED / COMPLETE**.
- After this marker merges, refresh HANDOFF_CURRENT / PROJECT_STATE / WORKLOG / CHECKPOINT_CURRENT plus TAXO_PROFILE in the same #53 folder and run final full 10/10 mirror verification; that is verification only and does not reopen recovery.
- No 10.29-r1 product work was started during recovery closeout.


## 2026-12-07 — Taxo 10.29-r1 navigation regression repair / Current Test

- Owner visually compared Stable 10.28-r3 with Current Test 10.28-r10 and found missing primary sidebar entries.
- Root cause: 10.28-r6 intentionally destroyed direct «Табель обліку», «Графіки», «Звіти» buttons; 10.28-r7 reinforced the same contract in «Розділи» and regression tests. Green CI therefore protected the wrong UX behavior.
- PR #883 reversed that contract without removing the newer Personnel internal navigation. Function Registry now protects direct routes and r6/r7 tests fail if primary entries are hidden again.
- Candidate PR #884 finalized machine identity 10.29-r1. Candidate gate: START **1949/1949 PASS**; Windows, Win7, macOS Intel+ARM SUCCESS; Defender/integrity PASS.
- Candidate head `efc59165f380042176674dfe11c95245a28af90e` and merged product source `f91b204013de3eed8ce475dd88cfb422e39dffdf` have identical Git trees.
- Exact-source main gate on `f91b204013de3eed8ce475dd88cfb422e39dffdf`: START #47821912050; Windows #47821911996; Win7 #47821912169; macOS #47821911955 — all SUCCESS; Defender/integrity PASS.
- Main-menu set was explicitly compared to Stable 10.28-r3: Працівники, Табель обліку, Графіки, Транспорт, Експлуатація, СТОІР, Кореспонденція, Маршрути, Документи, Тахограф, Звіти, Налаштування — no loss.
- Publisher PR #885 merged as `d7f33788918e777e4abf74c412effe7558a91feb`; publisher #47823128673 SUCCESS.
- Release `v10.29-r1`: exact target `f91b204013de3eed8ce475dd88cfb422e39dffdf`, exactly 8 canonical assets, prerelease=true, draft=false.
- Stable/Latest remains v10.28-r3 until the owner-requested promotion after multilingual documentation synchronization.


## 2026-12-07 — Taxo 10.29-r1 promoted to Stable/Latest

- Owner explicitly requested Stable promotion after completing tests, interface-loss audit and multilingual documentation.
- Stable PR #887 changed only release boundary inputs: stable marker, publisher comments, Stable release-note record and 31 dependent stable-marker guards; no product/UI/business code.
- PR #887 protected gate: START #47824962273 SUCCESS; Windows #47824962068 SUCCESS; Win7 #47824962342 SUCCESS; macOS #47824962198 Intel+ARM SUCCESS; Windows/Win7 Defender + integrity PASS.
- PR #887 merged as `d2d605f9af3af9a4ad857c141b21e8df6d9069a9`.
- Stable publisher #47826029577 SUCCESS; “Promote existing current release to stable” executed. Exact-source checkout/build/download/new release steps were skipped.
- `v10.29-r1` is now prerelease=false, draft=false and GitHub Latest.
- Tag target remains `f91b204013de3eed8ce475dd88cfb422e39dffdf`.
- Exactly 8 existing assets retained with the same IDs and SHA-256 digests; no rebuild and no tag move.
- Markers: stable `10.29-r1`; full `10.29-r1`.
- Previous Stable / rollback: `v10.28-r3`.
- Final Stable multilingual docs/recovery synchronization follows; no new product revision starts before closeout.


## 2026-12-07 — Recovery 10.29-r1 Stable public close marker

- Final post-promotion multilingual docs PR #888 merged as `88b5a0233ba9c4c9a552cccd7a207775a4a75b46`.
- Created new separate Google Drive checkpoint `54_CURRENT_DOCS_2026-12-07_10.29-r1_STABLE`, folder `1EjA5qnl9gogYVl1HAyDHQreelR-9OI0S`; historical #53 was not modified.
- #54 contains exactly 10 standard recovery documents.
- First full source-vs-Drive read-back passed **10/10** against public Stable docs source `88b5a0233ba9c4c9a552cccd7a207775a4a75b46` and private TAXO_PROFILE.
- First-pass counts: TAXO_PROFILE 199/199; HANDOFF 25/25; PROJECT_STATE 376/376; WORKLOG 2421/2421; CHECKPOINT 24/24; RELEASE_INDEX 120/120; PRODUCT_STATUS 263/263; START_HERE 89/89; README 232/232; DOCUMENT_STORAGE_AND_AI_CLASSIFICATION 274/274.
- Private profile recorded the checkpoint as `31c7931db9b8fb0d3e79e75b50e1f803c012a92b`; TAXO_PROFILE was refreshed in the same #54 folder.
- That refresh produced a single trailing "." Google Docs artifact. It was detected by read-back, removed explicitly, and TAXO_PROFILE then matched **227/227 exact**.
- This public checkpoint marks recovery **CLOSED / COMPLETE**. Required post-marker same-folder refresh and full 10/10 read-back are final mirror evidence only and do not reopen recovery.
- Stable/Latest remains v10.29-r1; exact product source/tag/8 assets unchanged; no 10.29-r2 product work started.


## 2026-12-07 — Stable 10.29-r1 asset-name maintenance

- Owner reported confusion because Stable release filenames still contained the internal marker `candidate`, making Portable easy to confuse with START/source.
- Owner explicitly approved a one-time exception to keep version **10.29-r1** rather than issue 10.29-r2 for packaging-name-only maintenance.
- Maintenance PR #890 merged as `c8c7edf98ad1a31be53503aed301a303afd6e2ba` after START #47852559330 — **1953/1953 PASS**; Windows #47852558885, Win7 #47852558828, macOS #47852558858 — SUCCESS.
- Publisher #47853783486 SUCCESS. Release remains `v10.29-r1`, target `f91b204013de3eed8ce475dd88cfb422e39dffdf`, Stable/Latest.
- 7 package assets were renamed in place to clean `Taxo_v10_29_r1_...` names. Their asset IDs, sizes and SHA-256 digests are unchanged; no rebuild and no tag move.
- `SHA256SUMS_v10_29_r1.txt` was regenerated because only filenames inside the manifest changed; current asset id `846147814`, digest `4e50647b380cc222ebaff855b40936d94d5d8695faa18807be2a9664f03da31a`.
- Root README direct download links now point to the clean names. Multilingual current-doc audit also removes stale operational references that still called 10.28-r3/r8/r9 current.
- Historical release notes remain historical; product logic/UI/DB/schema/plan-fact/storage/official forms are unchanged.
- Post-maintenance recovery uses a new Drive checkpoint #55; #54 stays immutable as the pre-maintenance Stable recovery snapshot.


## 2026-12-07 — Stable 10.29-r1 maintenance recovery #55 CLOSED marker

- Post-maintenance multilingual docs PR #891 merged as `2fcaf1b6008cd3019186ed26dbaddbf7483999c4`; final docs-only validation #47858784809 SUCCESS.
- Created separate Drive checkpoint #55: `55_CURRENT_DOCS_2026-12-07_10.29-r1_STABLE_MAINTENANCE` / `1dN16JexUy2u4JW2P49HCQm0xRyfVvWbP`; historical #54 left unchanged.
- #55 contains exactly 10 standard recovery documents.
- First full source-vs-Drive read-back passed **10/10**: profile 246/246, handoff 42/42, state 394/394, worklog 2441/2441, checkpoint 37/37, release index 120/120, product status 265/265, START 89/89, README 233/233, storage/AI 274/274.
- Private TAXO_PROFILE recorded the checkpoint, then same-folder refresh exposed the known trailing Google Docs "." artifact; it was removed explicitly and profile re-read passed **254/254 exact**.
- Recovery #55 is **CLOSED / COMPLETE** at this public marker. Required post-marker same-folder refresh and full 10/10 read-back is final mirror evidence only.
- Stable/Latest remains v10.29-r1; exact product source/tag unchanged; clean Stable asset names remain in place; no 10.29-r2 product work started.


## 08.12.2026 — Taxo 10.29-r2 TEST / Issue #290 calendar-values extraction

- Fresh reconciliation started from closed Stable maintenance #55; Stable/Latest stayed `v10.29-r1`.
- Selected one bounded architecture-only Issue #290 slice; #164/#556 were not mixed into it.
- PR #893 extracted `MONTH_NAMES_UA`, `fmt_date`, `month_dates`, `month_name_ua` from `main.py` to `src/taxo/calendar_values.py`.
- Exact historical API compatibility retained through import/re-export; `MONTH_NAMES_UA` remains a list and `fmt_date(s=...)` remains valid.
- `main.py`: 15 141 → **15 120** lines.
- Pre-version head `7b4fb17699dd9e5942116b3853762d94cba47459`: START 1961/1961 + Windows/Win7/macOS Intel+ARM + Defender/integrity PASS; PR #893 merged as `6a36bb2abf962e9f880e9f319d8ae53055c124c0`.
- Candidate PR #894 moved machine identity to 10.29-r2 while stable/full markers initially remained r1. First candidate gate exposed 115 stale identity guards; only confirmed failing identity assertions were synchronized. Final candidate head `e9c8ad3f66a326260c5348f569a1461fd8e4a54d` passed START 1961/1961 + full platform/security gate and merged as `045123524999c612235657cce2e83a9463a74e93`.
- Finalization PR #895 moved only `.release/full-current` to 10.29-r2 while `.release/stable-current` remained 10.29-r1. First gate exposed 36 stale full-current guards; only those full-current assertions were updated. Final head `30859b7f040b01a6ae66c29e8a3430b747826b6a` passed all protected gates.
- PR #895 merged exact product source `a91e96f5ebac7c792f7358156914079babd7a669`.
- Fresh exact-source gate on `a91e96f5...`: START #48034146528 / #5647 — **1961/1961 PASS**; Windows #48034146444 / #3413 — SUCCESS + Defender/integrity; Win7 #48034146505 / #2200 — SUCCESS + Defender/integrity; macOS #48034146660 / #3125 — Intel+ARM SUCCESS.
- Publisher-trigger PR #896 exact head `792e67dfdd469e6da0d70a2a4234b71bf401823c` passed its own full protected gate and merged as `303053e893bb823274761d8a22238d3e996d37ad`.
- Publisher #48036247867 / run #152 — **SUCCESS**; it resolved/check out exact product source `a91e96f5...`, reused successful exact-source platform artifacts and published immutable prerelease.
- Live release read-back: `v10.29-r2`, prerelease=true, draft=false, tag target exactly `a91e96f5...`, exactly 8 assets.
- Stable/Latest read-back remains `v10.29-r1`; `.release/stable-current = 10.29-r1`; no automatic Stable promotion.
- r2 changes no UI/navigation, DB/schema, plan/fact, report content/calculation, storage/backup, official forms or user data.
- Multilingual living-doc synchronization started in branch `docs/10.29-r2-test-release`; uk/en/de/es/fr/ko/ja/zh-CN release-state blocks are being aligned before a new separate TEST recovery checkpoint.


## 08.12.2026 — 10.29-r2 TEST recovery #56 CLOSED marker

- Public multilingual docs foundation: PR #897 merged as `b8352c03d9652d27a15c93bd4608d0ae00909857`; exactly 105 documentation/state files; docs-only validation #48037827563 SUCCESS.
- Created separate Drive checkpoint #56: `56_CURRENT_DOCS_2026-12-08_10.29-r2_TEST` / `18zQnjudNjxAaojNxXigjoadF9Dm5p_hh`; historical #55 unchanged.
- Copied exactly the 10 standard recovery documents, then replaced each copy with current GitHub source text.
- Google Docs body replacement left one known trailing `.` at the final character of each copied document; all 10 artifacts were removed explicitly before validation.
- First full source-vs-Drive read-back passed **10/10 exact**.
- First counts: TAXO_PROFILE 287/287, HANDOFF 38/38, PROJECT_STATE 416/416, WORKLOG 2466/2466, CHECKPOINT 32/32, RELEASE_INDEX 121/121, PRODUCT_STATUS 275/275, START_HERE 89/89, README 252/252, DOCUMENT_STORAGE_AND_AI_CLASSIFICATION 274/274.
- Private TAXO_PROFILE was updated with the first-pass evidence, refreshed in the same #56 and re-read exact **306/306**.
- Repeated full source-vs-Drive read-back passed **10/10 exact**; all nine public documents remained exact against `b8352c03...`.
- Recovery `10.29-r2 TEST` is **CLOSED / COMPLETE** by this public marker. After merge, refresh the four changed public recovery documents plus TAXO_PROFILE in #56 and run one final full 10/10 read-back; that step is evidence-only and does not reopen recovery.
- Stable/Latest remains v10.29-r1; Current Test remains v10.29-r2; exact product source `a91e96f5ebac7c792f7358156914079babd7a669`, tag and 8 assets unchanged.


## 08.12.2026 — Current Test 10.29-r3 published; docs closeout

- Fresh reconciliation after closed recovery #56 selected one bounded Issue #290 architecture slice.
- Extracted `monthly_shift_report_filename`, `_monthly_shift_print_cell`, `_split_month_days_a4` from `main.py` to `src/taxo/monthly_shift_values.py`; historical `main.<name>` access preserved.
- `main.py` reduced 15 120 → 15 057 lines; START preflight requires the new module.
- Candidate identity/version guards and release-boundary guards were synchronized only from confirmed CI failures; Stable marker remained 10.29-r1.
- Exact immutable source `8aaf225787548759f9e2c31416a16d9e1c809159` passed START 1968/1968, Windows, Win7, macOS Intel+ARM, Defender/integrity.
- Current Test `v10.29-r3` published by run #153 / #48076529394 with exactly 8 assets; prerelease=true.
- Stable/Latest remains `v10.29-r1`; no Stable promotion authorized.
- Next: finish multilingual docs and create a new separate r3 TEST recovery checkpoint with exact read-back.


## 08.12.2026 — Recovery 10.29-r3 TEST public close marker

- Multilingual docs were synchronized across exactly 105 living documentation/state files and merged as `4cbd8416576eab93d75baeed3bec5e86142cb2f2`.
- Created separate Drive checkpoint #57: `57_CURRENT_DOCS_2026-12-08_10.29-r3_TEST` / `1XsfA7arlkST_ZWkE_faiVdt0KZ6dKRKl`; historical #56 was not modified.
- #57 contains exactly 10 standard recovery documents.
- First full source-vs-Drive read-back passed **10/10 exact**.
- Private TAXO_PROFILE recorded first-pass evidence, was refreshed in the same #57, and matched exact **353/353**.
- Repeated full source-vs-Drive read-back passed **10/10 exact** with counts: profile 353/353; HANDOFF 31/31; PROJECT_STATE 430/430; WORKLOG 2486/2486; CHECKPOINT 31/31; RELEASE_INDEX 122/122; PRODUCT_STATUS 284/284; START 89/89; README 260/260; storage/AI 274/274.
- Recovery `10.29-r3 TEST` is **CLOSED / COMPLETE** at this public marker. Post-marker same-folder refresh and final 10/10 read-back are evidence only and do not reopen recovery.
- Stable/Latest remains v10.29-r1; Current Test remains v10.29-r3; no Stable promotion.


## 08.12.2026 — 10.29-r4 Current Test published; docs/recovery close started

- Issue #290 bounded architecture-only slice: `employee_employed_on` + `employee_name` → `src/taxo/personnel_values.py`; `main.py` 15 057 → 15 041.
- Product behavior unchanged; compatibility preserved by import/re-export.
- Final tested source after Defender transient-retry hardening: `20e88a8eef125fbe0e837e9b6471a54ff0eceda2`.
- START 1975/1975 PASS; Windows/Win7/macOS Intel+ARM SUCCESS; Defender/integrity PASS.
- Publisher #48102386525 / run #154 SUCCESS; `v10.29-r4` published as Current Test with exactly 8 assets.
- Stable/Latest remains `v10.29-r1`.
- Multilingual documentation sync and separate recovery checkpoint #58 started; do not start next product revision before closeout.


## 08.12.2026 — Recovery 10.29-r4 TEST public close marker

- Multilingual docs were synchronized and merged as `73f14519f912c703a6278e063d03a44987e6ffdb`; docs validation #48106039376 SUCCESS.
- Created separate Drive checkpoint #58: `58_CURRENT_DOCS_2026-12-08_10.29-r4_TEST` / `1oxLeVKzfDXWWKXRJZv2gEaIUFCBulTio`; historical #57 was not modified.
- #58 contains exactly 10 standard recovery documents.
- First full source-vs-Drive read-back passed **10/10 exact**.
- Private TAXO_PROFILE recorded first-pass evidence, was refreshed in the same #58, and matched exact **399/399**.
- Repeated full source-vs-Drive read-back passed **10/10 exact** with counts: profile 399/399; HANDOFF 38/38; PROJECT_STATE 446/446; WORKLOG 2503/2503; CHECKPOINT 32/32; RELEASE_INDEX 123/123; PRODUCT_STATUS 294/294; START 89/89; README 269/269; storage/AI 274/274.
- Recovery `10.29-r4 TEST` is **CLOSED / COMPLETE** at this public marker. Post-marker same-folder refresh and final 10/10 read-back are evidence only and do not reopen recovery.
- Stable/Latest remains v10.29-r1; Current Test remains v10.29-r4; no Stable promotion.


## 08.12.2026 — 10.29-r5 Current Test published and verified

- Issue #290 bounded architecture-only slice: clock-duration helpers moved from `main.py` to `src/taxo/clock_durations.py`.
- `main.py`: 15 041 → 15 018 lines; historical imports preserved.
- Exact immutable product source: `f56c4dce5976874676e739f78ab06ea792509819`.
- START: 1983/1983 PASS.
- Windows / Windows 7 / macOS Intel+ARM: SUCCESS.
- Defender and post-scan integrity: PASS.
- Publisher #48155254833 / run #155: SUCCESS.
- Release read-back: v10.29-r5, prerelease=true, exactly 8 assets; Stable/Latest remains v10.29-r1.
- Publisher preflight had one stalled macOS Intel runner; no product-code change was made. A comment-only retrigger cancelled the stale run and the fresh full gate passed.
- Multilingual living-doc sync started on `docs/10.29-r5-current-test`; recovery #59 follows after docs merge.


## 08.12.2026 — Recovery 10.29-r5 TEST public close marker

- Multilingual docs were synchronized and merged as `6c3fe706354504a94447673708c3c00aa982feef`; docs validation #48157964342 SUCCESS.
- Created separate Drive checkpoint #59: `59_CURRENT_DOCS_2026-12-08_10.29-r5_TEST` / `1SKM3J1YHE8CVxBc2_xfJR3tPXjW0uHLP`; historical #58 was not modified.
- #59 contains exactly 10 standard recovery documents.
- First full source-vs-Drive read-back passed **10/10 exact**.
- Private TAXO_PROFILE recorded first-pass evidence, was refreshed in the same #59, and matched exact **440/440**.
- Repeated full source-vs-Drive read-back passed **10/10 exact** with counts: profile 440/440; HANDOFF 34/34; PROJECT_STATE 474/474; WORKLOG 2523/2523; CHECKPOINT 32/32; RELEASE_INDEX 124/124; PRODUCT_STATUS 302/302; START 89/89; README 276/276; storage/AI 274/274.
- Recovery `10.29-r5 TEST` is **CLOSED / COMPLETE** at this public marker. Post-marker same-folder refresh and final 10/10 read-back are evidence only and do not reopen recovery.
- Stable/Latest remains v10.29-r1; Current Test remains v10.29-r5; no Stable promotion.


## 09.12.2026 — 10.29-r6 Current Test published and verified

- Issue #290 bounded behavior-preserving slice: `format_hours`, `_month_export_items`, `_default_export_day_type` moved from `main.py` to `src/taxo/report_export_values.py`.
- `main.py`: 15 018 → 15 004 lines; historical access preserved.
- Exact immutable product source/tag target: `637356e7c5df694d68f4119e2231e696a8887308`.
- START #48273921458: **1990/1990 PASS**.
- Windows #48273921729 / Windows 7 #48273921443 / macOS Intel+ARM #48273921463: SUCCESS.
- Windows/Win7 Microsoft Defender and post-scan integrity: PASS.
- Publisher #48389929945 / run #156: SUCCESS; `v10.29-r6` published with exactly 8 assets, prerelease=true.
- Stable/Latest remains `v10.29-r1`; no Stable promotion.
- Multilingual living-document synchronization started; separate recovery #60 remains open until Drive mirror and final 10/10 read-back are complete.


## 09.12.2026 — 10.29-r6 multilingual documentation synchronized

- Public documentation PR #922 merged as `247b242d1a327e3f971e73c1f327bde73ebbe6ee`.
- Exactly 105 living documentation files synchronized across UA / EN / DE / ES / FR / KO / JA / zh-CN.
- Documentation validation passed; historical r5 and earlier release records remain historical and unchanged.
- Stable/Latest remains `v10.29-r1`; Current Test remains `v10.29-r6`.
- Recovery #60 remains IN PROGRESS only because a separate Drive mirror and final 10/10 exact read-back are still pending; do not mark it CLOSED.


## 09.12.2026 — Recovery 10.29-r6 TEST public close marker

- Multilingual docs were synchronized in 105 living files across UA / EN / DE / ES / FR / KO / JA / zh-CN and merged as `247b242d1a327e3f971e73c1f327bde73ebbe6ee`.
- Created separate Drive checkpoint #60: `60_CURRENT_DOCS_2026-12-09_10.29-r6_TEST` / `1L1IFFVWZo3KeyygkoJ1yc6DNWAJ6AxOg`; historical #59 was not modified.
- #60 contains exactly 10 standard recovery documents.
- First full source-vs-Drive read-back passed **10/10 exact**.
- Private TAXO_PROFILE recorded first-pass evidence, was refreshed in the same #60, and matched exact **491/491**.
- Repeated full source-vs-Drive read-back passed **10/10 exact** with counts: profile 491/491; HANDOFF 30/30; PROJECT_STATE 496/496; WORKLOG 2548/2548; CHECKPOINT 20/20; RELEASE_INDEX 125/125; PRODUCT_STATUS 310/310; START 89/89; README 281/281; storage/AI 274/274.
- Recovery `10.29-r6 TEST` is **CLOSED / COMPLETE** at this public marker. Post-marker same-folder refresh and final 10/10 read-back are evidence only and do not reopen recovery.
- Stable/Latest remains v10.29-r1; Current Test remains v10.29-r6; no Stable promotion.

## 09.12.2026 — 10.29-r7 Current Test published; recovery #61 started
- Issue #290 bounded behavior-preserving extraction: `_extract_date_from_ui`, `_apply_date_to_ui`, `ctrl_shortcut_action` → `src/taxo/ui_input_values.py`; `main.py` 15 004 → 14 968.
- Exact immutable product source/tag target: `37746c603665ba10be3bd238f595f7d832c35753`.
- Exact-source START #48406398384: **1999/1999 PASS**.
- Windows #48406398378 / Windows 7 #48406398437 / macOS #48406400464: SUCCESS.
- Windows/Win7 Defender + post-scan integrity: PASS.
- Publisher #48409222176 / run #157: SUCCESS; `v10.29-r7` published with exactly 8 assets, prerelease=true.
- Stable/Latest remains `v10.29-r1`; no Stable promotion.
- Multilingual living-document sync started for UA/EN/DE/ES/FR/KO/JA/zh-CN.
- Recovery #61 remains IN PROGRESS until separate Drive mirror and full 10/10 exact read-back are complete.

## 09.12.2026 — Recovery 10.29-r7 TEST public close marker
- Public multilingual docs were synchronized in 105 living files across UA / EN / DE / ES / FR / KO / JA / zh-CN and merged as `ca1e3f4dcdebb703f656fbddd2a39c29d180a3bf`; docs-only validation #48411311640 SUCCESS.
- Created separate Drive checkpoint #61: `61_CURRENT_DOCS_2026-12-09_10.29-r7_TEST` / `10vfWp9ftvuuT4L8_PJIF9mqFbuWHLbsg`; historical #60 was not modified.
- #61 contains exactly 10 standard recovery documents.
- First full source-vs-Drive read-back: **10/10 exact PASS**.
- Private TAXO_PROFILE refreshed from the first-pass record; repeated full source-vs-Drive read-back: **10/10 exact PASS**.
- Repeated counts: profile 532/532; HANDOFF 30/30; PROJECT_STATE 519/519; WORKLOG 2567/2567; CHECKPOINT 19/19; RELEASE_INDEX 126/126; PRODUCT_STATUS 318/318; START 89/89; README 288/288; storage/AI 274/274.
- Recovery `10.29-r7 TEST` is **CLOSED / COMPLETE** at this public marker. Post-marker same-folder refresh and final 10/10 read-back are evidence only and do not reopen recovery.
- Stable/Latest remains v10.29-r1; Current Test remains v10.29-r7; no Stable promotion.

## 10.12.2026 — 10.29-r8 Current Test published; recovery #62 started
- Issue #290 bounded behavior-preserving extraction: `schedule_audit_day_status_text` → `src/taxo/schedule_audit_values.py`; `main.py` 14 968 → 14 957.
- Candidate gate head `779d481dfe57c15a699a0cbd6053dc63e662b199`: START 2006/2006 + Windows/Win7/macOS Intel+ARM + Defender/integrity PASS.
- Final exact immutable product source/tag target: `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`.
- Exact-source START #48562874685: **2007/2007 PASS**.
- Windows #48562874825 / Windows 7 #48562874697 / macOS #48562874746: SUCCESS.
- Windows/Win7 Defender + post-scan integrity: PASS.
- Publisher #48566023401 / run #158: SUCCESS; `v10.29-r8` published with exactly 8 assets, prerelease=true.
- Stable/Latest remains `v10.29-r1`; no Stable promotion.
- Multilingual living-document sync started for exactly 105 files across UA/EN/DE/ES/FR/KO/JA/zh-CN.
- Recovery #62 remains IN PROGRESS until separate Drive checkpoint, full 10/10 exact read-backs, private TAXO_PROFILE refresh and public CLOSED marker are complete.

## 10.12.2026 — Recovery 10.29-r8 TEST public close marker
- Public multilingual docs were synchronized in exactly 105 living Markdown files across UA / EN / DE / ES / FR / KO / JA / zh-CN and merged as `b5e9d36815ce3448a0d2ef194c9b6a8e5e6a2701`; docs validation #48601145252 SUCCESS.
- Created separate Drive checkpoint #62: `62_CURRENT_DOCS_2026-12-10_10.29-r8_TEST` / `1fgwniOwr8AgFfc9FZ8SSwR32clGWN95g`; historical #61 was not modified.
- #62 contains exactly 10 standard recovery documents.
- First full source-vs-Drive read-back: **10/10 exact PASS**.
- Private TAXO_PROFILE recorded first-pass evidence, was refreshed in the same #62, and matched exact **573/573**.
- Repeated full source-vs-Drive read-back passed **10/10 exact** with counts: profile 573/573; HANDOFF 23/23; PROJECT_STATE 541/541; WORKLOG 2587/2587; CHECKPOINT 18/18; RELEASE_INDEX 127/127; PRODUCT_STATUS 326/326; START 89/89; README 296/296; storage/AI 274/274.
- Recovery `10.29-r8 TEST` is **CLOSED / COMPLETE** at this public marker. Post-marker same-folder refresh and final 10/10 read-back are evidence only and do not reopen recovery.
- Stable/Latest remains v10.29-r1; Current Test remains v10.29-r8; no Stable promotion.

## 10.12.2026 — 10.29-r8 promoted to Stable/Latest; Stable docs/recovery #63 started
- Owner-approved promotion reused existing immutable `v10.29-r8`; exact product source/tag target remains `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`.
- Stable PR #937 passed START **2007/2007**, Windows, Windows 7, macOS Intel+ARM, Defender/integrity and merged as `e04a5c7f07bd746450c26988e7c04fb378a73ded`.
- Stable publisher #48631111429 / run #159 SUCCESS: `prerelease=false`, GitHub Latest, no rebuild/tag move.
- Seven package assets retained their asset IDs and SHA-256 digests while candidate filenames were renamed to clean Stable names; checksum manifest was regenerated only for filename entries.
- Previous Stable / rollback is `v10.29-r1`; there is no newer Current Test.
- Stable multilingual living-document sync started for exactly 105 files across UA/EN/DE/ES/FR/KO/JA/zh-CN.
- Stable recovery #63 remains IN PROGRESS until separate Drive checkpoint and full 10/10 exact closeout are complete.

## 10.12.2026 — Stable recovery 10.29-r8 #63 public close marker
- Stable/Latest is `v10.29-r8`, exact product source/tag target `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`; exactly 8 clean Stable assets; prerelease=false; GitHub Latest. Previous Stable / rollback remains `v10.29-r1`.
- Stable docs PR #938 merged as `a460214baf4b4ce16a3275f40f8a62fa09d2f5cb`; exactly 105 living Markdown files synchronized; validation #48633007773 SUCCESS.
- Stable description PR #939 merged as `89e371b89d972cbfe9a61d34da1669724d177bb6`; publisher #48637732330 / run #160 SUCCESS.
- Drive checkpoint #63: `63_CURRENT_DOCS_2026-12-10_10.29-r8_STABLE` / `1n-bXQLsord8s4dSuKDmwb9HLCCdOaKWM`; historical #62 unchanged.
- #63 contains exactly 10 standard recovery documents.
- First and repeated full source-vs-Drive read-backs passed **10/10 exact**.
- Repeated counts: profile 615/615; HANDOFF 23/23; PROJECT_STATE 551/551; WORKLOG 2604/2604; CHECKPOINT 22/22; RELEASE_INDEX 127/127; PRODUCT_STATUS 326/326; START 89/89; README 288/288; storage/AI 274/274.
- Stable recovery `10.29-r8` is **CLOSED / COMPLETE** at this public marker. Post-marker same-folder refresh and final 10/10 read-back are evidence only and do not reopen recovery.

## 10.12.2026 — Stable 10.29-r8 final multilingual documentation audit

- Recovery reconciliation found that several living documents had a correct r8 release-state banner but stale lower sections still describing r1/r2/r5/r6/r7 as current.
- Premature product PR #941 was closed **without merge**; `main`, version markers, DB/schema and product behavior were not changed.
- Documentation PR #942 merged as `33ada15db21cfeaa43a964f3e4bee4d42294d7b5`: 92 living README/docs/guides files aligned to Stable/Latest `v10.29-r8` across UA/EN/DE/ES/FR/KO/JA/zh-CN; docs-only validation #48643128137 SUCCESS.
- Direct post-merge read-back found one remaining stale r1 no-migration sentence in the Stable update block.
- Follow-up PR #943 merged as `a8210ab2bdbb31c320f319d253a1c41fa168b669`: exactly 64 guide files (8 guide types × 8 languages) aligned to the r8 no-migration statement; docs-only validation #48644148467 SUCCESS.
- Stable/Latest remains `v10.29-r8`; Previous Stable / rollback remains `v10.29-r1`; no newer Current Test exists.
- No product code, release marker, tag, asset, DB/schema, UI/business behavior, storage/backup contract or user data changed.
- Next recovery action is evidence-only: refresh the standard 10 documents in existing Drive checkpoint #63 and perform final exact 10/10 read-back. No automatic r9 start.


## 11.12.2026 — Stable 10.29-r8 Portable packaging maintenance COMPLETE

- Final public-readiness audit found one packaging-only defect: all four Stable Portable ZIP filenames were clean, but their internal top-level folders still used `Taxo_v10_29_candidate_r8_...`.
- Owner explicitly authorized fixing the existing Stable `10.29-r8` without creating a new revision; application code/version, DB/schema, user data and business behavior were not changed.
- PR #947 added `scripts/repack_stable_portable.py`, publisher integration and regression guards. PR gate: START #48752627897 — **2010/2010 PASS**; Windows #48752628191 / Win7 #48752627770 / macOS #48752627771 — SUCCESS.
- First maintenance publisher #48753810141 / run #161 failed closed before asset replacement because Python `zipfile` normalizes a zero Windows `external_attr`; product/tag remained intact.
- PR #948 accepted only that harmless normalization while retaining payload SHA-256 and meaningful ZIP metadata checks. PR gate: START #48754077658 — **2011/2011 PASS**; Windows #48754077416 / Win7 #48754077365 / macOS #48754077320 — SUCCESS.
- PR #948 merged as `c65a596e1385265fa339c2d917e2b915534096fc`.
- Stable publisher #48755222568 / run #162 — **SUCCESS**. All four Portable ZIPs logged `Stable internal root normalized; payload bytes preserved`.
- Final Portable SHA-256: Windows x64 `88f973074677c7013811763f1b7ac514206fdca54d81331f301c53ffbdf8ba66`; Win7 x64 `c078b2bc8f8299c5b41b539e4f582a64b6ce305986efb559cd720fd6c71bfba7`; macOS arm64 `7ae24dc8abac97dab3142e8627538410d4c051960e7bb320dee36537c0a445df`; macOS x86_64 `edb67e42d65527b90ad325d148f8036b0ab5d2aadcf30d0b53f6f3ad170f4869`.
- Setup Windows/Win7 and START retained their previous IDs/digests. Final checksum manifest SHA-256: `7d3258610ffd1091111abc50a8f447b49dd96c1f26056e25287f28d859e924ae`.
- Final release read-back: `v10.29-r8`, exact tag/source `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, prerelease=false, draft=false, exactly 8 assets; no newer Current Test; no r9 created.


## 11.12.2026 — Issue #290 re-scoped: architecture balance, not mechanical splitting

- Owner reviewed the current architecture state and explicitly agreed that continuing to split `main.py` by inertia would create the opposite problem: too many small files.
- Fresh live inventory on `main` `a97aa45bd9b6df51b2a52dd9e9df5e2825e73f31`: `main.py` = **14 957 lines / ~748 KiB**; `src/taxo` = **213 Python modules**; **113 < 10 KiB**; **62 < 5 KiB**; **53** version-specific/historical modules.
- Issue #290 title/body were rewritten. New objective: maintain coherent domain boundaries without either new monoliths or excessive fragmentation.
- Permanent rule: no product revision solely for mechanical 2–5 helper extraction; no arbitrary target size for `main.py`; no one-file-per-helper strategy.
- New functionality should use an existing coherent domain owner. Legacy extraction is justified only for a whole meaningful block when that area is actively changed or blocks safe work/testing.
- Old `v10..._features.py` residue should be evaluated for safe consolidation when touched; do not automatically add another version-specific layer.
- #290 remains OPEN as **PAUSED / maintenance guard** and is not the automatic source of 10.29-r9/r10.
- This decision changes no application code, version, DB/schema, release/tag/assets, user data or business behavior.

## 16.12.2026 — інтегровано виправлення інтерфейсу, PR #951

За командою власника «інтегруй» зміни увійшли в `main` як `ddb603b131fabe597a7f04fbb53344370cde6c47`. Вміст збігається з перевіреним комітом `754cf0048c925b853296eebb03f1ef347c689e04`. Це підготовка до 10.29-r9. Маркери версії залишилися 10.29-r8. Stable/Latest v10.29-r8 і резервна v10.29-r1 незмінні. Нової тестової збірки для користувачів ще немає. Для відтворення Stable використовувати тег, а не поточний main.

- У звіті документів авто можна відкрити останній збережений файл за час роботи вікна. Підсумок переноситься за шириною. Після помилки автоматичного відкриття видно, що файл створено.
- У перегляді наказу кнопки залишаються доступними на малих екранах. Десять форм маршрутів, ТО, ремонту й тахографа запитують про відкидання змін при скасуванні та закритті.
- GitHub Actions на перевіреному коміті пройшли успішно. START 2013/2013 (#49760962263), Windows #49760962224, Win7 #49760962316, macOS Intel та ARM #49760962221. Перевірки Defender і цілісності пройдено.
- #164 і #556 залишаються відкритими. Перевірки на фізичних дисплеях за різного масштабування ще потрібні. #290 залишається на паузі.

## 16.12.2026 — опубліковано [10.29-r9 для тестування](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)

Stable/Latest — v10.29-r8. Попередня стабільна — v10.29-r1. Current Test — v10.29-r9 (prerelease, 8 файлів). Номер r9 видано, повторно не використовувати. Наступна можлива ревізія — 10.29-r10.

PR #953 об'єднав перевірений коміт `ba884eb92404ca0953cc8a2103af9314bc969e9d` із main (`d0f886e23b236edc451fd99bded072f0319faf31`). Дерева файлів ідентичні. Тег v10.29-r9 вказує на перевірений коміт. START #49772438867 — 2013/2013. Windows #49772438884, Win7 #49772438981, macOS Intel та ARM #49772438921, Defender, цілісність і публікація #49773638120 — успішно. Stable не змінено.

Очікується ручна перевірка довгого наказу, підсумків і повторного відкриття звіту авто, попереджень про незбережені зміни. [Опис і сценарії](https://github.com/RomanZavadaM/Taxo/blob/main/docs/releases/RELEASE_NOTES_v10.29-r9.md). Не переводити в Stable без рішення власника.

## 16.12.2026 — Stable/Latest v10.29-r9

**16.12.2026 · [Стабільна 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9) · [Попередня 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)**

- У звіті документів авто виберіть PDF або Excel і натисніть «Зберегти…». «Відкрити останній» відкриває останній успішно записаний файл у цьому вікні. Зміна формату або скасування запису не замінює його.
- У перегляді наказу прокручуйте текст. Кнопки створення документів, друку й закриття залишаються доступними. Редагувати можна лише накази, для яких дозволено зміни.
- У формах маршрутів, ТО, ремонту та інтервалів тахографа хрестик і «Скасувати» запитують підтвердження, якщо дані змінено. Виберіть «Ні», щоб продовжити редагування, або «Так», щоб відкинути зміни.

Код випуску `ba884eb92404ca0953cc8a2103af9314bc969e9d`. Вісім файлів. Перевірено 2013 тестів, збірки Windows, Windows 7, macOS Intel та Apple Silicon, Microsoft Defender і цілісність пакетів. Схему бази не змінено. Новішої тестової версії немає.

Власник прийняв 10.29-r9 і доручив перевести її в стабільну. PR #951 — інтерфейс, #953 — тестова збірка, #955 — стабільний випуск (a8a4b78fe58c418ecd75c88bc933ffd59b72d51f). GitHub Actions #49793695161 опублікував наявний випуск без переміщення тегу. Вміст програм збережено, назви пакетів і кореневих папок Portable приведено до стабільного формату.

Перевірки коду випуску — START #49772438867, Windows #49772438884, Windows 7 #49772438981, macOS #49772438921. Повторна перевірка під час переведення — #49792551242, #49792550896, #49792550859, #49792551030.

Версія 10.29-r9 видана. Наступна можлива ревізія 10.29-r10. Перед новою роботою звірити main, PR, Actions і Releases. #164 і #556 залишаються відкритими для подальшої перевірки зручності, клавіатури й масштабу фізичних дисплеїв. #290 на паузі. Не починати механічне дроблення коду.
