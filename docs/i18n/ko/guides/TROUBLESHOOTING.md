# 문제 해결

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-08:** **Stable/Latest = v10.29-r1**, 정확한 소스 `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 이름이 정리된 Stable 자산 8개입니다. **Current Test = v10.29-r3**, 변경 불가한 정확한 소스 `8aaf225787548759f9e2c31416a16d9e1c809159`, 자산 8개, prerelease=true. START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/무결성 PASS, publisher #48076529394 / run #153 SUCCESS. r3는 Issue #290의 작은 동작 보존형 분리 작업으로, `monthly_shift_report_filename`, `_monthly_shift_print_cell`, `_split_month_days_a4`를 `main.py`에서 `src/taxo/monthly_shift_values.py`로 옮겼습니다. `main.py`는 15,120 → 15,057줄입니다. UI, DB/schema, plan/fact, 계산 및 보고서 내용, storage/backup, 공식 양식, 사용자 데이터는 변경되지 않았습니다. Issues #164/#290/#556은 OPEN 상태입니다.
<!-- TAXO_RELEASE_STATE_END -->

**시작되지 않음:** 전체 패키지를 설치/압축해제하고 START.bat를 ZIP 안에서 실행하지 않습니다.

**작업공간을 열 수 없음:** 경로, 쓰기 권한, 잠금을 확인합니다. 동기화 폴더는 동기화 완료 후 사용하고 병행 사용하지 않습니다.

**문서 복사본 없음:** DB 경로만으로 실제 바이트 존재를 보장하지 않습니다. 관리 저장소와 전체 백업을 확인합니다. 원본/백업이 없으면 재생성할 수 없습니다.

**보고서에 실적 없음:** 계획과 실적은 별개입니다. 실적을 입력/확인하거나 명시적으로 계획 사용을 허용합니다.

**언어가 바뀌지 않음:** 10.27-r3는 재시작 후 저장 언어를 적용합니다.

**설치 언어 오류:** 설치 프로그램을 다시 시작해 8개 언어 중 선택합니다. 앱 언어는 Taxo에서 별도 선택합니다.

업데이트 후 시작, 작업공간, 역할, 차량 문서, 근태 하루, 카탈로그, 백업/복원을 확인합니다.

## Stable 10.29-r1 — 업데이트

- Stable/Latest는 **v10.29-r1**, exact product source는 `f91b204013de3eed8ce475dd88cfb422e39dffdf`, canonical asset은 8개입니다.
- 최상위 직접 진입점 **근무시간표 / 일정 / 보고서**가 복원되었고 **직원 → 등록부 / 계획 / 근무시간표 / 보고서**는 추가 경로로 유지됩니다.
- 공개 Stable 패키지는 내부 `candidate` 표시 없는 `Taxo_v10_29_r1_...` 이름을 사용합니다. 7개 ZIP/EXE/START asset은 재빌드하지 않았고 동일한 asset ID/SHA-256을 유지합니다. checksum manifest만 새 파일명에 맞게 갱신했습니다.
- Workspace 데이터는 release에 포함되지 않습니다. 업데이트 전에 backup을 만들고, 10.29-r1에는 데이터 마이그레이션이 필요하지 않습니다.
