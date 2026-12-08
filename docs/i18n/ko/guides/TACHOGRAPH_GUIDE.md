# 운행기록계 가이드

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-08:** **Stable/Latest = v10.29-r1**, 정확한 소스 `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 이름이 정리된 Stable 자산 8개입니다. **Current Test = v10.29-r3**, 변경 불가한 정확한 소스 `8aaf225787548759f9e2c31416a16d9e1c809159`, 자산 8개, prerelease=true. START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/무결성 PASS, publisher #48076529394 / run #153 SUCCESS. r3는 Issue #290의 작은 동작 보존형 분리 작업으로, `monthly_shift_report_filename`, `_monthly_shift_print_cell`, `_split_month_days_a4`를 `main.py`에서 `src/taxo/monthly_shift_values.py`로 옮겼습니다. `main.py`는 15,120 → 15,057줄입니다. UI, DB/schema, plan/fact, 계산 및 보고서 내용, storage/backup, 공식 양식, 사용자 데이터는 변경되지 않았습니다. Issues #164/#290/#556은 OPEN 상태입니다.
<!-- TAXO_RELEASE_STATE_END -->

Taxo는 아날로그 차트 스캔을 별도 원본 도메인으로 지원합니다.

절차: 운전자/차량/날짜 선택 → 스캔 추가/열기 → 자동 인식은 후보로만 사용 → 구간 검토/수정 → 확인 → 보고서/통계 사용.

스캔은 안정적인 ID로 저장되며 통합 카탈로그에서 read-only로 볼 수 있고 정확한 운행기록계 레코드로 이동할 수 있습니다.

자동 인식은 확정 사실이 아닙니다. 근로시간 분석에 사용하기 전 담당자가 확인해야 합니다. 운행기록계 DB와 스캔 파일은 기존 백업 규칙에 포함됩니다.


## 데이터 안전성과 언어 표시

Taxo의 언어 전환은 화면 표시만 바꿉니다. 운행 형태, 작업 상태, 활동 종류처럼 데이터베이스에 저장되는 업무 값은 기존의 우크라이나어 기준값을 그대로 유지합니다. 따라서 한국어 화면에서 항목을 선택하더라도 저장·복원·보고서 계산에 사용되는 내부 값은 변하지 않습니다. 공식 우크라이나어 출력 양식도 자동으로 번역하지 않습니다.

## Stable 10.29-r1 — 업데이트

- Stable/Latest는 **v10.29-r1**, exact product source는 `f91b204013de3eed8ce475dd88cfb422e39dffdf`, canonical asset은 8개입니다.
- 최상위 직접 진입점 **근무시간표 / 일정 / 보고서**가 복원되었고 **직원 → 등록부 / 계획 / 근무시간표 / 보고서**는 추가 경로로 유지됩니다.
- 공개 Stable 패키지는 내부 `candidate` 표시 없는 `Taxo_v10_29_r1_...` 이름을 사용합니다. 7개 ZIP/EXE/START asset은 재빌드하지 않았고 동일한 asset ID/SHA-256을 유지합니다. checksum manifest만 새 파일명에 맞게 갱신했습니다.
- Workspace 데이터는 release에 포함되지 않습니다. 업데이트 전에 backup을 만들고, 10.29-r1에는 데이터 마이그레이션이 필요하지 않습니다.
