# Taxo 제품 상태

**Stable / Latest:** 10.27-r1. **Current Test:** 10.27-r3, 정확한 제품 소스 `4a13bae3ef4790f01ae65e8da0717d7ea014aac7`, canonical asset 8개, prerelease=true; publisher #46969384618 성공. Issue #769 제품 범위는 통합되었고 recovery 마무리 작업이 진행 중입니다.

Taxo는 인사/운전자, 근로시간 계획/실적, 노선/운행 문서, 명령, 서신, 교육/실습, 차량/문서, STOIR, 아날로그 운행기록계, 보고서, 문서 저장, 백업/복원을 포함합니다.

통합 문서 카탈로그는 모듈 소유 파일을 두 번째 물리 DB 없이 표시합니다. OCR/AI는 ANALYZE → PROPOSE → REVIEW → 명시적 APPLY만 허용하며 자동 APPLY, 묵시적 병합, 물리 재정렬은 없습니다.

TCC 차량 배정은 many-to-many이며 운영 운전자↔차량 배정과 분리됩니다.

## 10.27-r3
- 정확한 릴리스: `v10.27-r3`, START 1875/1875 + Windows/Win7/macOS + Defender/무결성 PASS
- 명시적 소유자 승인 전 Stable은 10.27-r1 유지
- UI: uk/en/de/es/fr/ko/ja/zh-CN
- 재시작 후 적용되는 저장형 언어 선택
- 저장 선택값의 display↔canonical 매핑
- Windows/Windows 7 설치 프로그램 8개 언어
- 모든 프로젝트 언어의 현재 문서
- 명시적 승인 전 Stable은 10.27-r1 유지
