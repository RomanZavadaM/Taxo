# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo는 운송 사업자를 위한 데스크톱 시스템입니다. 직원과 차량, 근무표와 근로시간, 운행 문서, 명령서, 문서, 서신, 정비, 보고서, TCC 차량 명세서 및 백업을 다룹니다.

## 현재 상태

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), canonical asset 8개, 정확한 제품 소스 `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test:** [Taxo 10.26-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r10), prerelease=true, canonical asset 8개, 정확한 immutable product/tag target `8fd14f9a1fea053176e7d71422e79eb95cea7b90`. exact-source START 1835/1835, Windows, Windows 7, macOS Intel/ARM 및 Windows/Win7 Defender·무결성 검사를 통과했고 publisher #46639423269도 성공했습니다.

**Stable / Latest는 v10.26-r4를 유지합니다.** r10은 Issue #290의 첫 번째 동작 보존형 아키텍처 단계이며 Stable 다운로드 링크는 계속 r4를 가리킵니다.

## r10의 변경 사항

r10은 새로운 비즈니스 기능을 추가하지 않습니다. 경로표의 주행거리계/주행거리 관련 블록을 거대한 `main.py`에서 `src/taxo/waybill_odometer.py`로 분리했습니다.

- `main.py`: 15,738 → 15,617줄;
- 새 모듈은 odometer/계획 거리 parsing, 예측/표시, 일관성 경고 및 값 저장/읽기를 담당합니다;
- 기존 `main.<function>` 이름은 호환성 import로 유지됩니다;
- 새 모듈은 Tk나 `main`에 의존하지 않습니다;
- regression guard가 ownership과 extraction 이후 no-growth budget을 고정합니다;
- schema, plan/fact, 사용자 파일, backup 및 Stable은 변경되지 않았습니다.

fresh post-r9 inventory 후 Issue #289는 completed로 종료되었습니다. `Output`의 생성 파일은 존재한다는 이유만으로 카탈로그 source가 되지 않습니다. OCR/AI는 명시적 APPLY 전에 ANALYZE → PROPOSE → REVIEW를 유지합니다.

## 언어 상태

**Taxo 애플리케이션 UI는 현재 우크라이나어입니다.** 실행 중 UI 언어 전환/i18n 기능은 없습니다. Windows 설치 프로그램은 우크라이나어와 영어를 지원합니다. 이 페이지는 한국어 문서/README 번역이며, 한국어 애플리케이션 UI를 의미하지 않습니다.

## 다운로드 — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [전체 릴리스](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## 데이터와 문서

데이터베이스와 문서는 별도의 작업 공간에 보관하고 업데이트 전에 백업하십시오. 사용자 데이터베이스, 스캔 및 개인 문서는 release에 포함되지 않습니다.

[사용자 안내서(우크라이나어)](../guides/USER_MANUAL.md) · [빠른 시작(우크라이나어)](../guides/QUICK_START.md) · [릴리스 기록](../releases/RELEASE_INDEX.md)

개발/recovery는 [START_HERE.md](../../START_HERE.md)에서 시작합니다. 우크라이나어 README와 실제 GitHub 상태가 기준입니다.

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
