# 운영 및 STOIR

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-08:** **Stable/Latest = v10.29-r1**, 정확한 소스 `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 이름이 정리된 Stable 자산 8개입니다. **Current Test = v10.29-r3**, 변경 불가한 정확한 소스 `8aaf225787548759f9e2c31416a16d9e1c809159`, 자산 8개, prerelease=true. START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/무결성 PASS, publisher #48076529394 / run #153 SUCCESS. r3는 Issue #290의 작은 동작 보존형 분리 작업으로, `monthly_shift_report_filename`, `_monthly_shift_print_cell`, `_split_month_days_a4`를 `main.py`에서 `src/taxo/monthly_shift_values.py`로 옮겼습니다. `main.py`는 15,120 → 15,057줄입니다. UI, DB/schema, plan/fact, 계산 및 보고서 내용, storage/backup, 공식 양식, 사용자 데이터는 변경되지 않았습니다. Issues #164/#290/#556은 OPEN 상태입니다.
<!-- TAXO_RELEASE_STATE_END -->

운영 영역은 노선, 운전자–차량 쌍, 운행 문서, 명령, 준비 문서를 다룹니다.

명령에는 여러 직원/차량과 명시적 쌍을 포함할 수 있고 참여자를 편집할 수 있습니다. 회사 절차에서 요구하면 서명된 종이가 최종 근거입니다.

운행 문서는 계획/노선에서 생성되는 출력으로 날짜 탐색, 다일 노선, 계획/실제 주행거리, 배정, 문서 경고를 지원합니다.

STOIR는 정비/수리 사실과 별도 수리 요청을 저장합니다. 이벤트/요청에 첨부한 실제 파일은 `Data/STOIRDocuments`로 복사되고 정확한 차량/레코드에 연결됩니다. 원본은 이동/삭제하지 않으며 크기/해시/작업공간 경계를 검사합니다. 전체 백업은 파일과 메타데이터를 포함합니다.

## Stable 10.29-r1 — 업데이트

- Stable/Latest는 **v10.29-r1**, exact product source는 `f91b204013de3eed8ce475dd88cfb422e39dffdf`, canonical asset은 8개입니다.
- 최상위 직접 진입점 **근무시간표 / 일정 / 보고서**가 복원되었고 **직원 → 등록부 / 계획 / 근무시간표 / 보고서**는 추가 경로로 유지됩니다.
- 공개 Stable 패키지는 내부 `candidate` 표시 없는 `Taxo_v10_29_r1_...` 이름을 사용합니다. 7개 ZIP/EXE/START asset은 재빌드하지 않았고 동일한 asset ID/SHA-256을 유지합니다. checksum manifest만 새 파일명에 맞게 갱신했습니다.
- Workspace 데이터는 release에 포함되지 않습니다. 업데이트 전에 backup을 만들고, 10.29-r1에는 데이터 마이그레이션이 필요하지 않습니다.
