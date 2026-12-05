# 인사 작업

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-05:** Stable/Latest는 **v10.28-r3**입니다. Current Test는 **v10.28-r7**, exact product source `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`, 8 assets이며 START 1929/1929, Windows/Windows 7/macOS Intel+ARM, Defender/integrity가 모두 PASS이고 publisher #47552575001 SUCCESS입니다. r7는 **«섹션»** 메뉴를 인사 navigation과 맞춥니다. 일반 navigation에는 **«직원»** → 등록부의 단일 canonical route만 남고, 중복된 **«근무표»** 및 **«운전자 일정»** section entry는 이 메뉴에서만 제거됩니다. legacy/core/service route와 실제 기능은 직원/compatibility route를 통해 유지됩니다. DB/schema, plan/fact, 계산, storage/backup, 보고서 내용, 파일명 helper, 공식 양식은 변경되지 않습니다.
<!-- TAXO_RELEASE_STATE_END -->

## Current Test 10.28-r6의 인사 탐색

최상위 **직원** 진입점 하나를 사용합니다. 내부에서 **등록부 / 계획 / 근무표 / 보고서** 사이를 전환할 수 있습니다. 기존 운전자 일정은 **직원 → 계획**에서 계속 열 수 있습니다. 호환성을 위해 legacy/core/service route는 내부에 유지되며 직원 데이터, plan/fact 규칙과 계산은 변경되지 않습니다.


## Current Test 10.28-r6의 P-5

인사 → 보고서에서 **PDF — 인쇄용** 또는 **Excel — 편집용**을 선택하고 하나의 **저장…** 버튼을 사용합니다. **마지막 파일 열기**는 선택한 형식을 따릅니다. P-5 데이터, plan/fact 대체 규칙과 보고서 내용은 변경되지 않습니다.

직원을 한 번만 입력합니다. 고용 기본정보와 특수 역할은 분리되고 역할에는 유효기간이 있어 이력을 보존합니다.

지원되는 공식 XLSX를 인식하고 적용 전 미리봅니다. 비교만, 빈 필드 채우기, 충돌 없는 변경 수락을 선택할 수 있습니다. 외부 빈 값은 로컬 값을 자동 삭제하지 않습니다.

문서에서 **필수**와 **유효기간 관리**는 독립입니다. 관리 복사본은 `Data/EmployeeDocuments`에 저장되며 예전 문서를 보관해도 요구사항은 사라지지 않습니다.

월간 계획은 월–금, 2/2, 3/3, 매일, 선택 요일을 지원합니다. 세부 계획은 역할, 정확한 시간, D+, 위치, 사용자 주기를 지원합니다. 실적/부재를 몰래 덮어쓰지 않습니다. 운전자 노선 계획은 별도입니다.

근무제는 규범을 정의하며 8시간을 보편값으로 가정하지 않습니다. 부재는 과거 계획을 지우지 않고 우선 적용됩니다.

P-5와 잔액은 계획/실적을 구분하며 실적이 없을 때 계획 사용 여부를 사용자가 명시적으로 결정합니다.

## Stable 10.28-r3 — 업데이트

- Stable / Latest는 **v10.28-r3**, exact product source는 `18a3109524e5ca935d05e89f65baf6f9171d1747`, 검증된 asset은 8개입니다.
- v10.27-r4 대비 r1/r2는 준비된 DOCX/PDF의 제안 파일명에서 내부 ID를 제거하고 읽기 쉽게 만들며, r3은 아키텍처 전용으로 route schedule/time helper를 `src/taxo/route_schedule.py`로 이동합니다.
- r3은 UI/업무 동작, DB/schema, plan/fact, workspace/storage, 사용자 데이터, 공식 우크라이나어 출력 양식을 변경하지 않습니다.
- workspace 데이터는 release와 분리되어 있습니다. 업데이트 전 backup을 만들고, 데이터 마이그레이션은 필요하지 않습니다.
