# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo는 운송 사업자를 위한 데스크톱 시스템입니다. 직원과 차량, 근무표와 근로시간, 운행 문서, 명령서, 문서 관리, 정비, 보고서 및 백업을 다룹니다.

## 현재 버전

**Stable / Latest: [Taxo 10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2).** 8개 파일, 정확한 제품 소스 `5bf46477780f86de5e5ad42276a29bfdee70ed10`, prerelease=false, GitHub Latest.

**Current Test: [Taxo 10.26-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r3).** 8개 파일, 정확한 제품 소스 `9bc49065483b26a58064ce6f632bc82751018504`, prerelease=true. r3는 TCC 배정이 보고서 날짜에 실제로 유효해야 하며, 자체/장부 차량에 TCC 운전자·직원이 저장되어 있지 않으면 PDF/XLSX 내보내기를 차단합니다. Issue #710은 수동 검수 전까지 열려 있습니다. 이전 Stable / rollback: [Taxo 10.26-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r1).

10.26-r2에서는 TCC 직원↔차량 연결과 작업용 운전자↔차량 연결을 서로 분리한 상태로 유지합니다. 기존 TCC 연결의 유효기간과 메모는 이제 **«편집…»** 또는 더블클릭으로 삭제 후 재등록 없이 수정할 수 있으며, 겹치는 기간은 계속 차단됩니다.

## 다운로드

Stable: [START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r2/Taxo_v10_26_candidate_r2_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r2/SHA256SUMS_v10_26_r2.txt) · [전체 릴리스](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2).

## 데이터와 문서

데이터베이스와 문서는 별도의 작업 폴더에 보관하고 업데이트 전에 백업하십시오. [사용자 안내서(우크라이나어)](../guides/USER_MANUAL.md) · [빠른 시작](../guides/QUICK_START.md) · [릴리스 기록](../releases/RELEASE_INDEX.md).

개발 작업은 [START_HERE.md](../../START_HERE.md)에서 시작합니다. 우크라이나어 README와 실제 GitHub 상태가 기준입니다.

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
