# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo는 운송 사업자를 위한 데스크톱 시스템입니다. 직원과 차량, 근무표와 근로시간, 운행 문서, 명령서, 문서, 서신, 정비, 보고서, TCC 차량 명세서 및 백업을 다룹니다.

## 현재 상태

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), canonical asset 8개, 정확한 제품 소스 `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test:** [Taxo 10.26-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r8), prerelease=true, canonical asset 8개, 정확한 immutable product/tag target `a4e135f5a620b131d981649090dd31f7da731103`. exact-source START 1823/1823, Windows, Windows 7, macOS Intel/ARM 및 Windows/Win7 Defender·무결성 검사를 통과했고 publisher #46495365505도 성공했습니다.

**Stable / Latest는 v10.26-r4를 유지합니다.** r8은 통합 문서 카탈로그에서 STOIR 정비/수리 이벤트에 실제로 저장된 문서를 시험하기 위한 버전이며 Stable 다운로드 링크는 계속 r4를 가리킵니다.

## r8의 변경 사항

r8은 이미 기록된 STOIR 정비/수리 이벤트에 사용자가 실제로 첨부하는 파일을 위한 source-owned 파일 도메인을 추가합니다. 대상은 정비/수리 акт, 프로토콜/결론, 청구서/납품서, 작업/상태 사진, 기타 STOIR 문서입니다. bytes는 `Data/STOIRDocuments`에 복사되고 metadata와 stable document ID는 기존 메인 DB의 `vehicle_maintenance_documents` 테이블에 저장됩니다. 사용자가 선택한 원본 파일은 이동하거나 삭제하지 않습니다.

통합 카탈로그에는 읽기 전용 source `stoir_document` 하나만 추가됩니다. “선택 항목 열기”는 무결성을 확인한 저장 파일을 열고, **“원본으로 이동”**은 STOIR에서 정확한 차량과 정비 이벤트를 엽니다. “내 폴더”에는 `stoir_document:<id>` 논리 키만 저장됩니다. 전체 workspace backup/restore는 이 파일들을 포함하고 size/SHA-256을 검증합니다.

`Output`에 생성되는 운행일지, 활동 확인 양식, 보고서, 일정표 및 기타 PDF/DOCX 결과물은 Taxo가 생성했다는 이유만으로 카탈로그 source가 되지 않습니다. OTK 프로토콜은 계속 차량 문서이며, 반환된 종이 스캔은 DocumentVault에 남고, 수리 요청 첨부 파일은 이번 r8 범위에 포함되지 않습니다.

OCR/AI는 명시적 APPLY 전에 ANALYZE → PROPOSE → REVIEW를 유지합니다. 자동 APPLY, 자동 중복 병합, source 파일의 물리적 재배치는 없습니다.

## 언어 상태

**Taxo 애플리케이션 UI는 현재 우크라이나어입니다.** 실행 중 UI 언어 전환/i18n 기능은 없습니다. Windows 설치 프로그램은 우크라이나어와 영어를 지원합니다. 이 페이지는 한국어 문서/README 번역이며, 한국어 애플리케이션 UI를 의미하지 않습니다.

## 다운로드 — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [전체 릴리스](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## 데이터와 문서

데이터베이스와 문서는 별도의 작업 공간에 보관하고 업데이트 전에 백업하십시오. 사용자 데이터베이스, 스캔 및 개인 문서는 release에 포함되지 않습니다.

[사용자 안내서(우크라이나어)](../guides/USER_MANUAL.md) · [빠른 시작(우크라이나어)](../guides/QUICK_START.md) · [릴리스 기록](../releases/RELEASE_INDEX.md)

개발/recovery는 [START_HERE.md](../../START_HERE.md)에서 시작합니다. 우크라이나어 README와 실제 GitHub 상태가 기준입니다.

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
