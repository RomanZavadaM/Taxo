# 빠른 시작 — Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-08:** **Stable/Latest = v10.29-r1**, 정확한 소스 `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 이름이 정리된 Stable 자산 8개입니다. **Current Test = v10.29-r3**, 변경 불가한 정확한 소스 `8aaf225787548759f9e2c31416a16d9e1c809159`, 자산 8개, prerelease=true. START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/무결성 PASS, publisher #48076529394 / run #153 SUCCESS. r3는 Issue #290의 작은 동작 보존형 분리 작업으로, `monthly_shift_report_filename`, `_monthly_shift_print_cell`, `_split_month_days_a4`를 `main.py`에서 `src/taxo/monthly_shift_values.py`로 옮겼습니다. `main.py`는 15,120 → 15,057줄입니다. UI, DB/schema, plan/fact, 계산 및 보고서 내용, storage/backup, 공식 양식, 사용자 데이터는 변경되지 않았습니다. Issues #164/#290/#556은 OPEN 상태입니다.
<!-- TAXO_RELEASE_STATE_END -->


Windows는 Setup/Portable, Windows 7 SP1 x64는 전용 Windows7_x64, macOS는 arm64/x86_64를 제공합니다. START.bat는 주로 소스 시험용입니다. ZIP 안에서 직접 실행하지 말고 전체를 먼저 풉니다.

첫 실행 시 `TaxoData` 같은 별도 작업공간을 선택합니다. DB, 문서, 스캔, 백업, Output, 로그가 여기에 저장됩니다.

회사 → 직원/운전자 → 차량 → 노선 → 문서 번호 → 일정 → 근로시간 순서로 채웁니다. 실제 운영, 대량 수정, 업데이트 전 백업합니다.

Stable 10.29-r1는 우크라이나어, 영어, 독일어, 스페인어, 프랑스어, 한국어, 일본어, 중국어 간체를 지원합니다. 메뉴의 **언어**에서 선택하면 저장되고 재시작 후 적용됩니다. 현지화는 표시만 바꾸며 업무 데이터나 공식 우크라이나어 출력 양식을 다시 쓰지 않습니다.

SMB/NAS는 작업공간 잠금 규칙을 따릅니다. OneDrive/Dropbox/Google Drive에서는 첫 PC의 Taxo를 닫고 동기화 후 다른 PC에서 엽니다.

업데이트 후 시작, 작업공간, 역할, 근태 하루, 차량 문서, 문서 카탈로그, 백업/복원을 점검합니다.

## Stable 10.29-r1 — 업데이트

- Stable/Latest는 **v10.29-r1**, exact product source는 `f91b204013de3eed8ce475dd88cfb422e39dffdf`, canonical asset은 8개입니다.
- 최상위 직접 진입점 **근무시간표 / 일정 / 보고서**가 복원되었고 **직원 → 등록부 / 계획 / 근무시간표 / 보고서**는 추가 경로로 유지됩니다.
- 공개 Stable 패키지는 내부 `candidate` 표시 없는 `Taxo_v10_29_r1_...` 이름을 사용합니다. 7개 ZIP/EXE/START asset은 재빌드하지 않았고 동일한 asset ID/SHA-256을 유지합니다. checksum manifest만 새 파일명에 맞게 갱신했습니다.
- Workspace 데이터는 release에 포함되지 않습니다. 업데이트 전에 backup을 만들고, 10.29-r1에는 데이터 마이그레이션이 필요하지 않습니다.
