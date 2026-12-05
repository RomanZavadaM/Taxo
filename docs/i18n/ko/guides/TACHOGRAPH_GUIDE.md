# 운행기록계 가이드

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-05:** Stable/Latest는 **v10.28-r3**입니다. Current Test는 **v10.28-r7**, exact product source `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`, 8 assets이며 START 1929/1929, Windows/Windows 7/macOS Intel+ARM, Defender/integrity가 모두 PASS이고 publisher #47552575001 SUCCESS입니다. r7는 **«섹션»** 메뉴를 인사 navigation과 맞춥니다. 일반 navigation에는 **«직원»** → 등록부의 단일 canonical route만 남고, 중복된 **«근무표»** 및 **«운전자 일정»** section entry는 이 메뉴에서만 제거됩니다. legacy/core/service route와 실제 기능은 직원/compatibility route를 통해 유지됩니다. DB/schema, plan/fact, 계산, storage/backup, 보고서 내용, 파일명 helper, 공식 양식은 변경되지 않습니다.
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
