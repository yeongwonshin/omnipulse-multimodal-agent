# Architecture

## 전체 구조

```mermaid
flowchart LR
    A[Web / API / Email / Call Center] --> B[Intake API]
    B --> C[Object Storage]
    B --> D[Analysis Queue]
    D --> E[Media Processor]
    E --> F[Evidence Graph]
    F --> G[Knowledge RAG]
    G --> H[Agent Orchestrator]
    H --> I[Policy Guard]
    I --> J[Workflow Engine]
    J --> K[Dashboard / Ticket / Alert]
    H --> L[Audit Log]
```

## 요청 처리 단계

1. **Ingestion**
   - 텍스트, 음성, 영상, 이미지, PDF/문서 파일 수집
   - 파일 해시, MIME type, 크기, 업로드 주체 기록
   - 원본 저장소와 처리용 파생 파일 분리

2. **Pre-processing**
   - 음성: ASR, speaker diarization, 감정/긴급 키워드
   - 영상: keyframe 추출, scene segmentation, object/event caption
   - 이미지/PDF: OCR, layout parsing, object detection
   - 텍스트: PII masking, language detection, intent extraction

3. **Multimodal Fusion**
   - 시간축 기준으로 음성/영상 evidence 정렬
   - 텍스트 민원/상담 메모와 교차검증
   - confidence와 source provenance 보존

4. **Knowledge Grounding**
   - 기관 정책, FAQ, 법령, 제품 매뉴얼, 과거 케이스 검색
   - 유사도, 최신성, 권한 scope 기반 re-ranking

5. **Agent Planning**
   - 케이스 유형 분류
   - 위험도 산정
   - 추가 확인 질문 생성
   - 담당자/부서 라우팅
   - 답변 초안/조치 계획 생성

6. **Policy Guard**
   - 개인정보 포함 여부
   - 민감정보 외부 전송 가능 여부
   - 자동 답변 가능/불가능 판단
   - Human Review 필요 여부

7. **Workflow Execution**
   - 티켓 생성
   - Slack/Teams/Email 알림
   - CRM/그룹웨어 업데이트
   - 승인 큐 등록

## 데이터 저장소

| 저장소 | 용도 |
|---|---|
| PostgreSQL | 케이스, 사용자, 감사로그, 워크플로 상태 |
| Object Storage | 원본 미디어, 파생 산출물, 리포트 |
| Redis | 비동기 큐, 단기 캐시, rate limit |
| Vector DB | 지식문서 임베딩, 과거 케이스 검색 |

## 확장 포인트

- `providers/asr.py`: Whisper, Deepgram, Naver Clova, Azure Speech 등으로 교체
- `providers/vision.py`: GPT-4o, Gemini, Claude Vision, Qwen2.5-VL, 자체 VLM 교체
- `providers/llm.py`: OpenAI, Azure OpenAI, Claude, local vLLM 교체
- `providers/vectorstore.py`: pgvector, Weaviate, Pinecone, Milvus 교체
- `services/workflow_engine.py`: Jira, Zendesk, ServiceNow, 그룹웨어 연동

## 권장 운영 구성

- API: stateless FastAPI replicas
- Worker: media type별 분리 queue
- GPU Worker: 영상/VLM/ASR 전용
- DB: managed PostgreSQL + PITR
- Object Storage: S3 compatible with lifecycle rule
- Observability: OpenTelemetry + Prometheus + Grafana
- Security: WAF, private subnet, KMS, Vault/Secrets Manager

