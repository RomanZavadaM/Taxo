# 보고서 및 인쇄

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-07:** **Stable/Latest = v10.29-r1**, exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 동일한 8개 canonical assets입니다. START **1949/1949 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integrity PASS. Test publisher #47823128673 및 Stable promotion publisher #47826029577 모두 SUCCESS이며, promotion은 rebuild나 tag move 없이 동일한 tag/source/assets를 재사용했습니다. Previous Stable / rollback은 **v10.28-r3**입니다. r1은 최상위 **근무시간표 / 일정 / 보고서** 직접 진입점을 복원하고 **직원 → 등록부 / 계획 / 근무시간표 / 보고서**도 추가 경로로 유지합니다. DB/schema, plan/fact, storage/backup 및 공식 양식은 변경되지 않았습니다. Issues #164/#556은 더 넓은 수동 UX 승인 범위로 OPEN 상태를 유지합니다.
<!-- TAXO_RELEASE_STATE_END -->

## Current Test 10.28-r8 — 작은 viewport의 차량 문서 보고서

**차량 문서 상태** 창에서 날짜, 두 필터, 요약, 작업을 각각 별도 행에 배치해 deterministic Tk 900×540 stress viewport에서도 확인된 컨트롤에 접근할 수 있습니다. 보고서 데이터, 문서 만료 규칙, PDF/XLSX 내용, 파일명 helper, storage는 변경되지 않으며 #556은 실제 DPI 및 더 넓은 수동 UI 검수를 위해 열린 상태입니다.


## 10.28-r5 — 보고서 저장 흐름 통일

P-5, **차량 문서 상태**, 근무시간 보고서에서는 먼저 **PDF — 인쇄용** 또는 **Excel — 편집용**을 선택한 뒤 하나의 **저장…** 동작을 사용합니다. P-5의 **마지막 파일 열기**는 현재 선택한 형식의 마지막 파일을 엽니다. 저장 대화상자의 Control №340 명칭도 통일되었습니다. 보고서 내용과 계산은 변경되지 않습니다.

Taxo는 근태, 일정, 인사, 운전자 근무/휴식, 60일 기록, 운행 문서, 활동 증명, 차량 문서 상태 등에서 PDF/Excel을 생성합니다.

없는 실적을 만들어내지 않습니다. PDF는 인쇄 중심, Excel은 제공되는 경우 통제된 편집/분석용입니다. 공식 사용 전 미리봅니다. 종이 서명과 스캔은 별도입니다. 생성된 Output은 자동으로 원본 문서가 되지 않습니다.

직원용 일정은 대상 직원을 명시적으로 선택합니다. 차량 문서 보고서는 기준일을 사용하며 로컬 통제와 국가 등록 대조는 별개입니다.

PDF/이미지는 내부 보기 가능하고 DOCX는 필요 시 외부 프로그램으로 엽니다. 생성 파일이 없으면 원래 레코드에서 다시 생성합니다.

## 차량 문서 보고서 파일명 — 10.27-r7
PDF/XLSX 제안 파일명에 보고 기준일, 차량 범위(운행 중/전체), 상태 범위(문제·경고/전체 상태)가 포함됩니다. 보고서 내용과 필터 동작은 바뀌지 않으며, 서로 다른 필터 조합이 같은 파일명을 제안해 덮어쓰는 위험만 줄입니다.

## Control №340 PDF 파일명 — 10.27-r8
**Control №340 / 한 운전자 균형**의 제안 PDF 파일명은 이제 `Контроль_340_YYYY-MM_<이름>.pdf`이며, 기존 `Аналіз_340_<이름>_YYYY_MM.pdf` 형식을 대체합니다. 계산, PDF 내용, 보고서 데이터는 변경되지 않고 제안 파일명만 정리되었습니다.


## 간단한 월간 일정 파일명 대체값 — 10.27-r9
이름이 없는 단일 직원의 PDF/XLSX 파일명에는 더 이상 `ID-...`가 제안되지 않습니다. 인사 번호가 있으면 `працівник-<인사번호>`, 없으면 `працівник-<Taxo-ID>`를 사용합니다. 이름이 있는 직원과 여러 직원 선택의 파일명, 데이터 및 문서 내용은 변경되지 않습니다.

## 편집 가능한 DOCX 복사본 파일명 — 10.27-r10
Taxo는 `<원본이름>_копія-для-редагування.docx`를 제안하며 원본 경로가 없으면 `Підготовлений_документ_копія-для-редагування.docx`를 사용합니다. 문서, snapshot, 등록, 카탈로그 및 저장소는 변경되지 않습니다.

## 경로 일정 아키텍처 — 10.28-r3
10.28-r3은 보고서 내용이나 인쇄 규칙을 변경하지 않습니다. 경로 지점 parser/serializer와 공유 시간 helper를 `main.py`에서 `src/taxo/route_schedule.py`로 함께 옮겨 `time_to_minutes` 중복을 피했습니다. 기존 `main.<name>` API는 유지됩니다. 운행일지 경로 값, 자정 넘김, DB/schema, plan/fact, storage 및 공식 우크라이나어 양식은 변경되지 않습니다.

## 준비된 DOCX 파일명 — 10.28-r2
제안 DOCX 파일명은 이제 `<제목>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx`이며 내부 snapshot ID를 노출하지 않습니다. 오래되었거나 잘못된 시간에는 `дата-невідома`를 사용합니다. Snapshot, provenance, 등록, 저장소 및 DOCX 내용은 변경되지 않습니다.

## Prepared PDF 파일명 — 10.28-r2
관리된 prepared-document PDF 사본에는 `<제목>_YYYY-MM-DD_HH-MM-SS_редакція-N.pdf`가 제안됩니다. 오래된 시간 값을 읽을 수 없으면 `дата-невідома`를 사용합니다. 내부 문서 ID는 더 이상 표시되지 않으며 PDF 내용과 provenance는 변경되지 않습니다.

## Stable 10.28-r3 — 업데이트

- Stable / Latest는 **v10.28-r3**, exact product source는 `18a3109524e5ca935d05e89f65baf6f9171d1747`, 검증된 asset은 8개입니다.
- v10.27-r4 대비 r1/r2는 준비된 DOCX/PDF의 제안 파일명에서 내부 ID를 제거하고 읽기 쉽게 만들며, r3은 아키텍처 전용으로 route schedule/time helper를 `src/taxo/route_schedule.py`로 이동합니다.
- r3은 UI/업무 동작, DB/schema, plan/fact, workspace/storage, 사용자 데이터, 공식 우크라이나어 출력 양식을 변경하지 않습니다.
- workspace 데이터는 release와 분리되어 있습니다. 업데이트 전 backup을 만들고, 데이터 마이그레이션은 필요하지 않습니다.
