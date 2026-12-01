# HANDOFF_CURRENT — Taxo

**01.12.2026 — Stable/Latest = v10.27-r1; Current Test = v10.27-r2.**

## Підтверджена база
- Stable/Latest: `v10.27-r1`, exact immutable source `2aed24532792c5c94a6a235ab69961891f1e30da`, 8 assets, prerelease=false, GitHub Latest.
- Current Test: `v10.27-r2`, exact immutable source `689813d2faa67a8e46a6f1c25e696841d9fa2a4a`, 8 assets, prerelease=true, draft=false.
- r2 exact-source proof: START #46703479214 — 1843/1843 PASS; Windows #46703478995; Win7 #46703478956; macOS #46703479192 — SUCCESS; Windows/Win7 Defender + integrity PASS.
- r2 publisher #46706005312 — SUCCESS.
- `.release/stable-current = 10.27-r1`; `.release/full-current = 10.27-r2`.
- r2: `parse_attestation_period` + `format_attestation_period` → `src/taxo/attestation_period.py`; `main.py` 15 597 → 15 579.
- Route parser remains deferred because of shared `time_to_minutes`; no duplication.
- No business/schema/plan-fact/storage/user-data behavior change.
- Issue #290 OPEN. Localization Issue #769 OPEN: next product priority after r2 recovery.

## Recovery r2 — CLOSED / COMPLETE
- Public recovery/docs merge: `275d290e1e881481957d98dfe0943b5833c15caa`.
- Private final first-pass anchor: `68568c6ea4f5a2d19d5be25a14ab6103c56f3278`.
- Drive checkpoint: `33_CURRENT_DOCS_2026-12-01_10.27-r2_TEST` / `1j9NQhAzW5K26_qXbtMD8n32YpO1BrCz9`.
- Exactly 10 standard documents; first full 10/10 read-back PASS.
- After this final public marker merges, refresh HANDOFF / PROJECT_STATE / CHECKPOINT_CURRENT / WORKLOG plus TAXO_PROFILE in the same Drive folder and repeat 10/10. This mirror verification does not alter product/tag/assets/Stable.

## Next
Finish r2 recovery completely. Only after CLOSED / COMPLETE start `10.27-r3` as the localization slice from Issue #769: runtime UI + installer + current documentation for uk/en/de/es/fr/ko/ja/zh-CN. Stable r1 must not move without owner command.
