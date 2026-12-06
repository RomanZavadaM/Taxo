# Taxo 관리 가이드

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-06:** Stable/Latest는 **v10.28-r3**입니다. Current Test는 **v10.28-r8**, exact product source `1c033aaacb8f725de4b4c70b57b6499303db5765`, 8 assets이며 START 1931/1931, Windows/Windows 7/macOS Intel+ARM, Defender/integrity가 모두 PASS이고 publisher #47681414488 SUCCESS입니다. r8은 작은 viewport에서 **차량 문서 상태** 보고서의 컨트롤이 잘리던 확인된 문제를 수정해 날짜, 필터, 요약, 작업을 각각 별도 행에 배치합니다. 보고서 데이터, PDF/XLSX 내용, DB/schema, plan/fact, 파일명 helper, storage/backup은 변경되지 않았습니다. Issue #556은 실제/수동 DPI 및 더 넓은 UI 검수를 위해 OPEN 상태를 유지합니다.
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
