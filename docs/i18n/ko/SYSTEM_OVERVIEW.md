# Taxo 시스템 개요

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-08:** **Stable/Latest = v10.29-r1**, 정확한 소스 `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 이름이 정리된 Stable 자산 8개입니다. **Current Test = v10.29-r3**, 변경 불가한 정확한 소스 `8aaf225787548759f9e2c31416a16d9e1c809159`, 자산 8개, prerelease=true. START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/무결성 PASS, publisher #48076529394 / run #153 SUCCESS. r3는 Issue #290의 작은 동작 보존형 분리 작업으로, `monthly_shift_report_filename`, `_monthly_shift_print_cell`, `_split_month_days_a4`를 `main.py`에서 `src/taxo/monthly_shift_values.py`로 옮겼습니다. `main.py`는 15,120 → 15,057줄입니다. UI, DB/schema, plan/fact, 계산 및 보고서 내용, storage/backup, 공식 양식, 사용자 데이터는 변경되지 않았습니다. Issues #164/#290/#556은 OPEN 상태입니다.
<!-- TAXO_RELEASE_STATE_END -->

## Historical Current Test 10.28-r8 — 작은 viewport의 차량 문서 보고서

**차량 문서 상태** 창에서 날짜, 두 필터, 요약, 작업을 각각 별도 행에 배치해 deterministic Tk 900×540 stress viewport에서도 확인된 컨트롤에 접근할 수 있습니다. 보고서 데이터, 문서 만료 규칙, PDF/XLSX 내용, 파일명 helper, storage는 변경되지 않으며 #556은 실제 DPI 및 더 넓은 수동 UI 검수를 위해 열린 상태입니다.


## Historical Current Test 10.28-r6 — 보고서 저장 흐름 통일

P-5, **차량 문서 상태**, 근무시간 보고서에서는 먼저 **PDF — 인쇄용** 또는 **Excel — 편집용**을 선택한 뒤 하나의 **저장…** 동작을 사용합니다. P-5의 **마지막 파일 열기**는 현재 선택한 형식의 마지막 파일을 엽니다. 저장 대화상자의 Control №340 명칭도 통일되었습니다. 보고서 내용과 계산은 변경되지 않습니다.

Taxo는 운송 사업자를 위한 데스크톱 정보 시스템입니다. 인사, 차량, 일정, 근로시간, 운행 문서, 명령, 서신, 교육, 문서, 정비, 운행기록계, 보고서, 백업을 하나의 작업공간에서 관리합니다.

## 주요 모듈
1. **인사** — 직원 카드, 기간이 있는 역할, 문서/유효기간, 일정, 근태, 보고서.
2. **운전자 및 근로시간** — 계획/실적, 분할 근무, 운전/근무/휴식, 60일 기록, 활동 증명.
3. **차량** — 차량 카드, 주행거리계, 문서, 관리 복사본, 로컬 문서 통제, TCC 배정.
4. **운영** — 노선, 운행 문서, 명시적 운전자–차량 쌍, 명령, 참여자.
5. **문서** — 템플릿, 준비된 DOCX/PDF, 개정, 종이 서명, 선택적 스캔, 논리 폴더, 원본 소유권을 유지하는 통합 카탈로그.
6. **서신** — 수신/발신, 번호, 첨부, 실제 송수신, 기한, 사건 및 연결.
7. **교육/실습** — 표준 프로그램, 계획, 직원 목록, 준비 문서, 별도 수행 증빙.
8. **STOIR** — 정비/수리 사실, 요청 및 관리 파일.
9. **운행기록계** — 아날로그 차트, 인식 후보, 수동 확인, 보고서.
10. **백업** — 경량 백업과 전체 작업공간 이전/복원.

## 저장
프로그램 파일과 작업 데이터는 분리됩니다. 작업공간에는 SQLite, 관리 문서 복사본, 스캔, Output, 백업, 보관 자료, 로그가 있습니다.

## 현지화
10.27-r3는 uk/en/de/es/fr/ko/ja/zh-CN 표시 계층을 추가합니다. 저장 업무 값의 기준은 우크라이나어입니다. 우크라이나어 공식 출력 양식은 자동 번역되지 않습니다.

## 안전 경계
자동 제안/인식은 사람이 확인해야 합니다. 국가 등록 데이터, 로컬 운영 데이터, 저장 파일은 서로 다른 소유권을 유지합니다.

## Stable 10.28-r3 — 아키텍처 경계
route schedule/time helper는 이제 `src/taxo/route_schedule.py`에 속하며 기존 `main.<name>` 접근은 import/re-export로 유지됩니다. r1/r2의 prepared DOCX/PDF 제안 파일명은 읽기 쉬우며 내부 ID를 노출하지 않습니다. DB/schema, plan/fact, workspace/storage, 사용자 데이터, 공식 우크라이나어 출력 양식은 변경되지 않습니다.


## Historical Test 10.28-r4 — 아키텍처 경계
Duration-value 변환 helper는 이제 `src/taxo/duration_values.py`에 있으며 기존 `main.<name>` 접근은 유지됩니다. `main.py`는 15,414줄입니다. UI/업무 동작과 데이터/저장 계약은 변경되지 않습니다.
