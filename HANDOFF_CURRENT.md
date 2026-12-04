# HANDOFF_CURRENT — Taxo

**04.12.2026 — Stable/Latest = v10.28-r3; Current Test = v10.28-r4.**

## Підтверджена база
- Stable/Latest: `v10.28-r3`, exact immutable product source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 canonical assets, prerelease=false, GitHub Latest.
- Current Test: `v10.28-r4`, exact immutable product source `2e08336a507d2599d666b3354870964e8a7f40df`, 8 canonical assets, prerelease=true.
- r4 exact-source START — **1918/1918 PASS**; Windows/Win7/macOS Intel+ARM SUCCESS; Windows/Win7 Defender + post-scan integrity PASS.
- Test publisher #47425411982 SUCCESS.
- `.release/stable-current = 10.28-r3`; `.release/full-current = 10.28-r4`.
- r4: 7 helpers перетворення тривалості винесені з `main.py` у чистий `src/taxo/duration_values.py`; `main.py` 15 473 → **15 414**. UI/business behavior не змінено.
- Living-doc audit #834 уже виправив застарілі українські current-state описи перед r4.

## Recovery 10.28-r4 TEST — IN PROGRESS
- Product PR #835 merged as exact source `2e08336a507d2599d666b3354870964e8a7f40df`.
- Release-trigger PR #836 merged as `02c7f7af401ed3d749bb4575be36d48c350922e2`; publisher #47425411982 SUCCESS.
- Public multilingual docs are being synchronized now.
- Private profile/history and separate exactly-10 Drive TEST checkpoint still must be completed and read back before recovery can be CLOSED / COMPLETE.
- **Stop-rule:** no 10.28-r5 product code before r4 recovery is CLOSED / COMPLETE.

## Next
Finish r4 public/private/Drive recovery closeout. After CLOSED / COMPLETE, run a fresh live backlog audit and choose exactly one bounded next slice.
