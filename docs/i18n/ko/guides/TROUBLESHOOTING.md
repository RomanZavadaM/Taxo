# 문제 해결

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-07:** Stable/Latest는 **v10.28-r3**입니다. Current Test는 **v10.28-r10**, exact product source `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`, 8 assets이며 START 1944/1944, Windows/Windows 7/macOS Intel+ARM, Defender/integrity 모두 PASS이고 publisher #47789161383 SUCCESS입니다. r10은 Issue #290의 제한된 아키텍처 추출로 `_merge_dt_intervals`, `_subtract_dt_intervals` 두 개를 `main.py`에서 `src/taxo/datetime_intervals.py`로 이동했습니다. `main.py`는 15,172 → 15,141줄입니다. UI, DB/schema, plan/fact, attestation 규칙, storage/backup, 공식 양식 및 사용자 동작은 변경되지 않았습니다. Issue #290은 OPEN 상태를 유지합니다.
<!-- TAXO_RELEASE_STATE_END -->

**시작되지 않음:** 전체 패키지를 설치/압축해제하고 START.bat를 ZIP 안에서 실행하지 않습니다.

**작업공간을 열 수 없음:** 경로, 쓰기 권한, 잠금을 확인합니다. 동기화 폴더는 동기화 완료 후 사용하고 병행 사용하지 않습니다.

**문서 복사본 없음:** DB 경로만으로 실제 바이트 존재를 보장하지 않습니다. 관리 저장소와 전체 백업을 확인합니다. 원본/백업이 없으면 재생성할 수 없습니다.

**보고서에 실적 없음:** 계획과 실적은 별개입니다. 실적을 입력/확인하거나 명시적으로 계획 사용을 허용합니다.

**언어가 바뀌지 않음:** 10.27-r3는 재시작 후 저장 언어를 적용합니다.

**설치 언어 오류:** 설치 프로그램을 다시 시작해 8개 언어 중 선택합니다. 앱 언어는 Taxo에서 별도 선택합니다.

업데이트 후 시작, 작업공간, 역할, 차량 문서, 근태 하루, 카탈로그, 백업/복원을 확인합니다.

## Stable 10.28-r3 — 업데이트

- Stable / Latest는 **v10.28-r3**, exact product source는 `18a3109524e5ca935d05e89f65baf6f9171d1747`, 검증된 asset은 8개입니다.
- v10.27-r4 대비 r1/r2는 준비된 DOCX/PDF의 제안 파일명에서 내부 ID를 제거하고 읽기 쉽게 만들며, r3은 아키텍처 전용으로 route schedule/time helper를 `src/taxo/route_schedule.py`로 이동합니다.
- r3은 UI/업무 동작, DB/schema, plan/fact, workspace/storage, 사용자 데이터, 공식 우크라이나어 출력 양식을 변경하지 않습니다.
- workspace 데이터는 release와 분리되어 있습니다. 업데이트 전 backup을 만들고, 데이터 마이그레이션은 필요하지 않습니다.
