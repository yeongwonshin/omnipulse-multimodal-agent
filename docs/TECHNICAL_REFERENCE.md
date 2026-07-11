# Technical Reference

## Architecture Overview

```mermaid
flowchart LR
    A[Web / API / External Channel] --> B[Intake API]
    B --> C[Artifact Storage]
    B --> D[Text and Media Processing]
    D --> E[Evidence Construction]
    E --> F[Multimodal Fusion]
    F --> G[Knowledge Retrieval]
    G --> H[Risk Scoring and Agent Orchestration]
    H --> I[Policy Guard]
    I --> J[Workflow Controls]
    J --> K[Dashboard / Ticket / Alert]
    H --> L[Audit Trail]
```

## Current Runtime

The repository provides a runnable local reference implementation with the following behavior:

- FastAPI exposes case-intake, case-query, agent-rerun, approval, and closure endpoints.
- React provides the operations dashboard.
- Mock ASR, vision, and LLM providers allow local execution without external credentials.
- Cases are stored in an in-memory repository and are lost when the API restarts.
- Uploaded artifacts are written through the local storage provider.
- The worker container is a lightweight heartbeat skeleton and does not yet consume queued jobs.
- PostgreSQL, Redis, and MinIO are included in Docker Compose as production-integration foundations.

Production deployments should replace the in-memory and mock components described in [Production Evolution](#production-evolution).

## Processing Stages

### 1. Intake

The API accepts text-only or multipart cases. Each case records its tenant, source, title, status, timestamps, artifacts, agent plan, and audit events.

### 2. Policy Inspection

Text is inspected before downstream processing. The current policy guard can mask supported PII patterns and determine whether the resulting risk and policy context require human review.

### 3. Artifact Processing

- Text becomes a text artifact and text evidence.
- Audio is passed to the ASR provider.
- Images and video are passed to the vision provider.
- Documents are decoded for a local text preview when possible.
- Uploaded files record metadata such as content type, storage URI, SHA-256 hash, and size.

### 4. Evidence Construction and Fusion

Evidence records preserve:

- artifact association
- modality
- claim
- confidence
- source span
- optional start and end timestamps

The fusion service combines artifact-level observations into the context consumed by the orchestrator.

### 5. Knowledge Grounding

The orchestrator queries a replaceable vector-store interface using the case title and evidence. Retrieved knowledge becomes policy context and appears in `policy_notes`.

### 6. Risk and Agent Planning

The orchestrator combines evidence-based risk scoring with model-provider output. The resulting plan includes:

- case summary
- risk level
- confidence
- human-review requirement
- recommended actions
- workflow steps
- evidence
- response draft
- policy notes

### 7. Workflow Control

Cases can be rerun, approved, and closed. Approval and closure actions update workflow-step status and append audit events.

## Repository Components

| Path | Responsibility |
| --- | --- |
| `backend/app/api/routes/` | HTTP endpoints |
| `backend/app/schemas.py` | API and domain schemas |
| `backend/app/providers/` | ASR, vision, LLM, vector, and storage interfaces |
| `backend/app/services/` | Ingestion, evidence, fusion, risk, policy, orchestration, and workflow logic |
| `backend/app/db/` | Database model and session skeleton |
| `frontend/src/` | Operations dashboard |
| `worker/` | Background-worker skeleton |
| `infra/k8s/` | Kubernetes deployment examples |
| `scripts/smoke_test.py` | Basic end-to-end API verification |

## Data Model

### `CaseRecord`

| Field | Purpose |
| --- | --- |
| `id` | Unique case identifier |
| `tenant_id` | Tenant scope |
| `source` | Intake channel or source system |
| `title` | Human-readable case title |
| `status` | `RECEIVED`, `ANALYZING`, `AWAITING_REVIEW`, `READY`, or `CLOSED` |
| `created_at`, `updated_at` | Lifecycle timestamps |
| `artifacts` | Input and derived artifact records |
| `agent_plan` | Current analysis and workflow recommendation |
| `audit_trail` | Chronological operational events |

### `Artifact`

| Field | Purpose |
| --- | --- |
| `id` | Unique artifact identifier |
| `case_id` | Parent case |
| `artifact_type` | Text, document, image, audio, or video |
| `filename` | Original filename when available |
| `text_preview` | Masked or extracted preview |
| `metadata` | Content type, storage URI, hash, size, and policy notes |

### `Evidence`

| Field | Purpose |
| --- | --- |
| `artifact_id` | Source artifact |
| `modality` | Evidence modality |
| `claim` | Extracted observation or statement |
| `confidence` | Confidence from `0.0` to `1.0` |
| `source_span` | Source text or location hint |
| `time_start_ms`, `time_end_ms` | Optional media timeline bounds |

### `AgentPlan`

| Field | Purpose |
| --- | --- |
| `case_summary` | Consolidated case interpretation |
| `risk_level` | `LOW`, `MEDIUM`, `HIGH`, or `CRITICAL` |
| `confidence` | Combined plan confidence |
| `requires_human_review` | Review-gate decision |
| `recommended_actions` | Prioritized operational actions |
| `workflow_steps` | Owner, status, and due-time guidance |
| `evidence` | Evidence used by the plan |
| `answer_draft` | Proposed external or internal response |
| `policy_notes` | Retrieved knowledge and policy context |

## API Contract

Interactive OpenAPI documentation is available at `http://localhost:8080/docs` when the API is running.

### Health Check

```http
GET /health
```

Returns service version and configured provider modes.

### Create a Text Case

```http
POST /v1/intake/text
Content-Type: application/json
```

```json
{
  "tenant_id": "demo-public-agency",
  "source": "citizen-portal",
  "title": "Road Damage Report",
  "text": "The damaged road surface may endanger pedestrians and vehicles."
}
```

### Create a Case with Files

```http
POST /v1/intake/files
Content-Type: multipart/form-data
```

Multipart fields:

- `tenant_id` — required
- `source` — optional, defaults to `manual`
- `title` — required
- `text` — optional
- `files` — zero or more uploaded files

Example:

```bash
curl -X POST http://localhost:8080/v1/intake/files \
  -F tenant_id=demo-public-agency \
  -F source=field-portal \
  -F title="Intersection Safety Report" \
  -F text="Review the attached evidence and assign the appropriate response team." \
  -F files=@sample_data/sample_transcript.txt
```

### List Cases

```http
GET /v1/cases
```

Supported query parameters:

- `tenant_id`
- `search`
- `status`
- `risk_level`

### Get a Case

```http
GET /v1/cases/{case_id}
```

Returns the complete case, artifacts, plan, evidence, and audit trail.

### Rerun the Agent

```http
POST /v1/agents/{case_id}/run
```

Rebuilds the plan using the evidence currently attached to the case.

### Approve a Workflow

```http
POST /v1/workflows/{case_id}/approve
Content-Type: application/json
```

```json
{
  "approved_by": "reviewer@example.com",
  "note": "Evidence and response plan reviewed."
}
```

### Close a Workflow

```http
POST /v1/workflows/{case_id}/close
Content-Type: application/json
```

```json
{
  "closed_by": "operator@example.com",
  "note": "The response was completed and the case can be closed."
}
```

## Provider Extension Points

| Interface | Current Default | Production Options |
| --- | --- | --- |
| ASR | Mock provider | Whisper, Azure Speech, Deepgram, or another ASR service |
| Vision | Mock provider | A managed multimodal model or internal VLM |
| LLM | Mock provider | Managed API, Azure-hosted model, or local inference service |
| Vector Search | In-memory store | pgvector, Milvus, Weaviate, Pinecone, or equivalent |
| Artifact Storage | Local storage | S3-compatible object storage |
| Case Repository | In-memory repository | PostgreSQL-backed repository |

Provider selection should be implemented through configuration and dependency injection so model changes do not alter the case workflow or API contract.

## Production Evolution

A production implementation should add:

1. PostgreSQL persistence for cases, artifacts, workflow state, and audit events.
2. S3-compatible object storage with tenant-aware access control and lifecycle policies.
3. Redis Streams, Celery, or another durable queue for media processing.
4. Dedicated worker pools for ASR, OCR, video, and VLM tasks.
5. A production vector store with tenant and authorization filtering.
6. Idempotency keys and retry policies for intake and external tool calls.
7. Versioned prompts, policies, model routes, and knowledge indexes.
8. OpenTelemetry tracing, metrics, structured logs, and cost attribution.
9. Authentication, SSO, RBAC, and tenant-scoped authorization checks.
10. Regression evaluation before every model, prompt, or policy release.

## Recommended Production Topology

- Stateless FastAPI replicas behind a load balancer
- Separate CPU and GPU worker pools
- Managed PostgreSQL with point-in-time recovery
- S3-compatible object storage with encryption and lifecycle rules
- Redis or a managed queue with dead-letter handling
- Vector search with tenant-scoped filters
- OpenTelemetry, Prometheus, Grafana, and centralized logs
- WAF, private networking, KMS, and managed secrets

See [Operations and Security](OPERATIONS_AND_SECURITY.md) for deployment and control requirements.
