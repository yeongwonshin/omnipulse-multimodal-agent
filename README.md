# OmniPulse Multimodal Agent

**OmniPulse**는 영상·음성·텍스트를 함께 받아 하나의 업무 케이스로 이해하고, 근거 기반 답변·리스크 판단·업무 라우팅·자동 실행까지 수행하는 **상용 서비스형 멀티모달 Agent 플랫폼**입니다.

단순 MVP가 아니라 아래 요소를 처음부터 포함한 전문 시스템 디렉토리입니다.

- 영상/이미지/음성/문서/텍스트 통합 인입
- ASR, OCR, Vision Captioning, Scene/Event Detection, Text Understanding 모듈화
- 멀티모달 Evidence Graph 생성
- RAG 기반 지식검색 및 정책/매뉴얼 근거 연결
- Agent Orchestrator가 상황 판단 후 액션 플랜 생성
- 워크플로 자동화: 티켓 생성, 담당자 라우팅, 답변 초안, 긴급 알림
- 감사 로그, 개인정보 마스킹, 권한/테넌트 분리 설계
- FastAPI 백엔드, React 대시보드, Worker, Docker Compose, K8s 배포 뼈대

## 서비스 포지셔닝

OmniPulse는 다음 시장에 바로 적용할 수 있습니다.

1. **공공기관 민원/현장 대응 Agent**  
   시민이 보낸 영상, 녹취, 민원 텍스트를 통합 분석해 민원 유형, 위험도, 담당 부서, 답변 초안을 자동 생성합니다.

2. **기업 고객지원/콜센터 Agent**  
   통화 녹취, 상담 메모, 제품 사진/영상, 채팅 로그를 한 케이스로 묶어 원인과 다음 조치를 추천합니다.

3. **현장 안전/시설 점검 Agent**  
   CCTV/점검 영상, 작업자 음성, 점검 보고서를 결합해 위험 신호와 조치 우선순위를 산출합니다.

4. **교육/회의/콘텐츠 분석 Agent**  
   강의 영상, 회의 녹취, 채팅, 문서를 요약하고 액션아이템과 근거 타임라인을 만듭니다.

## 핵심 차별점

| 구분 | 일반 챗봇/MVP | OmniPulse 전문 서비스 |
|---|---|---|
| 입력 | 텍스트 중심 | 영상·음성·텍스트·파일 통합 |
| 처리 | 단일 LLM 호출 | ASR/OCR/Vision/RAG/Policy/Workflow 파이프라인 |
| 결과 | 답변 생성 | 케이스 판단, 근거, 액션, 담당자 라우팅 |
| 신뢰성 | 근거 불명확 | Evidence Graph, 감사 로그, 정책 체크 |
| 상용화 | 데모 수준 | 멀티테넌트, 권한, 배포, 모니터링 설계 |

## 디렉토리 구조

```text
omnipulse_multimodal_agent/
├── backend/                 # FastAPI API 서버
├── worker/                  # 비동기 분석/워크플로 Worker
├── frontend/                # React 운영 대시보드
├── docs/                    # 제품/아키텍처/보안/상용화 문서
├── infra/                   # K8s/운영 배포 예시
├── scripts/                 # 데모 데이터, 스모크 테스트
├── sample_data/             # 샘플 케이스/지식문서
├── docker-compose.yml       # 로컬 통합 실행
└── .env.example             # 환경변수 템플릿
```

## 빠른 실행

```bash
cp .env.example .env
docker compose up --build
```

실행 후:

- API: http://localhost:8080/docs
- Dashboard: http://localhost:5173
- MinIO Console: http://localhost:9001

로컬에서 외부 모델 키 없이도 `mock provider`로 전체 파이프라인 흐름을 확인할 수 있습니다. 실제 상용 환경에서는 `OPENAI`, `Azure`, `Whisper`, `Gemini`, `Claude`, `Vertex AI`, 자체 VLM/ASR 등으로 provider만 교체하면 됩니다.

## 대표 API

```bash
curl -X POST http://localhost:8080/v1/intake/text \
  -H "Content-Type: application/json" \
  -d '{
    "tenant_id":"demo-public-agency",
    "source":"citizen-portal",
    "title":"도로 파손 민원",
    "text":"차량 통행이 많은 사거리 근처 도로가 파손되어 위험합니다. 첨부 영상에 위치와 상황이 나옵니다."
  }'
```

## 산출물 예시

OmniPulse는 케이스마다 다음을 생성합니다.

- `case_summary`: 영상/음성/텍스트 통합 요약
- `risk_level`: LOW/MEDIUM/HIGH/CRITICAL
- `evidence_graph`: 어떤 입력에서 어떤 근거를 추출했는지
- `recommended_actions`: 즉시 조치, 담당자 배정, 답변 초안
- `workflow_plan`: 실행 가능한 업무 단계
- `audit_trail`: 모델 호출, 정책검사, 사용자 액션 기록

## 실제 제품화 시 추가하면 좋은 것

- 기관/기업별 정책 문서 업로드 및 자동 인덱싱
- SSO/SAML, RBAC, 감사 로그 장기보관
- 음성/영상 개인정보 자동 비식별화
- 상담 시스템, Jira, Slack, Notion, 그룹웨어, 콜센터 CTI 연동
- 모델 비용 최적화를 위한 routing policy
- Human-in-the-loop 검수 큐


## 문서

| 문서 | 설명 |
|---|---|
| [Product Specification](docs/PRODUCT_SPEC.md) | 제품 개요, 핵심 고객, 사용자 시나리오, 모듈, 수익 모델, KPI |
| [Architecture](docs/ARCHITECTURE.md) | 요청 처리 단계, 저장소, 확장 포인트, 권장 운영 구성 |
| [API Contract](docs/API_CONTRACT.md) | 텍스트·파일 인입, 케이스 조회, Agent 실행, 워크플로 승인 API |
| [Data Model](docs/DATA_MODEL.md) | Tenant, Case, Artifact, Evidence, AgentPlan, AuditLog 엔터티 |
| [Security and Compliance](docs/SECURITY_AND_COMPLIANCE.md) | 개인정보 보호, 권한 모델, 감사 로그, 상용 도입 체크리스트 |
| [Evaluation Plan](docs/EVALUATION_PLAN.md) | 오프라인·온라인 평가, 레드팀 시나리오, Golden Dataset 형식 |
| [Deployment Runbook](docs/DEPLOYMENT_RUNBOOK.md) | 운영 환경, 배포 전 점검, 장애 대응, 롤백 절차 |
| [Commercialization Strategy](docs/COMMERCIALIZATION.md) | 진입 시장, PoC 패키지, 가격, 매출 확장, 경쟁 우위 |
| [Demo Script](docs/DEMO_SCRIPT.md) | 1분 피치, 데모 순서, 주요 질의응답 |
| [Roadmap](docs/ROADMAP.md) | 프로토타입부터 Agent Marketplace까지의 단계별 계획 |
