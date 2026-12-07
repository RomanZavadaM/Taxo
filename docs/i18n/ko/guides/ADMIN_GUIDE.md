# Taxo 관리 가이드

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-07:** Stable/Latest는 **v10.28-r3**입니다. Current Test는 **v10.28-r10**, exact product source `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`, 8 assets이며 START 1944/1944, Windows/Windows 7/macOS Intel+ARM, Defender/integrity 모두 PASS이고 publisher #47789161383 SUCCESS입니다. r10은 Issue #290의 제한된 아키텍처 추출로 `_merge_dt_intervals`, `_subtract_dt_intervals` 두 개를 `main.py`에서 `src/taxo/datetime_intervals.py`로 이동했습니다. `main.py`는 15,172 → 15,141줄입니다. UI, DB/schema, plan/fact, attestation 규칙, storage/backup, 공식 양식 및 사용자 동작은 변경되지 않았습니다. Issue #290은 OPEN 상태를 유지합니다.
<!-- TAXO_RELEASE_STATE_END -->

작업공간은 모든 변경 데이터를 포함하며 프로그램 파일과 분리합니다. 로컬, SMB/NAS, 동기화 폴더를 사용할 수 있지만 잠금 규칙에 따라 동시에 하나의 Taxo만 소유해야 합니다.

클라우드 동기화 폴더를 두 컴퓨터에서 동시에 사용하지 않습니다.

정기 경량 백업과 주기적 전체 복사본을 사용합니다. 업데이트, 대량 가져오기, 대량 수정 전에 백업합니다. 복원은 경로만 아니라 DB와 관리 파일 실제 바이트를 검증해야 합니다.

프로그램 업데이트는 작업공간을 교체하지 않습니다. 이후 시작, 작업공간, 인사, 차량 문서, 근태, 카탈로그, 백업을 점검합니다.

10.27-r3는 UI locale을 설정으로 저장하며 언어 변경으로 DB를 마이그레이션/번역하지 않습니다.

공식 GitHub 릴리스만 사용하고 SHA-256을 확인합니다. Windows/Win7 패키지는 악성코드/무결성 검사를 거칩니다. 새 의존성은 라이선스 정책을 따라야 하며 PyMuPDF/fitz는 금지됩니다.

## Stable 10.28-r3 — 업데이트

- Stable / Latest는 **v10.28-r3**, exact product source는 `18a3109524e5ca935d05e89f65baf6f9171d1747`, 검증된 asset은 8개입니다.
- v10.27-r4 대비 r1/r2는 준비된 DOCX/PDF의 제안 파일명에서 내부 ID를 제거하고 읽기 쉽게 만들며, r3은 아키텍처 전용으로 route schedule/time helper를 `src/taxo/route_schedule.py`로 이동합니다.
- r3은 UI/업무 동작, DB/schema, plan/fact, workspace/storage, 사용자 데이터, 공식 우크라이나어 출력 양식을 변경하지 않습니다.
- workspace 데이터는 release와 분리되어 있습니다. 업데이트 전 backup을 만들고, 데이터 마이그레이션은 필요하지 않습니다.
