# 운행기록계 가이드

<!-- TAXO_RELEASE_STATE_START -->
> **릴리스 상태 — 2026-12-10:** **Stable/Latest = v10.29-r8**, 변경 불가한 정확한 소스 `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 이름이 정리된 Stable 자산 8개, prerelease=false, GitHub Latest입니다. **이전 Stable / rollback = v10.29-r1**. 현재 더 새로운 Current Test는 없습니다. Stable promotion publisher #48631111429 / run #159 SUCCESS; tag와 product source는 이동하지 않았고 제품을 다시 빌드하지 않았습니다. Exact-source START **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/무결성 PASS. r8은 동작을 유지하는 Issue #290 단계이며 UI, DB/schema, plan/fact, 계산/보고서, storage/backup, 공식 서식, 사용자 데이터는 변경되지 않았습니다. Issues #164/#290/#556은 OPEN 상태입니다.
<!-- TAXO_RELEASE_STATE_END -->

Taxo는 아날로그 차트 스캔을 별도 원본 도메인으로 지원합니다.

절차: 운전자/차량/날짜 선택 → 스캔 추가/열기 → 자동 인식은 후보로만 사용 → 구간 검토/수정 → 확인 → 보고서/통계 사용.

스캔은 안정적인 ID로 저장되며 통합 카탈로그에서 read-only로 볼 수 있고 정확한 운행기록계 레코드로 이동할 수 있습니다.

자동 인식은 확정 사실이 아닙니다. 근로시간 분석에 사용하기 전 담당자가 확인해야 합니다. 운행기록계 DB와 스캔 파일은 기존 백업 규칙에 포함됩니다.


## 데이터 안전성과 언어 표시

Taxo의 언어 전환은 화면 표시만 바꿉니다. 운행 형태, 작업 상태, 활동 종류처럼 데이터베이스에 저장되는 업무 값은 기존의 우크라이나어 기준값을 그대로 유지합니다. 따라서 한국어 화면에서 항목을 선택하더라도 저장·복원·보고서 계산에 사용되는 내부 값은 변하지 않습니다. 공식 우크라이나어 출력 양식도 자동으로 번역하지 않습니다.

## Stable 10.29-r8 — 업데이트

- Stable/Latest는 **v10.29-r8**, exact product source는 `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, canonical asset은 8개입니다.
- 최상위 직접 진입점 **근무시간표 / 일정 / 보고서**가 복원되었고 **직원 → 등록부 / 계획 / 근무시간표 / 보고서**는 추가 경로로 유지됩니다.
- GitHub의 Stable asset 파일명은 깔끔한 `Taxo_v10_29_r8_...` 형식을 사용하지만, 공개된 **portable ZIP**을 압축 해제하면 최상위 폴더 이름에 여전히 `candidate_r8`이 포함됩니다. 이는 최종 release-readiness 감사에서 확인된 10.29-r8의 알려진 패키징 문제이며, `Taxo.exe` / `Taxo.app` 자체 버전은 계속 10.29-r8입니다.
- Workspace 데이터는 release에 포함되지 않습니다. 업데이트 전에 backup을 만들고, 10.29-r8에는 데이터 마이그레이션이 필요하지 않습니다.
