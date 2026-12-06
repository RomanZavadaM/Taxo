# Taxo 제품 상태

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-06:** Stable/Latest는 **v10.28-r3**입니다. Current Test는 **v10.28-r9**, exact product source `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`, 8 assets이며 START 1938/1938, Windows/Windows 7/macOS Intel+ARM, Defender/integrity가 모두 PASS이고 publisher #47690626094 SUCCESS입니다. r9은 Issue #290의 제한된 architecture extraction으로, 근무 구간 정규화/무결성 관련 pure helper 12개를 `main.py`에서 `src/taxo/worklog_segments.py`로 이동했습니다. `main.py`는 15,414 → 15,172줄입니다. UI, DB/schema, plan/fact, storage/backup, 공식 양식, 사용자 동작은 변경되지 않았습니다. Issue #290은 OPEN 상태를 유지합니다.
<!-- TAXO_RELEASE_STATE_END -->

## 10.28-r9 — 근무 구간 아키텍처
- pure 정규화/무결성 helper 12개를 `main.py`에서 `src/taxo/worklog_segments.py`로 이동했습니다.
- 기존 `main.<name>` / `core.<name>` 접근은 import/re-export로 유지됩니다.
- `main.py`: 15,414 → 15,172줄.
- UI, DB/schema, plan/fact, storage/backup, 사용자 데이터, 공식 양식은 변경되지 않았습니다.
- Issue #290은 OPEN 상태를 유지합니다.

## 10.28-r5 — 보고서 UX 및 용어
- P-5: 형식 선택 + 하나의 **저장…** + 하나의 **마지막 파일 열기**.
- 차량 문서 상태: 형식 선택 + 하나의 **저장…**.
- 선택한 직원 및 legacy 근무시간 보고서: 형식 선택 + 하나의 **저장…**.
- Control №340 저장 명칭을 통일했습니다.
- 내용/계산, DB/schema, plan/fact, storage/backup, 파일명 helper와 navigation route는 변경되지 않습니다.
- Stable/Latest는 v10.28-r3, r5는 Current Test입니다.

**Stable / Latest:** 10.28-r3, exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 변경 없는 8 assets, prerelease=false, GitHub Latest; promotion #47406626938 SUCCESS. **Current Test:** v10.28-r9, exact source `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`, 8 assets, prerelease=true; START 1938/1938 + platform/security PASS; publisher #47690626094 SUCCESS.

## 10.28-r4 — duration-value 아키텍처
- 7개의 duration helper를 `main.py`에서 `src/taxo/duration_values.py`로 이동했습니다.
- 기존 `main.<name>` 접근은 import/re-export로 유지됩니다.
- `main.py`: 15,473 → **15,414**줄.
- UI/업무 동작, DB/schema, plan/fact, storage/backup, 사용자 데이터, 공식 우크라이나어 출력은 변경되지 않습니다.
- Stable/Latest는 v10.28-r3이며 r4는 이전 Test, r5는 Current Test입니다.

## 10.28-r3 — 경로 일정 아키텍처
- `time_to_minutes`, `parse_hhmm`, `ROUTE_POINT_TYPES`, `parse_route_schedule_text`, `route_schedule_to_text`를 함께 `src/taxo/route_schedule.py`로 이동했습니다.
- 기존 `main.<name>` 접근은 import/re-export로 유지됩니다.
- `main.py`: 15,580 → 15,473줄, no-growth guard 15,473.
- 새 모듈은 Tk에 의존하지 않고 `main`을 import하지 않습니다.
- UI/업무 동작, DB/schema, plan/fact, storage/backup, 사용자 데이터 및 공식 우크라이나어 출력 양식은 변경되지 않았습니다.
- Issue #290은 더 넓은 모듈화 작업을 위해 OPEN 상태를 유지합니다.

## 10.28-r2 — prepared PDF 파일명
- 제안 파일명에 내부 문서 ID suffix가 없습니다.
- 형식: `<제목>_YYYY-MM-DD_HH-MM-SS_редакція-N.pdf`.
- 오래되었거나 잘못된 시간: `дата-невідома`.
- PDF 내용, provenance, catalog/store/index, DB/schema, plan/fact는 변경되지 않습니다.
- 더 넓은 파일명 UX 작업을 위해 Issue #164는 계속 열려 있습니다.

