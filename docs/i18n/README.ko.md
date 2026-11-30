# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo는 운송 사업자를 위한 데스크톱 시스템입니다. 직원과 차량, 근무표와 근로시간, 운행 문서, 명령서, 문서, 서신, 정비, 보고서, TCC 차량 명세서 및 백업을 다룹니다.

## 현재 상태

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8개 canonical assets, 정확한 제품 소스 `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test:** [Taxo 10.26-r6](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r6), prerelease=true, 8개 canonical assets, 정확한 immutable product/tag target `f1ff1428b350f4b6d6879f94c94cfe1375531f63`. 최종 exact-source Windows, Windows 7, macOS Intel/ARM 및 Windows/Win7 Defender·무결성 검사를 통과했고 publisher #46443441180도 성공했습니다.

**Stable / Latest는 v10.26-r4를 유지합니다.** 통합 문서 카탈로그와 정확한 원본 레코드 이동 기능 검증에는 r6를 사용하고, Stable 다운로드 링크는 의도적으로 r4를 유지합니다.

## r6의 변경 사항

통합 «문서» 카탈로그가 이제 기존 세 가지 소스를 파일 이동이나 복제 없이 읽기 전용으로 인덱싱합니다.

- 서신 레지스트리와 검증된 관리 첨부 파일;
- `employee_documents`의 직원 문서;
- `vehicle_documents`의 차량 문서.

파일과 메타데이터의 소유권은 원래 모듈에 남습니다. 이름 추측 대신 안정적인 Taxo ID를 사용합니다. r6에는 별도의 **«원본으로 이동»** 동작이 추가됩니다. 서신은 정확한 서신 레코드로, 직원 문서는 정확한 레지스트리 행(필요한 경우 보관된 레코드 포함)으로, 차량 문서는 정확한 차량과 문서 레코드로 이동합니다. 차량 관리 사본은 size/SHA256으로 검증되고, 서신 첨부 파일은 기존 무결성 검사를 사용하며, «내 폴더»는 논리적 소속만 저장합니다. r6는 OCR/AI APPLY, 자동 중복 병합 또는 물리적 파일 재배치를 활성화하지 않습니다.

Stable r4에는 유연한 TCC 모델도 포함됩니다. 한 사람을 여러 차량에 배정할 수 있고, 한 차량에는 TCC 담당자가 0명·1명·여러 명일 수 있으며, 담당자가 없는 차량도 명세서에 남아 빈 담당자 필드로 내보낼 수 있습니다.

## 언어 상태

**Taxo 애플리케이션 UI는 현재 우크라이나어입니다.** 실행 중 UI 언어 전환/i18n 기능은 없습니다. Windows 설치 프로그램은 우크라이나어와 영어를 지원합니다. 이 페이지는 한국어 문서/README 번역이며, 한국어 애플리케이션 UI를 의미하지 않습니다.

## 다운로드 — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [전체 릴리스](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## 데이터와 문서

데이터베이스와 문서는 별도의 작업 공간에 보관하고 업데이트 전에 백업하십시오. 사용자 데이터베이스, 스캔 및 개인 문서는 release에 포함되지 않습니다.

[사용자 안내서(우크라이나어)](../guides/USER_MANUAL.md) · [빠른 시작(우크라이나어)](../guides/QUICK_START.md) · [릴리스 기록](../releases/RELEASE_INDEX.md)

개발/recovery는 [START_HERE.md](../../START_HERE.md)에서 시작합니다. 우크라이나어 README와 실제 GitHub 상태가 기준입니다.

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
