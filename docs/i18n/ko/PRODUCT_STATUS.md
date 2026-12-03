# Taxo 제품 상태

**Stable / Latest:** 10.27-r1. **Current Test:** 10.27-r4, 정확한 제품 소스 `10ee33ff66d8f79757ab40291ea7f709951421bb`, canonical asset 8개, prerelease=true; publisher #47074674630 성공. Issue #553의 r4 보호가 통합되었으며 소유자의 수동 승인이 여전히 필요합니다.

Taxo는 인사/운전자, 근로시간 계획/실적, 노선/운행 문서, 명령, 서신, 교육/실습, 차량/문서, STOIR, 아날로그 운행기록계, 보고서, 문서 저장, 백업/복원을 포함합니다.

통합 문서 카탈로그는 모듈 소유 파일을 두 번째 물리 DB 없이 표시합니다. OCR/AI는 ANALYZE → PROPOSE → REVIEW → 명시적 APPLY만 허용하며 자동 APPLY, 묵시적 병합, 물리 재정렬은 없습니다.

TCC 차량 배정은 many-to-many이며 운영 운전자↔차량 배정과 분리됩니다.

## 10.27-r4 — 참여자 편집 보호
- 역할/메모 저장 직전에 활성 명령을 다시 확인합니다.
- 레지스트리 선택이 바뀐 뒤 오래된 편집 창이 이전 명령에 기록할 수 없습니다.
- 추가/검색/편집/삭제/재열기/preview/DOCX/PDF/JPG/backup→restore 기존 테스트는 유지됩니다.
- DB/schema, plan/fact, storage, 고정 참여자 snapshot은 변경되지 않습니다.
- Stable은 10.27-r1을 유지합니다.

## 10.27-r3
- 정확한 릴리스: `v10.27-r3`, START 1875/1875 + Windows/Win7/macOS + Defender/무결성 PASS
- 명시적 소유자 승인 전 Stable은 10.27-r1 유지
- UI: uk/en/de/es/fr/ko/ja/zh-CN
- 재시작 후 적용되는 저장형 언어 선택
- 저장 선택값의 display↔canonical 매핑
- Windows/Windows 7 설치 프로그램 8개 언어
- 모든 프로젝트 언어의 현재 문서
- 명시적 승인 전 Stable은 10.27-r1 유지
