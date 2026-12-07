# Taxo 관리 가이드

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-07:** **Stable/Latest = v10.29-r1**, exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 동일한 8개 canonical assets입니다. START **1949/1949 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integrity PASS. Test publisher #47823128673 및 Stable promotion publisher #47826029577 모두 SUCCESS이며, promotion은 rebuild나 tag move 없이 동일한 tag/source/assets를 재사용했습니다. Previous Stable / rollback은 **v10.28-r3**입니다. r1은 최상위 **근무시간표 / 일정 / 보고서** 직접 진입점을 복원하고 **직원 → 등록부 / 계획 / 근무시간표 / 보고서**도 추가 경로로 유지합니다. DB/schema, plan/fact, storage/backup 및 공식 양식은 변경되지 않았습니다. Issues #164/#556은 더 넓은 수동 UX 승인 범위로 OPEN 상태를 유지합니다.
<!-- TAXO_RELEASE_STATE_END -->

작업공간은 모든 변경 데이터를 포함하며 프로그램 파일과 분리합니다. 로컬, SMB/NAS, 동기화 폴더를 사용할 수 있지만 잠금 규칙에 따라 동시에 하나의 Taxo만 소유해야 합니다.

클라우드 동기화 폴더를 두 컴퓨터에서 동시에 사용하지 않습니다.

정기 경량 백업과 주기적 전체 복사본을 사용합니다. 업데이트, 대량 가져오기, 대량 수정 전에 백업합니다. 복원은 경로만 아니라 DB와 관리 파일 실제 바이트를 검증해야 합니다.

프로그램 업데이트는 작업공간을 교체하지 않습니다. 이후 시작, 작업공간, 인사, 차량 문서, 근태, 카탈로그, 백업을 점검합니다.

10.27-r3는 UI locale을 설정으로 저장하며 언어 변경으로 DB를 마이그레이션/번역하지 않습니다.

공식 GitHub 릴리스만 사용하고 SHA-256을 확인합니다. Windows/Win7 패키지는 악성코드/무결성 검사를 거칩니다. 새 의존성은 라이선스 정책을 따라야 하며 PyMuPDF/fitz는 금지됩니다.

## Stable 10.29-r1 — 업데이트

- Stable/Latest는 **v10.29-r1**, exact product source는 `f91b204013de3eed8ce475dd88cfb422e39dffdf`, canonical asset은 8개입니다.
- 최상위 직접 진입점 **근무시간표 / 일정 / 보고서**가 복원되었고 **직원 → 등록부 / 계획 / 근무시간표 / 보고서**는 추가 경로로 유지됩니다.
- 공개 Stable 패키지는 내부 `candidate` 표시 없는 `Taxo_v10_29_r1_...` 이름을 사용합니다. 7개 ZIP/EXE/START asset은 재빌드하지 않았고 동일한 asset ID/SHA-256을 유지합니다. checksum manifest만 새 파일명에 맞게 갱신했습니다.
- Workspace 데이터는 release에 포함되지 않습니다. 업데이트 전에 backup을 만들고, 10.29-r1에는 데이터 마이그레이션이 필요하지 않습니다.
