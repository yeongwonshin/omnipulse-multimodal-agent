# Quickstart

## Prerequisites

Install:

- Docker Desktop or Docker Engine with Docker Compose
- Git
- Python 3.11 or later for local backend commands and the smoke test
- Node.js 20 or later for local frontend development

## Start the Full Local Stack

From the repository root:

```bash
cp .env.example .env
docker compose up --build
```

The default `.env` uses mock providers and does not require external model credentials.

Available services:

| Service | Address |
| --- | --- |
| API documentation | `http://localhost:8080/docs` |
| API health check | `http://localhost:8080/health` |
| Operations dashboard | `http://localhost:5173` |
| PostgreSQL | `localhost:5432` |
| Redis | `localhost:6379` |
| MinIO API | `http://localhost:9000` |
| MinIO console | `http://localhost:9001` |

Stop the stack with:

```bash
docker compose down
```

## Create a Text Case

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

You can also use the example payload:

```bash
curl -X POST http://localhost:8080/v1/intake/text \
  -H "Content-Type: application/json" \
  -d @sample_data/request_text_case.json
```

## Create a Case with a File

```bash
curl -X POST http://localhost:8080/v1/intake/files \
  -F tenant_id=demo-public-agency \
  -F source=field-portal \
  -F title="Intersection Safety Report" \
  -F text="Review the attached evidence and assign the appropriate response team." \
  -F files=@sample_data/sample_transcript.txt
```

## List and Inspect Cases

```bash
curl http://localhost:8080/v1/cases
```

After creating a case, copy its `id` and run:

```bash
CASE_ID="replace-with-case-id"
curl "http://localhost:8080/v1/cases/$CASE_ID"
```

## Approve and Close a Workflow

```bash
CASE_ID="replace-with-case-id"

curl -X POST "http://localhost:8080/v1/workflows/$CASE_ID/approve" \
  -H "Content-Type: application/json" \
  -d '{
    "approved_by": "reviewer@example.com",
    "note": "Evidence and response plan reviewed."
  }'

curl -X POST "http://localhost:8080/v1/workflows/$CASE_ID/close" \
  -H "Content-Type: application/json" \
  -d '{
    "closed_by": "operator@example.com",
    "note": "The response was completed."
  }'
```

## Run the Smoke Test

Start the API first, then run:

```bash
python scripts/smoke_test.py
```

The script checks `/health`, creates a text case, and confirms that the case appears in the case list.

## Run Backend Tests

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest -q
```

On Windows PowerShell, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

## Run the Backend Locally

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload --port 8080
```

The backend still requires any supporting services used by the selected providers or repositories. The default reference path uses mock providers and an in-memory case repository.

## Run the Frontend Locally

```bash
cd frontend
npm install
npm run dev
```

The frontend expects the API at `http://localhost:8080` unless `VITE_API_BASE_URL` is changed.

## Makefile Shortcuts

```bash
make up
make down
make logs
make test
make smoke
```

## Configuration

Important `.env` values include:

| Variable | Purpose |
| --- | --- |
| `LLM_PROVIDER` | LLM provider mode; defaults to `mock` |
| `ASR_PROVIDER` | Speech provider mode; defaults to `mock` |
| `VISION_PROVIDER` | Vision provider mode; defaults to `mock` |
| `VECTOR_PROVIDER` | Vector-search mode; defaults to `memory` |
| `DATABASE_URL` | PostgreSQL connection string |
| `REDIS_URL` | Redis connection string |
| `S3_ENDPOINT` | Object-storage endpoint |
| `PII_MASKING_ENABLED` | Enables supported text masking |
| `HUMAN_REVIEW_THRESHOLD` | Review decision threshold |
| `MAX_UPLOAD_MB` | Maximum configured upload size |

The current reference implementation does not dynamically activate every production provider only by changing these values. Production integrations must be connected through the provider and repository interfaces.

## Troubleshooting

### The API container does not become healthy

```bash
docker compose logs api
curl http://localhost:8080/health
```

### The dashboard cannot reach the API

Confirm that the API is available at `http://localhost:8080` and that the frontend uses the correct `VITE_API_BASE_URL`.

### Cases disappear after an API restart

This is expected in the current reference implementation because cases are stored in memory. Replace `InMemoryCaseRepository` with the PostgreSQL repository for persistence.

### A file is accepted but no real media analysis occurs

The default ASR and vision providers are mocks. Connect approved production providers through `backend/app/providers/`.

### Docker ports are already in use

Stop the conflicting process or change the host-side port mapping in `docker-compose.yml`.

## Next Steps

- Read [Technical Reference](TECHNICAL_REFERENCE.md) for architecture, schemas, and APIs.
- Read [Operations and Security](OPERATIONS_AND_SECURITY.md) before any production deployment.
- Use [Evaluation and Demo](EVALUATION_AND_DEMO.md) to prepare regression tests and demonstrations.
