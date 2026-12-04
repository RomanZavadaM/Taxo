# Taxo 시스템 개요

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-04:** Stable/Latest는 **v10.28-r3**입니다. Current Test는 **v10.28-r4**, exact product source `2e08336a507d2599d666b3354870964e8a7f40df`, 8 assets이며 START 1918/1918, Windows/Windows 7/macOS Intel+ARM, Defender/integrity가 모두 PASS입니다. r4는 아키텍처 전용 변경으로 duration-value helper를 `src/taxo/duration_values.py`로 이동했으며 사용자 동작, DB/schema, plan/fact, storage/backup, 사용자 데이터와 공식 우크라이나어 출력은 변경하지 않습니다.
<!-- TAXO_RELEASE_STATE_END -->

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


## Current Test 10.28-r4 — 아키텍처 경계
Duration-value 변환 helper는 이제 `src/taxo/duration_values.py`에 있으며 기존 `main.<name>` 접근은 유지됩니다. `main.py`는 15,414줄입니다. UI/업무 동작과 데이터/저장 계약은 변경되지 않습니다.
