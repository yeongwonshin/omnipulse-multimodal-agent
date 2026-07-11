<div align="center">

# OmniPulse Multimodal Agent

**Evidence-backed multimodal case intelligence for operational workflows**

[Quickstart](docs/QUICKSTART.md) · [Product & Business](docs/PRODUCT_AND_BUSINESS.md) · [Technical Reference](docs/TECHNICAL_REFERENCE.md) · [Operations & Security](docs/OPERATIONS_AND_SECURITY.md) · [Evaluation & Demo](docs/EVALUATION_AND_DEMO.md)

</div>

---

## Overview

OmniPulse turns text, documents, images, audio, and video into a single operational case. It combines multimodal evidence, risk assessment, policy grounding, response drafting, human review, and workflow controls so teams can move from intake to accountable resolution without losing source context.

The repository is designed as a product-grade foundation rather than a single-model demo. It includes a FastAPI backend, React operations dashboard, worker skeleton, provider interfaces, Docker Compose environment, Kubernetes examples, evaluation assets, and security-oriented workflow controls.

## Why OmniPulse

Most assistants stop after generating an answer. OmniPulse is designed to support a complete case lifecycle.

| Typical chatbot or prototype | OmniPulse |
| --- | --- |
| Primarily text input | Text, documents, images, audio, and video |
| One model call | Modular ingestion, evidence, policy, planning, and workflow stages |
| Free-form response | Case summary, risk level, evidence, actions, owners, and response draft |
| Limited traceability | Source-linked evidence and chronological audit events |
| Manual follow-up | Review gates, workflow approval, routing, and closure controls |
| Demo-only architecture | Replaceable providers and production deployment guidance |

## Core Capabilities

- Multimodal case intake through JSON and multipart APIs
- PII-aware text inspection before downstream processing
- Evidence extraction with modality, confidence, source span, and timeline fields
- Cross-modal evidence fusion into a single case context
- Risk classification using `LOW`, `MEDIUM`, `HIGH`, and `CRITICAL` levels
- Knowledge grounding through a replaceable vector-store interface
- Recommended actions, workflow steps, ownership, and priority
- Human approval for sensitive or high-risk cases
- Case reanalysis, workflow approval, closure, and audit history
- Provider interfaces for ASR, vision, LLM, vector search, and storage

## Primary Use Cases

| Use Case | Example Outcome |
| --- | --- |
| Public-service requests | Classify a complaint, identify risk, route the case, and draft a response |
| Customer support | Combine call notes and product evidence to recommend repair, refund, or escalation |
| Field safety | Review inspection media and voice notes to prioritize hazards and urgent actions |
| Claims and compliance | Preserve evidence, policy context, reviewer decisions, and audit history |
| Meetings and operational records | Produce summaries, action items, and evidence-linked timelines |

## Decision Flow

```text
Multimodal intake
  -> PII inspection and artifact registration
  -> ASR, vision, or document extraction
  -> evidence construction and cross-modal fusion
  -> knowledge retrieval and risk scoring
  -> agent plan and response draft
  -> policy guard and human-review decision
  -> workflow approval, execution, and closure
  -> audit trail
```

## Repository Structure

```text
omnipulse-multimodal-agent/
├── backend/                 # FastAPI service, schemas, providers, and orchestration
├── frontend/                # React operations dashboard
├── worker/                  # Background-worker skeleton
├── docs/                    # Consolidated product and engineering documentation
├── infra/                   # Kubernetes and Terraform examples
├── scripts/                 # Smoke-test utilities
├── sample_data/             # Example requests, evaluation cases, and knowledge content
├── docker-compose.yml       # Local multi-service environment
└── .env.example             # Local configuration template
```

## Quick Start

```bash
cp .env.example .env
docker compose up --build
```

Open the following services after startup:

- API documentation: `http://localhost:8080/docs`
- Operations dashboard: `http://localhost:5173`
- MinIO console: `http://localhost:9001`

The default configuration uses mock model providers, so the end-to-end flow can run without external model credentials. See the [Quickstart Guide](docs/QUICKSTART.md) for local development, API examples, tests, and troubleshooting.

## Example API Request

```bash
curl -X POST http://localhost:8080/v1/intake/text \
  -H "Content-Type: application/json" \
  -d '{
    "tenant_id": "demo-public-agency",
    "source": "citizen-portal",
    "title": "Road Damage Report",
    "text": "The road surface is damaged near a busy intersection and may endanger pedestrians and vehicles."
  }'
```

A case response can include:

- `case_summary`
- `risk_level`
- `confidence`
- `evidence`
- `recommended_actions`
- `workflow_steps`
- `answer_draft`
- `policy_notes`
- `audit_trail`

## Current Implementation Scope

The repository provides a runnable local reference implementation. The current API uses mock ASR, vision, and LLM providers by default, an in-memory case repository, and local file storage for uploaded artifacts. PostgreSQL, Redis, and MinIO are included in Docker Compose as integration foundations, while the documentation identifies the changes required for a production deployment.

## Documentation

| Document | Description |
| --- | --- |
| [Quickstart](docs/QUICKSTART.md) | Setup, service startup, API examples, local development, tests, and troubleshooting |
| [Product & Business Guide](docs/PRODUCT_AND_BUSINESS.md) | Product positioning, customers, use cases, differentiation, commercialization, KPIs, and roadmap |
| [Technical Reference](docs/TECHNICAL_REFERENCE.md) | Architecture, processing stages, data model, API contract, providers, and production evolution |
| [Operations & Security Guide](docs/OPERATIONS_AND_SECURITY.md) | Deployment, observability, privacy, authorization, incident response, backup, and rollback |
| [Evaluation & Demo Guide](docs/EVALUATION_AND_DEMO.md) | Offline and online metrics, red-team cases, golden datasets, demo flow, and common questions |

## Development Commands

```bash
make up       # Start the local stack
make down     # Stop the local stack
make logs     # Follow API, worker, and web logs
make test     # Run backend tests
make smoke    # Run the API smoke test
```

## License

See [LICENSE](LICENSE).
