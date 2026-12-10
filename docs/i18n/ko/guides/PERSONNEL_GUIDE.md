# 인사 작업

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-10:** **Stable/Latest = v10.29-r1**, 정확한 소스 `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 이름이 정리된 Stable 자산 8개입니다. **Current Test = v10.29-r8**, 변경 불가한 정확한 소스 `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 자산 8개, prerelease=true. START **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/무결성 PASS, publisher #48566023401 / run #158 SUCCESS. r8은 동작을 유지하는 Issue #290의 작은 단계로, `schedule_audit_day_status_text`를 `main.py`에서 `src/taxo/schedule_audit_values.py`로 분리했습니다. `main.py`는 14,968 → 14,957줄입니다. UI, DB/schema, plan/fact, 계산과 보고서, storage/backup, 공식 서식, 사용자 데이터는 변경되지 않았습니다. Issues #164/#290/#556은 OPEN 상태입니다.
<!-- TAXO_RELEASE_STATE_END -->



## Stable 10.29-r1 — 업데이트

- Stable/Latest는 **v10.29-r1**, exact product source는 `f91b204013de3eed8ce475dd88cfb422e39dffdf`, canonical asset은 8개입니다.
- 최상위 직접 진입점 **근무시간표 / 일정 / 보고서**가 복원되었고 **직원 → 등록부 / 계획 / 근무시간표 / 보고서**는 추가 경로로 유지됩니다.
- 공개 Stable 패키지는 내부 `candidate` 표시 없는 `Taxo_v10_29_r1_...` 이름을 사용합니다. 7개 ZIP/EXE/START asset은 재빌드하지 않았고 동일한 asset ID/SHA-256을 유지합니다. checksum manifest만 새 파일명에 맞게 갱신했습니다.
- Workspace 데이터는 release에 포함되지 않습니다. 업데이트 전에 backup을 만들고, 10.29-r1에는 데이터 마이그레이션이 필요하지 않습니다.
