# Security and Compliance

## 개인정보 보호 원칙

1. 원본 미디어와 분석 산출물을 분리 저장합니다.
2. 외부 모델 전송 전 PII masking을 수행합니다.
3. tenant_id와 role scope를 모든 검색/조회/실행 경로에 적용합니다.
4. 감사 로그는 append-only 형태로 남깁니다.
5. 고위험 자동 실행은 Human Review를 거칩니다.

## PII 처리

- 전화번호, 이메일, 주민등록번호 패턴 탐지
- 얼굴/차량번호/문서상 개인정보 비식별화 모듈 연결 가능
- 민감 원본은 object storage lifecycle rule로 보관기간 제한

## 권한 모델

| Role | 권한 |
|---|---|
| Viewer | 케이스 조회 |
| Analyst | 분석 재실행, 코멘트 작성 |
| Supervisor | 워크플로 승인/반려 |
| Admin | 정책/지식베이스/사용자 관리 |

## 감사 로그 이벤트

- case.created
- media.uploaded
- model.called
- pii.masked
- agent.plan.generated
- workflow.approved
- workflow.executed
- user.override

## 상용 도입 전 체크리스트

- SSO/SAML 연동
- 고객사별 데이터 보관 기간 설정
- 모델 제공자별 데이터 사용 약관 검토
- 개인정보 영향평가
- 장애 대응 Runbook
- 백업/복구 리허설
- 관리자 권한 분리

