# Demo Script

## 1분 피치

“OmniPulse는 영상, 음성, 텍스트가 섞인 현실의 업무 요청을 하나의 케이스로 이해하는 멀티모달 Agent입니다. 단순 요약이 아니라 근거를 Evidence Graph로 남기고, 위험도 판단, 담당 부서 배정, 답변 초안, 워크플로 승인까지 연결합니다.”

## 데모 순서

1. 대시보드 접속
2. 도로 파손 민원 텍스트 입력
3. Agent 분석 실행
4. Risk Level과 Review 필요 여부 확인
5. Evidence Graph에서 텍스트/시스템/fusion 근거 확인
6. 추천 액션: 긴급 검토, 담당 부서 배정, 답변 초안 확인
7. API docs에서 파일 업로드 endpoint 소개
8. 보안 문서에서 PII masking, audit trail 설명

## 심사위원/고객 질문 대응

### Q. 그냥 ChatGPT에 파일 넣는 것과 다른 점은?

A. OmniPulse는 단일 대화가 아니라 업무 시스템입니다. 케이스, 근거, 권한, 정책, 감사 로그, 승인 큐, 담당자 라우팅이 포함되어 실제 조직 프로세스에 들어갈 수 있습니다.

### Q. 모델이 틀리면 어떻게 하나?

A. 고위험/저신뢰 케이스는 Human Review로 보내고, 모든 답변은 Evidence Graph와 정책문서 근거를 함께 표시합니다. 또한 golden dataset 기반 regression test를 운영합니다.

### Q. 개인정보는 안전한가?

A. 외부 모델 호출 전 마스킹하고, 원본 미디어와 파생 산출물을 분리 저장하며, 모든 조회와 모델 호출을 audit log로 남깁니다.

