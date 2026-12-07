# 빠른 시작 — Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-07:** Stable/Latest는 **v10.28-r3**입니다. Current Test는 **v10.28-r10**, exact product source `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`, 8 assets이며 START 1944/1944, Windows/Windows 7/macOS Intel+ARM, Defender/integrity 모두 PASS이고 publisher #47789161383 SUCCESS입니다. r10은 Issue #290의 제한된 아키텍처 추출로 `_merge_dt_intervals`, `_subtract_dt_intervals` 두 개를 `main.py`에서 `src/taxo/datetime_intervals.py`로 이동했습니다. `main.py`는 15,172 → 15,141줄입니다. UI, DB/schema, plan/fact, attestation 규칙, storage/backup, 공식 양식 및 사용자 동작은 변경되지 않았습니다. Issue #290은 OPEN 상태를 유지합니다.
<!-- TAXO_RELEASE_STATE_END -->

일반 작업에는 **Stable/Latest 10.28-r3**을 사용하십시오. Current Test는 v10.28-r8이며 Stable/Latest는 v10.28-r3을 유지합니다.

Windows는 Setup/Portable, Windows 7 SP1 x64는 전용 Windows7_x64, macOS는 arm64/x86_64를 제공합니다. START.bat는 주로 소스 시험용입니다. ZIP 안에서 직접 실행하지 말고 전체를 먼저 풉니다.

첫 실행 시 `TaxoData` 같은 별도 작업공간을 선택합니다. DB, 문서, 스캔, 백업, Output, 로그가 여기에 저장됩니다.

회사 → 직원/운전자 → 차량 → 노선 → 문서 번호 → 일정 → 근로시간 순서로 채웁니다. 실제 운영, 대량 수정, 업데이트 전 백업합니다.

Stable 10.28-r3는 우크라이나어, 영어, 독일어, 스페인어, 프랑스어, 한국어, 일본어, 중국어 간체를 지원합니다. 메뉴의 **언어**에서 선택하면 저장되고 재시작 후 적용됩니다. 현지화는 표시만 바꾸며 업무 데이터나 공식 우크라이나어 출력 양식을 다시 쓰지 않습니다.

SMB/NAS는 작업공간 잠금 규칙을 따릅니다. OneDrive/Dropbox/Google Drive에서는 첫 PC의 Taxo를 닫고 동기화 후 다른 PC에서 엽니다.

업데이트 후 시작, 작업공간, 역할, 근태 하루, 차량 문서, 문서 카탈로그, 백업/복원을 점검합니다.

## Stable 10.28-r3 — 업데이트

- Stable / Latest는 **v10.28-r3**, exact product source는 `18a3109524e5ca935d05e89f65baf6f9171d1747`, 검증된 asset은 8개입니다.
- 10.28 라인에서 r1/r2는 준비된 DOCX/PDF의 제안 파일명에서 내부 ID를 제거하고 읽기 쉽게 만들며, r3은 아키텍처 전용으로 route schedule/time helper를 `src/taxo/route_schedule.py`로 이동합니다.
- r3은 UI/업무 동작, DB/schema, plan/fact, workspace/storage, 사용자 데이터, 공식 우크라이나어 출력 양식을 변경하지 않습니다.
- workspace 데이터는 release와 분리되어 있습니다. 업데이트 전 backup을 만들고, 데이터 마이그레이션은 필요하지 않습니다.
