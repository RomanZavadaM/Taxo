# CHECKPOINT_CURRENT — Taxo

**01.12.2026 — Stable/Latest v10.27-r1; Current Test v10.27-r2.**

## Exact anchors
- Stable: `v10.27-r1` / `2aed24532792c5c94a6a235ab69961891f1e30da` / 8 assets / prerelease=false.
- Current Test: `v10.27-r2` / `689813d2faa67a8e46a6f1c25e696841d9fa2a4a` / 8 assets / prerelease=true.
- START #46703479214 — 1843/1843 PASS; Windows #46703478995; Win7 #46703478956; macOS #46703479192 — SUCCESS; Windows/Win7 Defender + integrity PASS.
- Publisher #46706005312 — SUCCESS.
- markers: stable `10.27-r1`; full `10.27-r2`.

## Architecture r2
- Issue #290 OPEN.
- `parse_attestation_period` + `format_attestation_period` → `src/taxo/attestation_period.py`.
- compatibility re-export preserved.
- `main.py` 15 597 → **15 579**.
- no business/schema/plan-fact/storage/user-data change.
- route schedule parser remains deferred due shared `time_to_minutes`.

## Recovery r2 — CLOSED / COMPLETE
- Public documentation synchronization is this step.
- Next: private `profile/taxo` → Drive `33_CURRENT_DOCS_2026-12-01_10.27-r2_TEST` exactly 10 documents → full 10/10 read-back → final public/private marker → repeated 10/10 read-back.
- No 10.27-r3 code may start before CLOSED / COMPLETE.

## Next product slice
Issue #769: full localization for uk/en/de/es/fr/ko/ja/zh-CN across runtime UI, installer and current documentation. Stable r1 remains unchanged unless owner explicitly promotes another release.

- Public recovery/docs base: `275d290e1e881481957d98dfe0943b5833c15caa`.
- Private final first-pass anchor: `68568c6ea4f5a2d19d5be25a14ab6103c56f3278`.
- Drive checkpoint `33_CURRENT_DOCS_2026-12-01_10.27-r2_TEST` / `1j9NQhAzW5K26_qXbtMD8n32YpO1BrCz9`: exactly 10 documents; first full 10/10 read-back PASS.
- After this marker merges, refresh changed recovery copies + TAXO_PROFILE in the same folder and repeat 10/10 as final mirror verification.
