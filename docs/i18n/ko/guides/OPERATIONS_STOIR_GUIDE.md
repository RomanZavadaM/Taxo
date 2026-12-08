# 운영 및 STOIR

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-08:** **Stable/Latest = v10.29-r1**, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 정리된 이름의 Stable assets 8개입니다. **Current Test = v10.29-r2**, exact immutable source `a91e96f5ebac7c792f7358156914079babd7a669`, 8 assets, prerelease=true; exact-source START **1961/1961 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integrity PASS, publisher #48036247867 SUCCESS입니다. r2는 Issue #290의 제한된 동작 보존 단계로, `MONTH_NAMES_UA`, `fmt_date`, `month_dates`, `month_name_ua`를 `main.py`에서 `src/taxo/calendar_values.py`로 분리했고 `main.py`는 15,141 → 15,120줄로 줄었습니다. UI, DB/schema, plan/fact, 보고서, storage/backup, 공식 양식 및 사용자 데이터는 변경되지 않았습니다. Issues #164/#290/#556은 OPEN 상태를 유지합니다.
<!-- TAXO_RELEASE_STATE_END -->

운영 영역은 노선, 운전자–차량 쌍, 운행 문서, 명령, 준비 문서를 다룹니다.

명령에는 여러 직원/차량과 명시적 쌍을 포함할 수 있고 참여자를 편집할 수 있습니다. 회사 절차에서 요구하면 서명된 종이가 최종 근거입니다.

운행 문서는 계획/노선에서 생성되는 출력으로 날짜 탐색, 다일 노선, 계획/실제 주행거리, 배정, 문서 경고를 지원합니다.

STOIR는 정비/수리 사실과 별도 수리 요청을 저장합니다. 이벤트/요청에 첨부한 실제 파일은 `Data/STOIRDocuments`로 복사되고 정확한 차량/레코드에 연결됩니다. 원본은 이동/삭제하지 않으며 크기/해시/작업공간 경계를 검사합니다. 전체 백업은 파일과 메타데이터를 포함합니다.

## Stable 10.29-r1 — 업데이트

- Stable/Latest는 **v10.29-r1**, exact product source는 `f91b204013de3eed8ce475dd88cfb422e39dffdf`, canonical asset은 8개입니다.
- 최상위 직접 진입점 **근무시간표 / 일정 / 보고서**가 복원되었고 **직원 → 등록부 / 계획 / 근무시간표 / 보고서**는 추가 경로로 유지됩니다.
- 공개 Stable 패키지는 내부 `candidate` 표시 없는 `Taxo_v10_29_r1_...` 이름을 사용합니다. 7개 ZIP/EXE/START asset은 재빌드하지 않았고 동일한 asset ID/SHA-256을 유지합니다. checksum manifest만 새 파일명에 맞게 갱신했습니다.
- Workspace 데이터는 release에 포함되지 않습니다. 업데이트 전에 backup을 만들고, 10.29-r1에는 데이터 마이그레이션이 필요하지 않습니다.
