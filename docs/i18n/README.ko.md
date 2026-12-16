# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md) · 🇨🇳 [简体中文](README.zh-CN.md)

Taxo는 운송 사업자를 위한 데스크톱 시스템입니다. 직원과 차량, 근무표와 근로시간, 운행 문서, 명령서, 문서, 서신, 정비, 보고서, TCC 차량 명세서 및 백업을 다룹니다.

<!-- TAXO_RELEASE_STATE_START -->
> **[안정 버전 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [이전 버전 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

## 다운로드 · 10.29-r9

[Windows x64 Portable](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_Windows_x64_Portable.zip) · [Windows x64 Setup](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_Setup_Windows_x64.exe) · [Windows 7 x64 Portable](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_Windows7_x64_Portable.zip) · [Windows 7 x64 Setup](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_Setup_Windows7_x64.exe) · [macOS Apple Silicon](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_macOS_arm64_Portable.zip) · [macOS Intel](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_macOS_x86_64_Portable.zip) · [START](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_START.zip) · [SHA-256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/SHA256SUMS_v10_29_r9.txt)

Windows에서는 휴대용 ZIP 전체를 별도 폴더에 풀고 Taxo.exe를 실행하세요. Windows 7 전용 버전도 있습니다. Mac은 Apple Silicon의 경우 arm64, Intel의 경우 x86_64를 선택하세요.

업데이트 전에 작업 폴더를 백업하세요. 데이터베이스 구조가 그대로 유지되므로 데이터 이전이 필요하지 않습니다.

## Taxo 10.29-r9

차량 서류 보고서에서 PDF 또는 Excel을 선택하고 저장하세요. ‘최근 파일 열기’는 현재 창에서 마지막으로 저장에 성공한 파일을 엽니다. 형식을 바꾸거나 저장을 취소해도 이전 파일을 다시 열 수 있습니다.

명령서 미리보기에서 본문을 스크롤하세요. 문서 생성, 인쇄 및 닫기 버튼은 계속 표시됩니다. 수정이 허용된 명령서만 편집할 수 있습니다.

노선, 정비, 수리 또는 타코그래프 구간을 변경하고 창을 닫거나 취소하면 확인 메시지가 나타납니다. 계속 편집하려면 ‘아니요’, 변경을 버리려면 ‘예’를 선택하세요.

## 언어 지원

Taxo 10.27-r4는 애플리케이션 UI를 **우크라이나어, 영어, 독일어, 스페인어, 프랑스어, 한국어, 일본어, 중국어 간체**로 제공합니다. 언어 선택기는 애플리케이션 메뉴에 있으며, 선택 내용은 저장되고 Taxo를 다시 시작한 뒤 적용됩니다.

저장되는 업무 값의 기준 언어는 계속 우크라이나어입니다. 현지화는 표시 계층에만 적용되며 SQLite 값, 계획/실적 데이터 또는 사용자 파일을 다시 쓰지 않습니다. Windows 및 Windows 7 설치 프로그램도 동일한 8개 언어를 지원합니다. 현재 사용자/관리자 문서는 모든 프로젝트 언어로 유지됩니다.

## 데이터와 문서

데이터베이스와 문서는 별도의 작업 공간에 보관하고 업데이트 전에 백업하십시오. 사용자 데이터베이스, 스캔 및 개인 문서는 release에 포함되지 않습니다.

[사용자 안내서(우크라이나어)](../guides/USER_MANUAL.md) · [빠른 시작(우크라이나어)](../guides/QUICK_START.md) · [릴리스 기록](../releases/RELEASE_INDEX.md)

개발/recovery는 [START_HERE.md](../../START_HERE.md)에서 시작합니다. 우크라이나어 README와 실제 GitHub 상태가 기준입니다.

[한국어 문서](ko/README.md)

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).

<details>
<summary>버전 기록</summary>

## 10.28-r6 변경 사항

10.28-r6는 Issue #164의 제한된 UX 단계입니다. 인사 영역의 최상위에는 **직원** 진입점 하나만 보이며 내부에서 **등록부 / 계획 / 근무표 / 보고서**를 전환합니다. 기존 운전자 일정은 **직원 → 계획**에서 계속 사용할 수 있습니다. 호환성을 위해 legacy/core/service route는 내부에 유지합니다. DB/schema, plan/fact, 근무시간 계산, storage/backup, 보고서 내용, 파일명 helper 및 공식 양식은 변경되지 않습니다. Issue #164는 이후 단순/고급 모드 분리와 수동 UI 승인 작업을 위해 열어 둡니다.

## 10.28-r3 변경 사항

10.28-r3은 동작을 바꾸지 않는 Issue #290 아키텍처 분리입니다. `time_to_minutes`, `parse_hhmm`, `ROUTE_POINT_TYPES`, `parse_route_schedule_text`, `route_schedule_to_text`를 `main.py`에서 순수 모듈 `src/taxo/route_schedule.py`로 함께 옮겨 시간 로직 중복을 피했습니다. 기존 `main.<name>` 접근은 import/re-export로 유지됩니다. `main.py`는 15,580줄에서 15,473줄로 줄었습니다. UI/업무 동작, DB/schema, plan/fact, storage/backup, 사용자 데이터 및 공식 우크라이나어 출력 양식은 변경되지 않았습니다.

## 10.28-r2 변경 사항

준비된 DOCX를 내보낼 때 제안 파일명에 내부 `snapshot_id`의 마지막 8자가 더 이상 표시되지 않습니다. 새 형식은 `<제목>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx`이며, 오래되었거나 잘못된 시간은 `дата-невідома`를 사용합니다. 두 내보내기 화면은 검증된 snapshot의 `created_at`과 `edit_revision`을 사용합니다. Snapshot/provenance, store/index/catalog, DB/schema 및 DOCX 내용은 변경되지 않습니다.
## 10.27-r10 변경 사항

**문서 → 편집 가능한 DOCX 복사본 만들기**에서 Taxo는 더 이상 `_edit` 또는 `Taxo_document_edit.docx`를 제안하지 않습니다. 원본 파일을 알면 `<원본이름>_копія-для-редагування.docx`, 아니면 `Підготовлений_документ_копія-для-редагування.docx`를 사용합니다. DOCX 내용, snapshot, 카탈로그/저장소, DB/스키마, 계획/실적은 변경되지 않습니다.

## 10.27-r9 변경 사항

**인사 → 간단한 근무 일정**에서 이름이 비어 있는 단일 직원의 PDF/XLSX 제안 파일명에 더 이상 기술적인 `ID-...`가 사용되지 않습니다. 인사 번호가 있으면 `працівник-<인사번호>`, 이름과 인사 번호가 모두 없으면 `працівник-<Taxo-ID>`를 사용합니다. 이름이 있는 직원과 여러 직원 선택의 파일명 규칙은 그대로입니다. 일정 데이터, PDF/XLSX 내용, DB/스키마, 계획/실적, 저장/백업 및 공식 우크라이나어 출력 양식은 변경되지 않습니다.

## r8 변경 사항

**Control №340 / 한 운전자 균형**에서 제안되는 PDF 파일명이 기능명과 공통 UX 규칙에 맞게 변경되었습니다: `Контроль_340_YYYY-MM_<이름>.pdf` (기존 `Аналіз_340_<이름>_YYYY_MM.pdf`). 계산, PDF 내용, 운전자/월 선택, DB/schema, plan/fact, storage/backup, 공식 우크라이나어 출력 양식은 변경되지 않습니다. Issue #164는 더 넓은 UX/보고서 파일명 작업을 위해 계속 열려 있습니다.

## r7 변경 사항

**차량 문서 → 상태 보고서**에서 제안되는 PDF/XLSX 파일명에 기준 날짜, 차량 범위(운행 중/전체), 상태 범위(문제/전체)가 포함됩니다. 네 가지 필터 조합이 서로 다른 읽기 쉬운 이름을 사용하여 실수로 덮어쓰는 위험을 줄입니다. 보고서 내용/필터, DB/schema, 업무 규칙, storage/backup, 공식 우크라이나어 출력 양식은 바뀌지 않습니다. Issue #164는 더 넓은 UX/보고서 이름 작업을 위해 열려 있습니다.

## r6 변경 사항

**명령 → 참여자 / 차량**에서 선택 안내와 편집 창의 identity가 실제 컨테이너 너비에 맞춰 동적으로 줄바꿈됩니다. Live Tk regression은 picker 760×520, edit dialog 520×240에서 주요 버튼이 계속 접근 가능한지 확인합니다. UI 전용 변경이며 DB/schema, 업무 로직, storage, 공식 우크라이나어 출력 양식은 바뀌지 않습니다. Issue #556은 더 넓은 수동 DPI/내비게이션 승인 작업을 위해 열려 있습니다.

## r5 변경 사항

**인사 → 보고서 → P-5 근태표**에서 두 직원 범위가 서로 다른 파일명을 사용합니다: `Табель_П5_YYYY-MM_активні-працівники.*`, `Табель_П5_YYYY-MM_усі-працівники.*`. 제안되는 출력 파일명만 바뀌며 P-5 내용, plan/fact, DB, storage, backup 동작은 바뀌지 않습니다. Issue #164는 더 넓은 UX 작업을 위해 열려 있습니다.

## r4 변경 사항

r4는 **명령 → 참여자 / 차량** 편집을 강화합니다. 역할이나 메모를 저장하기 직전에 Taxo가 활성 명령을 다시 확인합니다. 편집 창이 열린 동안 레지스트리의 활성 명령이 바뀌면 오래된 창은 쓰기를 거부하고 원래 행을 그대로 유지하며 편집을 다시 열도록 안내합니다. 기존 regression은 추가/검색/편집/삭제/재열기/preview/DOCX/PDF/JPG 및 backup→restore를 이미 다룹니다. Issue #553은 소유자의 명시적 승인과 Stable 승격 후 completed로 닫혔습니다.

## r2 변경 사항

r2는 동작을 변경하지 않습니다. `parse_attestation_period`와 `format_attestation_period`를 `main.py`에서 `src/taxo/attestation_period.py`로 옮겼습니다. `main.py`는 15,597줄에서 15,579줄로 줄었습니다. 경로 parser는 옮기지 않았고 공유 `time_to_minutes` 로직도 복제하지 않았습니다.

## r1의 변경 사항

r1은 동작을 바꾸지 않는 분리 작업입니다. `waybill_date_range_label`과 `waybill_time_label`을 `main.py`에서 `src/taxo/waybill_datetime.py`로 옮겼습니다. `main.py`는 15,617줄에서 15,597줄로 줄었습니다. 기존 `main.<function>` 이름은 import/re-export로 계속 사용할 수 있습니다.

r1은 DB 스키마, plan/fact, 저장 구조 또는 사용자 데이터를 변경하지 않습니다. 이전 r10의 주행거리계/주행거리 분리는 `src/taxo/waybill_odometer.py`에 그대로 있으며 문서 카탈로그와 source-owned 문서 기능도 변경되지 않습니다.

</details>
