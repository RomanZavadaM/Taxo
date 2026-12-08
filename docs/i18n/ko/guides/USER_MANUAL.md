# Taxo 사용자 설명서

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-08:** **Stable/Latest = v10.29-r1**, 정확한 소스 `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 이름이 정리된 Stable 자산 8개입니다. **Current Test = v10.29-r3**, 변경 불가한 정확한 소스 `8aaf225787548759f9e2c31416a16d9e1c809159`, 자산 8개, prerelease=true. START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/무결성 PASS, publisher #48076529394 / run #153 SUCCESS. r3는 Issue #290의 작은 동작 보존형 분리 작업으로, `monthly_shift_report_filename`, `_monthly_shift_print_cell`, `_split_month_days_a4`를 `main.py`에서 `src/taxo/monthly_shift_values.py`로 옮겼습니다. `main.py`는 15,120 → 15,057줄입니다. UI, DB/schema, plan/fact, 계산 및 보고서 내용, storage/backup, 공식 양식, 사용자 데이터는 변경되지 않았습니다. Issues #164/#290/#556은 OPEN 상태입니다.
<!-- TAXO_RELEASE_STATE_END -->


## 탐색
인사, 근태, 일정, 차량, 노선, 문서, 운행기록계, 보고서, 설정. 운영 영역에는 명령, 서신, 교육, 실습, STOIR가 포함됩니다.

## 인사
직원은 한 번만 생성하고 역할에 기간을 둡니다. 문서의 “필수”와 “유효기간 관리”는 독립입니다. 선택 파일은 관리 작업공간으로 복사됩니다. 지원되는 공식 XLSX는 적용 전 미리보기하며 빈 외부 값은 로컬 값을 지우지 않습니다.

## 계획/실적
계획과 실적은 별개입니다. 월간 계획, 세부 근무, 근무제, 부재는 확정 실적을 몰래 덮어쓰지 않습니다. 운전자 노선 일정은 일반 인사 계획과 분리됩니다.

## 차량/TCC
차량 카드에는 등록, 소유/사용, 주행거리, 문서가 있습니다. 여러 문서를 동시에 활성화할 수 있고 보관은 명시적입니다. TCC 배정과 운영 운전자 배정은 분리됩니다.

## 운영
노선은 정확한 시간 시나리오를 가집니다. 운행 문서는 계획/노선에서 생성되고 다일 운행, 주행거리, 문서 경고를 지원합니다. 명령은 직원, 차량/쌍, DOCX/PDF/JPG를 지원합니다.

## 문서/서신
카탈로그는 파일을 복제하지 않습니다. **선택 항목 열기**는 파일, **원본으로 이동**은 레코드를 엽니다. 종이 서명과 스캔은 별도 사실입니다. 서신은 수신/발신, 첨부, 실제 송수신, 상태, 기한, 사건을 관리합니다.

## 교육/STOIR/운행기록계
문서를 만든 것만으로 교육 완료가 되지 않습니다. STOIR는 이벤트/요청과 실제 첨부를 저장합니다. 운행기록계 자동 인식은 수동 확인 전 후보입니다.

## 백업
정기 백업과 장비 이전 전 전체 복사본을 사용하고 새/시험 위치에서 복원을 검증합니다.

## Stable 10.29-r1 — 업데이트

- Stable/Latest는 **v10.29-r1**, exact product source는 `f91b204013de3eed8ce475dd88cfb422e39dffdf`, canonical asset은 8개입니다.
- 최상위 직접 진입점 **근무시간표 / 일정 / 보고서**가 복원되었고 **직원 → 등록부 / 계획 / 근무시간표 / 보고서**는 추가 경로로 유지됩니다.
- 공개 Stable 패키지는 내부 `candidate` 표시 없는 `Taxo_v10_29_r1_...` 이름을 사용합니다. 7개 ZIP/EXE/START asset은 재빌드하지 않았고 동일한 asset ID/SHA-256을 유지합니다. checksum manifest만 새 파일명에 맞게 갱신했습니다.
- Workspace 데이터는 release에 포함되지 않습니다. 업데이트 전에 backup을 만들고, 10.29-r1에는 데이터 마이그레이션이 필요하지 않습니다.
