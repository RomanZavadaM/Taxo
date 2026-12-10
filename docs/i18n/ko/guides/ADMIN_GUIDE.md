# Taxo 관리 가이드

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-10:** **Stable/Latest = v10.29-r8**, 변경 불가한 정확한 소스 `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 이름이 정리된 Stable 자산 8개, prerelease=false, GitHub Latest입니다. **이전 Stable / rollback = v10.29-r1**. 현재 더 새로운 Current Test는 없습니다. Stable promotion publisher #48631111429 / run #159 SUCCESS; tag와 product source는 이동하지 않았고 제품을 다시 빌드하지 않았습니다. Exact-source START **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/무결성 PASS. r8은 동작을 유지하는 Issue #290 단계이며 UI, DB/schema, plan/fact, 계산/보고서, storage/backup, 공식 서식, 사용자 데이터는 변경되지 않았습니다. Issues #164/#290/#556은 OPEN 상태입니다.
<!-- TAXO_RELEASE_STATE_END -->

작업공간은 모든 변경 데이터를 포함하며 프로그램 파일과 분리합니다. 로컬, SMB/NAS, 동기화 폴더를 사용할 수 있지만 잠금 규칙에 따라 동시에 하나의 Taxo만 소유해야 합니다.

클라우드 동기화 폴더를 두 컴퓨터에서 동시에 사용하지 않습니다.

정기 경량 백업과 주기적 전체 복사본을 사용합니다. 업데이트, 대량 가져오기, 대량 수정 전에 백업합니다. 복원은 경로만 아니라 DB와 관리 파일 실제 바이트를 검증해야 합니다.

프로그램 업데이트는 작업공간을 교체하지 않습니다. 이후 시작, 작업공간, 인사, 차량 문서, 근태, 카탈로그, 백업을 점검합니다.

10.27-r3는 UI locale을 설정으로 저장하며 언어 변경으로 DB를 마이그레이션/번역하지 않습니다.

공식 GitHub 릴리스만 사용하고 SHA-256을 확인합니다. Windows/Win7 패키지는 악성코드/무결성 검사를 거칩니다. 새 의존성은 라이선스 정책을 따라야 하며 PyMuPDF/fitz는 금지됩니다.

## Stable 10.29-r8 — 업데이트

- Stable/Latest는 **v10.29-r8**, exact product source는 `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, canonical asset은 8개입니다.
- 최상위 직접 진입점 **근무시간표 / 일정 / 보고서**가 복원되었고 **직원 → 등록부 / 계획 / 근무시간표 / 보고서**는 추가 경로로 유지됩니다.
- GitHub의 Stable asset 파일명은 깔끔한 `Taxo_v10_29_r8_...` 형식을 사용하지만, 공개된 **portable ZIP**을 압축 해제하면 최상위 폴더 이름에 여전히 `candidate_r8`이 포함됩니다. 이는 최종 release-readiness 감사에서 확인된 10.29-r8의 알려진 패키징 문제이며, `Taxo.exe` / `Taxo.app` 자체 버전은 계속 10.29-r8입니다.
- Workspace 데이터는 release에 포함되지 않습니다. 업데이트 전에 backup을 만들고, 10.29-r8에는 데이터 마이그레이션이 필요하지 않습니다.
