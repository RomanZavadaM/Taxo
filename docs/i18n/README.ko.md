# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md) · 🇨🇳 [简体中文](README.zh-CN.md)

Taxo는 운송 사업자를 위한 데스크톱 시스템입니다. 직원과 차량, 근무표와 근로시간, 운행 문서, 명령서, 문서, 서신, 정비, 보고서, TCC 차량 명세서 및 백업을 다룹니다.

## 현재 상태

**Stable / Latest:** [Taxo 10.27-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1), canonical asset 8개, 정확한 제품 소스 `2aed24532792c5c94a6a235ab69961891f1e30da`, prerelease=false, GitHub Latest. exact-source START 1839/1839, Windows, Windows 7, macOS Intel/ARM 및 Windows/Win7 Defender·무결성 검사를 통과했습니다.

**Current Test:** [Taxo 10.27-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r4), canonical asset 8개, 정확한 제품 소스 `10ee33ff66d8f79757ab40291ea7f709951421bb`, prerelease=true, draft=false. START 1876/1876, Windows, Windows 7, macOS Intel/ARM 및 Windows/Win7 Defender·무결성 검사를 통과했고 publisher #47074674630도 성공했습니다. Stable/Latest는 v10.27-r1로 유지됩니다.

**Stable / Latest는 이제 v10.27-r1입니다.** 이전 Stable v10.26-r4는 변경 불가능한 롤백 체크포인트로 유지됩니다.

## r4 변경 사항

r4는 **명령 → 참여자 / 차량** 편집을 강화합니다. 역할이나 메모를 저장하기 직전에 Taxo가 활성 명령을 다시 확인합니다. 편집 창이 열린 동안 레지스트리의 활성 명령이 바뀌면 오래된 창은 쓰기를 거부하고 원래 행을 그대로 유지하며 편집을 다시 열도록 안내합니다. 기존 regression은 추가/검색/편집/삭제/재열기/preview/DOCX/PDF/JPG 및 backup→restore를 이미 다룹니다. Issue #553은 소유자의 수동 승인 전까지 열려 있습니다.

## r2 변경 사항

r2는 동작을 변경하지 않습니다. `parse_attestation_period`와 `format_attestation_period`를 `main.py`에서 `src/taxo/attestation_period.py`로 옮겼습니다. `main.py`는 15,597줄에서 15,579줄로 줄었습니다. 경로 parser는 옮기지 않았고 공유 `time_to_minutes` 로직도 복제하지 않았습니다.

## r1의 변경 사항

r1은 동작을 바꾸지 않는 분리 작업입니다. `waybill_date_range_label`과 `waybill_time_label`을 `main.py`에서 `src/taxo/waybill_datetime.py`로 옮겼습니다. `main.py`는 15,617줄에서 15,597줄로 줄었습니다. 기존 `main.<function>` 이름은 import/re-export로 계속 사용할 수 있습니다.

r1은 DB 스키마, plan/fact, 저장 구조 또는 사용자 데이터를 변경하지 않습니다. 이전 r10의 주행거리계/주행거리 분리는 `src/taxo/waybill_odometer.py`에 그대로 있으며 문서 카탈로그와 source-owned 문서 기능도 변경되지 않습니다.

## 언어 지원

Taxo 10.27-r4는 애플리케이션 UI를 **우크라이나어, 영어, 독일어, 스페인어, 프랑스어, 한국어, 일본어, 중국어 간체**로 제공합니다. 언어 선택기는 애플리케이션 메뉴에 있으며, 선택 내용은 저장되고 Taxo를 다시 시작한 뒤 적용됩니다.

저장되는 업무 값의 기준 언어는 계속 우크라이나어입니다. 현지화는 표시 계층에만 적용되며 SQLite 값, 계획/실적 데이터 또는 사용자 파일을 다시 쓰지 않습니다. Windows 및 Windows 7 설치 프로그램도 동일한 8개 언어를 지원합니다. 현재 사용자/관리자 문서는 모든 프로젝트 언어로 유지됩니다.

## 다운로드 — Stable 10.27-r1

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.27-r1/Taxo_v10_27_candidate_r1_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.27-r1/SHA256SUMS_v10_27_r1.txt) · [전체 릴리스](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1)

## 데이터와 문서

데이터베이스와 문서는 별도의 작업 공간에 보관하고 업데이트 전에 백업하십시오. 사용자 데이터베이스, 스캔 및 개인 문서는 release에 포함되지 않습니다.

[사용자 안내서(우크라이나어)](../guides/USER_MANUAL.md) · [빠른 시작(우크라이나어)](../guides/QUICK_START.md) · [릴리스 기록](../releases/RELEASE_INDEX.md)

개발/recovery는 [START_HERE.md](../../START_HERE.md)에서 시작합니다. 우크라이나어 README와 실제 GitHub 상태가 기준입니다.

[한국어 문서](ko/README.md)

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
