# Taxo 문서 — 한국어

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-07:** **Stable/Latest = v10.29-r1**, exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 동일한 8개 canonical assets입니다. START **1949/1949 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integrity PASS. Test publisher #47823128673 및 Stable promotion publisher #47826029577 모두 SUCCESS이며, promotion은 rebuild나 tag move 없이 동일한 tag/source/assets를 재사용했습니다. Previous Stable / rollback은 **v10.28-r3**입니다. r1은 최상위 **근무시간표 / 일정 / 보고서** 직접 진입점을 복원하고 **직원 → 등록부 / 계획 / 근무시간표 / 보고서**도 추가 경로로 유지합니다. DB/schema, plan/fact, storage/backup 및 공식 양식은 변경되지 않았습니다. Issues #164/#556은 더 넓은 수동 UX 승인 범위로 OPEN 상태를 유지합니다.
<!-- TAXO_RELEASE_STATE_END -->

이 트리는 Taxo의 현재 한국어 문서입니다. 업무 데이터의 기준 언어는 우크라이나어이며, 현지화는 표시만 바꿉니다.

- r5는 Issue #164 UX 변경입니다. P-5, 차량 문서 상태, 근무시간 보고서에서 형식 선택 + 하나의 저장 동작을 사용하며 Control №340 명칭을 통일합니다.
- r4는 Issue #290의 아키텍처 전용 변경입니다. duration-value helper를 `src/taxo/duration_values.py`로 옮겼고 `main.py`는 15,473 → 15,414줄입니다. 동작과 데이터 계약은 변경되지 않았습니다.
- r3은 Issue #290의 아키텍처 전용 변경입니다. route schedule/time helper를 `src/taxo/route_schedule.py`로 옮겼고 `main.py`는 15,580 → 15,473줄로 줄었습니다. 동작, DB/schema, storage는 변경되지 않았습니다.

## 현재 릴리스 상태
- **Stable / Latest:** 10.28-r3, exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 변경 없는 8 assets, prerelease=false, GitHub Latest; promotion #47406626938 SUCCESS.
- **Current Test:** v10.28-r8, exact source `1c033aaacb8f725de4b4c70b57b6499303db5765`, 8 assets, prerelease=true; START 1931/1931 + platform/security PASS; publisher #47681414488 SUCCESS.
- r1은 준비된 DOCX 제안 파일명에서 내부 snapshot ID를 제거하고 읽기 쉬운 시간 + 편집 revision을 사용합니다.
- Issue #164는 더 넓은 UX/파일명 작업을 위해 열려 있고, Issue #556은 수동 DPI/탐색 검증을 위해 열려 있습니다.
- 이전 Test: 10.28-r2.
## 가이드
- [빠른 시작](guides/QUICK_START.md)
- [사용자 설명서](guides/USER_MANUAL.md)
- [관리 및 백업](guides/ADMIN_GUIDE.md)
- [인사](guides/PERSONNEL_GUIDE.md)
- [보고서](guides/REPORTS_GUIDE.md)
- [운영 및 STOIR](guides/OPERATIONS_STOIR_GUIDE.md)
- [운행기록계](guides/TACHOGRAPH_GUIDE.md)
- [문제 해결](guides/TROUBLESHOOTING.md)

## 시스템
- [시스템 개요](SYSTEM_OVERVIEW.md)
- [데이터 모델 및 저장](DATA_MODEL_AND_STORAGE.md)
- [문서 저장 및 AI 분류](DOCUMENT_STORAGE_AND_AI_CLASSIFICATION.md)
- [제품 상태](PRODUCT_STATUS.md)
- [저작권 및 라이선스](LEGAL_AND_COPYRIGHT.md)

과거 WORKLOG, 릴리스 노트, 감사 기록은 정식 프로젝트 이력으로 유지하며 소급 번역하지 않습니다.
