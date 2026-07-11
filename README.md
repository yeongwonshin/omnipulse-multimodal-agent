# OmniPulse

**OmniPulse turns text, documents, audio, images, and video into one evidence-backed operational case.** It helps teams understand what happened, assess risk, decide what to do next, and move each case through a clear review workflow from a single dashboard.

Whether you are handling a customer issue, public-service request, safety report, facility incident, or internal investigation, OmniPulse keeps the original evidence, the decision rationale, and the next actions connected.

## What OmniPulse gives you

- **One case for every input** — Combine written descriptions, transcripts, documents, images, audio, and video without losing context.
- **Evidence-backed decisions** — Review extracted claims, source references, confidence levels, and cross-modal signals behind each assessment.
- **Automatic risk prioritization** — Classify cases as Low, Medium, High, or Critical so urgent work reaches the right people first.
- **Actionable recommendations** — Receive prioritized next steps, responsible teams, review controls, and workflow deadlines.
- **Human approval where it matters** — Route sensitive or high-risk decisions to a controlled approval queue before action.
- **Ready-to-use response drafts** — Start with a clear acknowledgement or customer-facing response based on the case evidence.
- **Built-in privacy protection** — Mask common personal identifiers before downstream analysis and record policy notes for reviewers.
- **Complete traceability** — Keep case events, workflow approvals, file metadata, evidence, and decision history together.

## The OmniPulse workflow

1. **Create a case**
   Enter a title and description, then add any supporting documents, images, audio, or video.

2. **Analyze the evidence**
   OmniPulse consolidates the inputs, identifies relevant signals, checks policy context, and calculates risk.

3. **Review the decision**
   Inspect the summary, confidence score, evidence, recommended actions, response draft, and workflow plan.

4. **Take action**
   Reanalyze updated evidence, approve controlled workflows, export the complete case report, or close the case.

## Dashboard capabilities

The operations dashboard includes:

- Drag-and-drop multimodal file intake
- Case search and risk filtering
- Selectable case history
- Live workload and risk indicators
- Detailed evidence and confidence views
- Recommended-action ownership and priority
- Workflow status and due-time tracking
- Human approval and case closure controls
- Response-copy and case-report export
- Policy notes, artifacts, and audit history
- Responsive layouts for desktop and mobile use

## Supported inputs

| Input | How OmniPulse uses it |
|---|---|
| Text | Summarizes the request, identifies risk language, and protects personal data |
| Documents | Extracts readable content and adds it to the case evidence |
| Images | Produces visual observations and relevant object or scene signals |
| Audio | Adds transcript evidence and time-based speech observations |
| Video | Adds visual evidence and case-relevant scene observations |
| Mixed evidence | Cross-checks signals and consolidates them into one decision record |

## Case results

Every analyzed case can include:

- A concise decision summary
- Risk level and confidence score
- Human-review requirement
- Evidence claims with modality and source context
- Prioritized recommended actions
- Assigned teams and automation eligibility
- A step-by-step workflow with deadlines
- A ready-to-use response draft
- Policy grounding notes
- Artifact metadata and integrity hashes
- A chronological audit trail

## Start OmniPulse

### Requirements

- Docker
- Docker Compose

### Launch the application

```bash
cp .env.example .env
docker compose up --build
```

Open the services:

- **OmniPulse dashboard:** `http://localhost:5173`
- **API documentation:** `http://localhost:8080/docs`
- **Object storage console:** `http://localhost:9001`

The included local processing profile runs the complete intake, risk, evidence, policy, and workflow experience without external credentials. Provider settings in `.env` can be used to align the deployment with your organization’s model and infrastructure choices.

## Create a case through the API

### Text case

```bash
curl -X POST http://localhost:8080/v1/intake/text \
  -H "Content-Type: application/json" \
  -d '{
    "tenant_id": "demo-public-agency",
    "source": "service-portal",
    "title": "Road damage and pedestrian safety report",
    "text": "A damaged section of road near a busy intersection may endanger pedestrians and vehicles."
  }'
```

### Case with files

```bash
curl -X POST http://localhost:8080/v1/intake/files \
  -F tenant_id=demo-public-agency \
  -F source=service-portal \
  -F title="Road damage and pedestrian safety report" \
  -F text="Review the attached evidence and coordinate the appropriate response." \
  -F files=@sample_data/sample_transcript.txt
```

## Review and complete a case through the API

```bash
# Reanalyze a case
curl -X POST http://localhost:8080/v1/agents/CASE_ID/run

# Approve its controlled workflow
curl -X POST http://localhost:8080/v1/workflows/CASE_ID/approve \
  -H "Content-Type: application/json" \
  -d '{"approved_by":"Operations reviewer","note":"Evidence reviewed and approved."}'

# Close the case
curl -X POST http://localhost:8080/v1/workflows/CASE_ID/close \
  -H "Content-Type: application/json" \
  -d '{"closed_by":"Operations reviewer","note":"Response completed and case resolved."}'
```

## Privacy and decision control

OmniPulse masks supported personal identifiers before downstream processing, records policy-related findings, and requires human review when risk or sensitivity thresholds are reached. High-impact actions remain visible and reviewable, while the audit trail records approvals and case completion events.

## Where OmniPulse fits

- Public-service requests and field-response coordination
- Customer support and contact-center case resolution
- Workplace safety and facility incident management
- Insurance, claims, and evidence review
- Quality assurance and compliance investigations
- Meeting, interview, and operational record analysis

## License

See [LICENSE](LICENSE) for licensing terms.
