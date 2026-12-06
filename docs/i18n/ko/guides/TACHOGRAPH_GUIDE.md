# 운행기록계 가이드

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-06:** Stable/Latest는 **v10.28-r3**입니다. Current Test는 **v10.28-r8**, exact product source `1c033aaacb8f725de4b4c70b57b6499303db5765`, 8 assets이며 START 1931/1931, Windows/Windows 7/macOS Intel+ARM, Defender/integrity가 모두 PASS이고 publisher #47681414488 SUCCESS입니다. r8은 작은 viewport에서 **차량 문서 상태** 보고서의 컨트롤이 잘리던 확인된 문제를 수정해 날짜, 필터, 요약, 작업을 각각 별도 행에 배치합니다. 보고서 데이터, PDF/XLSX 내용, DB/schema, plan/fact, 파일명 helper, storage/backup은 변경되지 않았습니다. Issue #556은 실제/수동 DPI 및 더 넓은 UI 검수를 위해 OPEN 상태를 유지합니다.
<!-- TAXO_RELEASE_STATE_END -->

Taxo는 아날로그 차트 스캔을 별도 원본 도메인으로 지원합니다.

절차: 운전자/차량/날짜 선택 → 스캔 추가/열기 → 자동 인식은 후보로만 사용 → 구간 검토/수정 → 확인 → 보고서/통계 사용.

스캔은 안정적인 ID로 저장되며 통합 카탈로그에서 read-only로 볼 수 있고 정확한 운행기록계 레코드로 이동할 수 있습니다.

자동 인식은 확정 사실이 아닙니다. 근로시간 분석에 사용하기 전 담당자가 확인해야 합니다. 운행기록계 DB와 스캔 파일은 기존 백업 규칙에 포함됩니다.


## 데이터 안전성과 언어 표시

Taxo의 언어 전환은 화면 표시만 바꿉니다. 운행 형태, 작업 상태, 활동 종류처럼 데이터베이스에 저장되는 업무 값은 기존의 우크라이나어 기준값을 그대로 유지합니다. 따라서 한국어 화면에서 항목을 선택하더라도 저장·복원·보고서 계산에 사용되는 내부 값은 변하지 않습니다. 공식 우크라이나어 출력 양식도 자동으로 번역하지 않습니다.

## Stable 10.28-r3 — 업데이트

- Stable / Latest는 **v10.28-r3**, exact product source는 `18a3109524e5ca935d05e89f65baf6f9171d1747`, 검증된 asset은 8개입니다.
- v10.27-r4 대비 r1/r2는 준비된 DOCX/PDF의 제안 파일명에서 내부 ID를 제거하고 읽기 쉽게 만들며, r3은 아키텍처 전용으로 route schedule/time helper를 `src/taxo/route_schedule.py`로 이동합니다.
- r3은 UI/업무 동작, DB/schema, plan/fact, workspace/storage, 사용자 데이터, 공식 우크라이나어 출력 양식을 변경하지 않습니다.
- workspace 데이터는 release와 분리되어 있습니다. 업데이트 전 backup을 만들고, 데이터 마이그레이션은 필요하지 않습니다.
