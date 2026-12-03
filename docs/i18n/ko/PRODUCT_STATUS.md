# Taxo 제품 상태

**Stable / Latest:** 10.27-r4, 정확한 제품 소스 `10ee33ff66d8f79757ab40291ea7f709951421bb`, 변경되지 않은 canonical asset 8개, prerelease=false, GitHub Latest입니다. START 1876/1876, Windows/Win7/macOS 및 Defender/무결성 PASS, promotion publisher #47096686322 성공. **Current Test:** 별도의 더 최신 prerelease는 없습니다. 이전 Stable / rollback: v10.27-r1.

## 10.27-r4 — 참여자 편집 보호
- 역할/메모 저장 직전에 활성 명령을 다시 확인합니다.
- 레지스트리 선택이 바뀐 뒤 오래된 편집 창이 이전 명령에 쓰지 못합니다.
- 추가/검색/편집/삭제/재열기/preview/DOCX/PDF/JPG/backup→restore 기존 커버리지는 유지됩니다.
- DB/schema, plan/fact, storage, 고정 participant snapshot 변경 없음.
- Issue #553은 소유자의 명시적 승인 후 completed로 닫혔습니다.

Taxo는 인사/운전자, 근로시간 계획/실적, 노선/운행 문서, 명령, 서신, 교육/실습, 차량/문서, STOIR, 아날로그 운행기록계, 보고서, 문서 저장, 백업/복원을 포함합니다.

통합 문서 카탈로그는 모듈 소유 파일을 두 번째 물리 DB 없이 표시합니다. OCR/AI는 ANALYZE → PROPOSE → REVIEW → 명시적 APPLY만 허용합니다.

## 현지화
runtime UI와 Windows/Windows 7 설치 프로그램은 uk/en/de/es/fr/ko/ja/zh-CN을 지원합니다. 현지화는 표시 전용이며 저장된 canonical 업무 값, 자유 사용자 데이터, 공식 우크라이나어 출력 문서를 조용히 다시 쓰거나 번역하지 않습니다.
