# 운영 및 STOIR

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-10:** **Stable/Latest = v10.29-r8**, 변경 불가한 정확한 소스 `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 이름이 정리된 Stable 자산 8개, prerelease=false, GitHub Latest입니다. **이전 Stable / rollback = v10.29-r1**. 현재 더 새로운 Current Test는 없습니다. Stable promotion publisher #48631111429 / run #159 SUCCESS; tag와 product source는 이동하지 않았고 제품을 다시 빌드하지 않았습니다. Exact-source START **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/무결성 PASS. r8은 동작을 유지하는 Issue #290 단계이며 UI, DB/schema, plan/fact, 계산/보고서, storage/backup, 공식 서식, 사용자 데이터는 변경되지 않았습니다. Issues #164/#290/#556은 OPEN 상태입니다.
<!-- TAXO_RELEASE_STATE_END -->

운영 영역은 노선, 운전자–차량 쌍, 운행 문서, 명령, 준비 문서를 다룹니다.

명령에는 여러 직원/차량과 명시적 쌍을 포함할 수 있고 참여자를 편집할 수 있습니다. 회사 절차에서 요구하면 서명된 종이가 최종 근거입니다.

운행 문서는 계획/노선에서 생성되는 출력으로 날짜 탐색, 다일 노선, 계획/실제 주행거리, 배정, 문서 경고를 지원합니다.

STOIR는 정비/수리 사실과 별도 수리 요청을 저장합니다. 이벤트/요청에 첨부한 실제 파일은 `Data/STOIRDocuments`로 복사되고 정확한 차량/레코드에 연결됩니다. 원본은 이동/삭제하지 않으며 크기/해시/작업공간 경계를 검사합니다. 전체 백업은 파일과 메타데이터를 포함합니다.

## Stable 10.29-r8 — 업데이트

- Stable/Latest는 **v10.29-r8**, exact product source는 `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, canonical asset은 8개입니다.
- 최상위 직접 진입점 **근무시간표 / 일정 / 보고서**가 복원되었고 **직원 → 등록부 / 계획 / 근무시간표 / 보고서**는 추가 경로로 유지됩니다.
- GitHub의 Stable asset 파일명은 깔끔한 `Taxo_v10_29_r8_...` 형식을 사용하지만, 공개된 **portable ZIP**을 압축 해제하면 최상위 폴더 이름에 여전히 `candidate_r8`이 포함됩니다. 이는 최종 release-readiness 감사에서 확인된 10.29-r8의 알려진 패키징 문제이며, `Taxo.exe` / `Taxo.app` 자체 버전은 계속 10.29-r8입니다.
- Workspace 데이터는 release에 포함되지 않습니다. 업데이트 전에 backup을 만들고, 10.29-r8에는 데이터 마이그레이션이 필요하지 않습니다.
