# Architecture

## System Overview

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

## Request Processing Stages

1. **Ingestion**
   - Collect text, audio, video, images, PDFs, and document files.
   - Record file hashes, MIME types, sizes, and upload principals.
   - Separate original storage from derived files used for processing.

2. **Pre-processing**
   - Audio: ASR, speaker diarization, sentiment, and urgency keywords.
   - Video: keyframe extraction, scene segmentation, and object/event captioning.
   - Images/PDFs: OCR, layout parsing, and object detection.
   - Text: PII masking, language detection, and intent extraction.

3. **Multimodal Fusion**
   - Align audio and video evidence along a shared timeline.
   - Cross-check evidence against complaint text and support notes.
   - Preserve confidence scores and source provenance.

4. **Knowledge Grounding**
   - Search organizational policies, FAQs, regulations, product manuals, and historical cases.
   - Re-rank results by similarity, recency, and authorization scope.

5. **Agent Planning**
   - Classify the case type.
   - Assess the risk level.
   - Generate follow-up questions when more information is required.
   - Route the case to the appropriate owner or department.
   - Generate a response draft and an action plan.

6. **Policy Guard**
   - Detect personal or sensitive information.
   - Determine whether sensitive data may be sent to external services.
   - Decide whether an automated response is permitted.
   - Determine whether human review is required.

7. **Workflow Execution**
   - Create tickets.
   - Send Slack, Teams, or email notifications.
   - Update CRM and groupware systems.
   - Add the workflow to an approval queue.

## Data Stores

| Store | Purpose |
|---|---|
| PostgreSQL | Cases, users, audit logs, and workflow state |
| Object Storage | Original media, derived artifacts, and reports |
| Redis | Asynchronous queues, short-term caching, and rate limiting |
| Vector DB | Knowledge-document embeddings and historical case retrieval |

## Extension Points

- `providers/asr.py`: replace with Whisper, Deepgram, Naver Clova, Azure Speech, or another ASR provider.
- `providers/vision.py`: replace with GPT-4o, Gemini, Claude Vision, Qwen2.5-VL, or an internal VLM.
- `providers/llm.py`: replace with OpenAI, Azure OpenAI, Claude, or local vLLM.
- `providers/vectorstore.py`: replace with pgvector, Weaviate, Pinecone, or Milvus.
- `services/workflow_engine.py`: integrate Jira, Zendesk, ServiceNow, or enterprise groupware.

## Recommended Production Topology

- API: stateless FastAPI replicas.
- Workers: separate queues by media type.
- GPU workers: dedicated to video, VLM, and ASR workloads.
- Database: managed PostgreSQL with point-in-time recovery (PITR).
- Object storage: S3-compatible storage with lifecycle policies.
- Observability: OpenTelemetry, Prometheus, and Grafana.
- Security: WAF, private subnets, KMS, and Vault or a managed secrets service.
