# Taxo 사용자 설명서

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-07:** Stable/Latest는 **v10.28-r3**입니다. Current Test는 **v10.28-r10**, exact product source `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`, 8 assets이며 START 1944/1944, Windows/Windows 7/macOS Intel+ARM, Defender/integrity 모두 PASS이고 publisher #47789161383 SUCCESS입니다. r10은 Issue #290의 제한된 아키텍처 추출로 `_merge_dt_intervals`, `_subtract_dt_intervals` 두 개를 `main.py`에서 `src/taxo/datetime_intervals.py`로 이동했습니다. `main.py`는 15,172 → 15,141줄입니다. UI, DB/schema, plan/fact, attestation 규칙, storage/backup, 공식 양식 및 사용자 동작은 변경되지 않았습니다. Issue #290은 OPEN 상태를 유지합니다.
<!-- TAXO_RELEASE_STATE_END -->

## Current Test 10.28-r6 — 보고서 저장 흐름 통일

P-5, **차량 문서 상태**, 근무시간 보고서에서는 먼저 **PDF — 인쇄용** 또는 **Excel — 편집용**을 선택한 뒤 하나의 **저장…** 동작을 사용합니다. P-5의 **마지막 파일 열기**는 현재 선택한 형식의 마지막 파일을 엽니다. 저장 대화상자의 Control №340 명칭도 통일되었습니다. 보고서 내용과 계산은 변경되지 않습니다.

배차, 근로시간, 인사, 차량/노선, 운행기록계 담당자를 위한 설명서입니다.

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

## Stable 10.28-r3 — 업데이트

- Stable / Latest는 **v10.28-r3**, exact product source는 `18a3109524e5ca935d05e89f65baf6f9171d1747`, 검증된 asset은 8개입니다.
- v10.27-r4 대비 r1/r2는 준비된 DOCX/PDF의 제안 파일명에서 내부 ID를 제거하고 읽기 쉽게 만들며, r3은 아키텍처 전용으로 route schedule/time helper를 `src/taxo/route_schedule.py`로 이동합니다.
- r3은 UI/업무 동작, DB/schema, plan/fact, workspace/storage, 사용자 데이터, 공식 우크라이나어 출력 양식을 변경하지 않습니다.
- workspace 데이터는 release와 분리되어 있습니다. 업데이트 전 backup을 만들고, 데이터 마이그레이션은 필요하지 않습니다.
