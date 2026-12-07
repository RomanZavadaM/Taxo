# 운영 및 STOIR

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-07:** **Stable/Latest = v10.29-r1**, exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 동일한 8개 canonical assets입니다. START **1949/1949 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integrity PASS. Test publisher #47823128673 및 Stable promotion publisher #47826029577 모두 SUCCESS이며, promotion은 rebuild나 tag move 없이 동일한 tag/source/assets를 재사용했습니다. Previous Stable / rollback은 **v10.28-r3**입니다. r1은 최상위 **근무시간표 / 일정 / 보고서** 직접 진입점을 복원하고 **직원 → 등록부 / 계획 / 근무시간표 / 보고서**도 추가 경로로 유지합니다. DB/schema, plan/fact, storage/backup 및 공식 양식은 변경되지 않았습니다. Issues #164/#556은 더 넓은 수동 UX 승인 범위로 OPEN 상태를 유지합니다.
<!-- TAXO_RELEASE_STATE_END -->

운영 영역은 노선, 운전자–차량 쌍, 운행 문서, 명령, 준비 문서를 다룹니다.

명령에는 여러 직원/차량과 명시적 쌍을 포함할 수 있고 참여자를 편집할 수 있습니다. 회사 절차에서 요구하면 서명된 종이가 최종 근거입니다.

운행 문서는 계획/노선에서 생성되는 출력으로 날짜 탐색, 다일 노선, 계획/실제 주행거리, 배정, 문서 경고를 지원합니다.

STOIR는 정비/수리 사실과 별도 수리 요청을 저장합니다. 이벤트/요청에 첨부한 실제 파일은 `Data/STOIRDocuments`로 복사되고 정확한 차량/레코드에 연결됩니다. 원본은 이동/삭제하지 않으며 크기/해시/작업공간 경계를 검사합니다. 전체 백업은 파일과 메타데이터를 포함합니다.

## Stable 10.29-r1 — 업데이트

- Stable / Latest는 **v10.28-r3**, exact product source는 `18a3109524e5ca935d05e89f65baf6f9171d1747`, 검증된 asset은 8개입니다.
- v10.27-r4 대비 r1/r2는 준비된 DOCX/PDF의 제안 파일명에서 내부 ID를 제거하고 읽기 쉽게 만들며, r3은 아키텍처 전용으로 route schedule/time helper를 `src/taxo/route_schedule.py`로 이동합니다.
- r3은 UI/업무 동작, DB/schema, plan/fact, workspace/storage, 사용자 데이터, 공식 우크라이나어 출력 양식을 변경하지 않습니다.
- workspace 데이터는 release와 분리되어 있습니다. 업데이트 전 backup을 만들고, 데이터 마이그레이션은 필요하지 않습니다.
