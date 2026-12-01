# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo는 운송 사업자를 위한 데스크톱 시스템입니다. 직원과 차량, 근무표와 근로시간, 운행 문서, 명령서, 문서, 서신, 정비, 보고서, TCC 차량 명세서 및 백업을 다룹니다.

## 현재 상태

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), canonical asset 8개, 정확한 제품 소스 `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test:** [Taxo 10.27-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1), prerelease=true, canonical asset 8개, 정확한 immutable product/tag target `2aed24532792c5c94a6a235ab69961891f1e30da`. exact-source START 1839/1839, Windows, Windows 7, macOS Intel/ARM 및 Windows/Win7 Defender·무결성 검사를 통과했고 publisher #46648148140도 성공했습니다.

**Stable / Latest는 v10.26-r4를 유지합니다.** r1은 Issue #290의 두 번째 아키텍처 전용 Test 단계이며 Stable 다운로드 링크는 r4를 유지합니다.

## r1의 변경 사항

r1은 동작을 바꾸지 않는 분리 작업입니다. `waybill_date_range_label`과 `waybill_time_label`을 `main.py`에서 `src/taxo/waybill_datetime.py`로 옮겼습니다. `main.py`는 15,617줄에서 15,597줄로 줄었습니다. 기존 `main.<function>` 이름은 import/re-export로 계속 사용할 수 있습니다.

r1은 DB 스키마, plan/fact, 저장 구조 또는 사용자 데이터를 변경하지 않습니다. 이전 r10의 주행거리계/주행거리 분리는 `src/taxo/waybill_odometer.py`에 그대로 있으며 문서 카탈로그와 source-owned 문서 기능도 변경되지 않습니다.

## 언어 상태

**Taxo 애플리케이션 UI는 현재 우크라이나어입니다.** 실행 중 UI 언어 전환/i18n 기능은 없습니다. Windows 설치 프로그램은 우크라이나어와 영어를 지원합니다. 이 페이지는 한국어 문서/README 번역이며, 한국어 애플리케이션 UI를 의미하지 않습니다.

## 다운로드 — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [전체 릴리스](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## 데이터와 문서

데이터베이스와 문서는 별도의 작업 공간에 보관하고 업데이트 전에 백업하십시오. 사용자 데이터베이스, 스캔 및 개인 문서는 release에 포함되지 않습니다.

[사용자 안내서(우크라이나어)](../guides/USER_MANUAL.md) · [빠른 시작(우크라이나어)](../guides/QUICK_START.md) · [릴리스 기록](../releases/RELEASE_INDEX.md)

개발/recovery는 [START_HERE.md](../../START_HERE.md)에서 시작합니다. 우크라이나어 README와 실제 GitHub 상태가 기준입니다.

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