## 10.28-r2 — 준비된 DOCX 파일명
- 내부 `snapshot_id`가 제안 파일명에 더 이상 노출되지 않습니다.
- 형식: `<제목>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx`.
- 오래되었거나 잘못된 시간: `дата-невідома`.
- 내보내기 화면은 검증된 `created_at + edit_revision`을 사용합니다.
- snapshot/provenance, store/index/catalog, DB/schema, DOCX 내용은 변경되지 않습니다.
- Issue #164는 계속 열려 있습니다.
## 10.27-r10 — 편집 가능한 DOCX 복사본 파일명
- 사용자에게 보이는 `_edit` 및 `Taxo_document_edit.docx` 제거;
- 원본을 알면 `<이름>_копія-для-редагування.docx`;
- fallback: `Підготовлений_документ_копія-для-редагування.docx`;
- DOCX 내용, snapshot, 카탈로그/저장소, DB/스키마, 계획/실적은 변경되지 않음;
- Issue #164는 계속 열려 있습니다.

## 10.27-r9 — 간단한 월간 일정 파일명 대체값
- 이름이 없는 단일 직원에게 더 이상 `ID-...`를 제안하지 않습니다.
- 인사 번호가 있으면 `працівник-<인사번호>`.
- 이름과 인사 번호가 모두 없으면 `працівник-<Taxo-ID>`.
- 이름이 있는 직원, 여러 직원 선택, 일정 데이터, PDF/XLSX 내용, DB/스키마, 계획/실적, 저장/백업은 변경되지 않습니다.
- 더 넓은 UX/보고서 파일명 작업을 위해 Issue #164는 계속 열려 있습니다.

## 10.27-r8 — Control №340 파일명
- 제안 PDF 파일명: `Контроль_340_YYYY-MM_<이름>.pdf`;
- 기존 `Аналіз_340_<이름>_YYYY_MM.pdf` 형식은 더 이상 제안되지 않습니다.
- 계산, PDF 내용, 운전자/월 선택, DB/schema, plan/fact, storage/backup은 변경되지 않습니다.
- Issue #164는 더 넓은 UX/보고서 파일명 작업을 위해 계속 열려 있습니다.

## 10.27-r7 — 차량 문서 상태 보고서 파일명
- 파일명에 기준 날짜, 차량 범위, 상태 범위가 포함됩니다.
- 활성/전체 × 문제/전체 네 가지 조합은 서로 다른 읽기 쉬운 PDF/XLSX 이름을 사용합니다.
- 보고서 내용/필터, DB/schema/business/storage/backup은 변경되지 않습니다.
- Issue #164는 더 넓은 UX/보고서 이름 작업을 위해 열려 있습니다.

## 10.27-r6 — 좁은 창 참여자 UI
- 선택 안내와 편집 identity의 줄바꿈이 실제 너비에 맞게 조정됩니다.
- live Tk regression은 picker 760×520과 edit dialog 520×240을 검사합니다.
- 주요 버튼은 보이고 대화상자 경계 안에 유지됩니다.
- DB/schema/business/storage와 공식 우크라이나어 출력 양식은 변경되지 않습니다.
- Issue #556은 더 넓은 수동 DPI/내비게이션 승인용으로 열려 있습니다.

## 10.27-r5 — P-5 파일명 범위
- 활성 직원만: `Табель_П5_YYYY-MM_активні-працівники.*`;
- 모든 직원: `Табель_П5_YYYY-MM_усі-працівники.*`;
- 제안 파일명만 바뀌며 P-5 내용, plan/fact, DB/storage/backup은 그대로입니다;
- Issue #164는 더 넓은 UX 작업을 위해 열려 있습니다.

## 10.27-r4 — 참여자 편집 보호
- 역할/메모 저장 직전에 활성 명령을 다시 확인합니다.
- 레지스트리 선택이 바뀐 뒤 오래된 편집 창이 이전 명령에 쓰지 못합니다.
- 추가/검색/편집/삭제/재열기/preview/DOCX/PDF/JPG/backup→restore 기존 커버리지는 유지됩니다.
- DB/schema, plan/fact, storage, 고정 participant snapshot 변경 없음.
- Issue #553은 소유자의 명시적 승인 후 completed로 닫혔습니다.

Taxo는 인사/운전자, 근로시간 계획/실적, 노선/운행 문서, 명령, 서신, 교육/실습, 차량/문서, STOIR, 아날로그 운행기록계, 보고서, 문서 저장, 백업/복원을 포함합니다.

통합 문서 카탈로그는 모듈 소유 파일을 두 번째 물리 DB 없이 표시합니다. OCR/AI는 ANALYZE → PROPOSE → REVIEW → 명시적 APPLY만 허용합니다.

## 현지화
runtime UI와 Windows/Windows 7 설치 프로그램은 uk/en/de/es/fr/ko/ja/zh-CN을 지원합니다. 현지화는 표시 전용이며 저장된 canonical 업무 값, 자유 사용자 데이터, 공식 우크라이나어 출력 문서를 조용히 다시 쓰거나 번역하지 않습니다.
