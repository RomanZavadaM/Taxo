# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo는 운송 사업자를 위한 데스크톱 시스템입니다. 직원과 차량, 근무표와 근로시간, 운행 문서, 명령서, 문서, 서신, 정비, 보고서, TCC 차량 명세서 및 백업을 다룹니다.

## 현재 상태

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8개 canonical assets, 정확한 제품 소스 `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test:** [Taxo 10.26-r7](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r7), prerelease=true, canonical asset 8개, 정확한 immutable product/tag target `b411ba4e982a97fa2892e8b9dfcef7785959cb05`. 최종 exact-source START, Windows, Windows 7, macOS Intel/ARM 및 Windows/Win7 Defender·무결성 검사를 통과했고 publisher #46474095549도 성공했습니다.

**Stable / Latest는 v10.26-r4를 유지합니다.** r7은 통합 문서 카탈로그와 타코그래프 스캔 소스를 시험하기 위한 버전이며 Stable 다운로드 링크는 계속 r4를 가리킵니다.

## r7의 변경 사항

r7은 **타코그래프 스캔**을 통합 문서 카탈로그의 읽기 전용 소스로 추가합니다. 파일 bytes는 `Data/TachographScans`에 그대로 있고 metadata 소유권은 타코그래프 DB에 남으며 stable identity는 `discs.id`입니다. “선택 항목 열기”는 기존 스캔을 열고, **“원본으로 이동”**은 타코그래프 탭에서 정확한 레코드를 선택하되 자동 인식을 실행하거나 intervals/status를 변경하지 않습니다. “내 폴더”에는 `tachograph_scan:<id>` 논리 키만 저장됩니다.

백업 모델은 바뀌지 않습니다. 타코그래프 DB는 기존 방식으로 백업되고, 전체 백업에서 타코그래프 스캔 옵션을 켠 경우 스캔 bytes도 포함됩니다. 교육/지침 및 준비된 템플릿 결과는 이미 PaperDocuments/DocumentVault를 통해 들어오므로 중복 인덱싱하지 않습니다. STOIR에는 독립적인 관리 파일 트리가 없고, 운행일지 파일은 정확한 영구 file↔row 소유 관계를 증명한 뒤 별도 단계에서 다룹니다.

OCR/AI는 명시적 APPLY 전에 ANALYZE → PROPOSE → REVIEW를 유지합니다. 자동 APPLY, 자동 중복 병합, 물리적 파일 재정렬은 없습니다.

## 언어 상태

**Taxo 애플리케이션 UI는 현재 우크라이나어입니다.** 실행 중 UI 언어 전환/i18n 기능은 없습니다. Windows 설치 프로그램은 우크라이나어와 영어를 지원합니다. 이 페이지는 한국어 문서/README 번역이며, 한국어 애플리케이션 UI를 의미하지 않습니다.

## 다운로드 — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [전체 릴리스](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## 데이터와 문서

데이터베이스와 문서는 별도의 작업 공간에 보관하고 업데이트 전에 백업하십시오. 사용자 데이터베이스, 스캔 및 개인 문서는 release에 포함되지 않습니다.

[사용자 안내서(우크라이나어)](../guides/USER_MANUAL.md) · [빠른 시작(우크라이나어)](../guides/QUICK_START.md) · [릴리스 기록](../releases/RELEASE_INDEX.md)

개발/recovery는 [START_HERE.md](../../START_HERE.md)에서 시작합니다. 우크라이나어 README와 실제 GitHub 상태가 기준입니다.

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
