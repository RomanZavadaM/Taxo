# 문제 해결

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-10:** **Stable/Latest = v10.29-r8**, 변경 불가한 정확한 소스 `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 이름이 정리된 Stable 자산 8개, prerelease=false, GitHub Latest입니다. **이전 Stable / rollback = v10.29-r1**. 현재 더 새로운 Current Test는 없습니다. Stable promotion publisher #48631111429 / run #159 SUCCESS; tag와 product source는 이동하지 않았고 제품을 다시 빌드하지 않았습니다. Exact-source START **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/무결성 PASS. r8은 동작을 유지하는 Issue #290 단계이며 UI, DB/schema, plan/fact, 계산/보고서, storage/backup, 공식 서식, 사용자 데이터는 변경되지 않았습니다. Issues #164/#290/#556은 OPEN 상태입니다.
<!-- TAXO_RELEASE_STATE_END -->

**시작되지 않음:** 전체 패키지를 설치/압축해제하고 START.bat를 ZIP 안에서 실행하지 않습니다.

**작업공간을 열 수 없음:** 경로, 쓰기 권한, 잠금을 확인합니다. 동기화 폴더는 동기화 완료 후 사용하고 병행 사용하지 않습니다.

**문서 복사본 없음:** DB 경로만으로 실제 바이트 존재를 보장하지 않습니다. 관리 저장소와 전체 백업을 확인합니다. 원본/백업이 없으면 재생성할 수 없습니다.

**보고서에 실적 없음:** 계획과 실적은 별개입니다. 실적을 입력/확인하거나 명시적으로 계획 사용을 허용합니다.

**언어가 바뀌지 않음:** 10.27-r3는 재시작 후 저장 언어를 적용합니다.

**설치 언어 오류:** 설치 프로그램을 다시 시작해 8개 언어 중 선택합니다. 앱 언어는 Taxo에서 별도 선택합니다.

업데이트 후 시작, 작업공간, 역할, 차량 문서, 근태 하루, 카탈로그, 백업/복원을 확인합니다.

## Windows Defender / SmartScreen

실행용 빌드는 공식 Stable release에서만 받고 `SHA256SUMS_v10_29_r8.txt`와 SHA-256을 확인합니다. Defender나 SmartScreen을 전역으로 끄지 마십시오. Windows가 파일을 차단하거나 격리하면 먼저 checksum을 확인하고 **Windows 보안 → 보호 기록**을 검토합니다. 공식 release의 검증된 파일에 대해서만 SmartScreen 경고 우회를 고려하며, SHA-256이 다르면 실행하지 마십시오.

## macOS가 앱 실행을 차단하는 경우

ZIP을 완전히 풉니다. Gatekeeper가 `Taxo.app`을 차단하면 공식 Stable release에서 받은 패키지인지와 checksum을 확인한 뒤 **Control-click → Open** 또는 **System Settings → Privacy & Security → Open Anyway**를 사용합니다. macOS 보안을 전역으로 끄지 마십시오.

## Portable 폴더를 옮겼거나 데이터가 사라진 것처럼 보이는 경우

프로그램 폴더를 옮겨도 별도로 저장되는 workspace가 이동되거나 삭제되어서는 안 됩니다. 이동 후 빈 DB가 보이면 데이터를 다시 입력하지 말고 먼저 선택된 workspace를 확인하십시오. 다른 컴퓨터로 데이터를 옮길 때는 **Full copy / transfer**를 사용합니다.

## Backup이 열리지 않거나 restore가 실패하는 경우

활성 workspace 위에 backup을 수동으로 풀거나 개별 SQLite 파일을 바꾸지 마십시오. Taxo에서 새/빈 폴더로 복원합니다. 아카이브가 손상되었거나 integrity 검증에 실패하거나 필수 관리 파일이 없으면 다른 검증된 backup을 사용하십시오. Taxo는 이런 손실을 숨기지 않고 보고하도록 설계되었습니다.

## Logs 및 안전하게 공유할 진단 정보

기술 로그는 workspace의 `Logs` 폴더에 있으며 오류 시 `Taxo_errors.log`도 확인합니다. 보통 Taxo 버전, OS/아키텍처, 정확한 재현 단계, 오류 메시지/스크린샷, 관련 log 파일이면 충분합니다. 공개 issue에 실제 SQLite DB, 스캔 또는 개인정보 문서를 올리지 마십시오.


## Stable 10.29-r8 — 업데이트

- Stable/Latest는 **v10.29-r8**, exact product source는 `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, canonical asset은 8개입니다.
- 최상위 직접 진입점 **근무시간표 / 일정 / 보고서**가 복원되었고 **직원 → 등록부 / 계획 / 근무시간표 / 보고서**는 추가 경로로 유지됩니다.
- GitHub의 Stable asset 파일명은 깔끔한 `Taxo_v10_29_r8_...` 형식을 사용하지만, 공개된 **portable ZIP**을 압축 해제하면 최상위 폴더 이름에 여전히 `candidate_r8`이 포함됩니다. 이는 최종 release-readiness 감사에서 확인된 10.29-r8의 알려진 패키징 문제이며, `Taxo.exe` / `Taxo.app` 자체 버전은 계속 10.29-r8입니다.
- Workspace 데이터는 release에 포함되지 않습니다. 업데이트 전에 backup을 만들고, 10.29-r8에는 데이터 마이그레이션이 필요하지 않습니다.
