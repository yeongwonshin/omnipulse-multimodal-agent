# API Contract

## POST /v1/intake/text

Creates a text-based case and immediately returns the analysis result.

```json
{
  "tenant_id": "demo-public-agency",
  "source": "citizen-portal",
  "title": "Road Damage Report",
  "text": "The road is damaged and poses a safety risk."
}
```

## POST /v1/intake/files

Uploads text together with one or more files.

Multipart fields:

- `tenant_id`
- `source`
- `title`
- `text`
- `files[]`

## GET /v1/cases

Returns a list of cases.

Query parameters:

- `tenant_id`
- `risk_level`
- `status`

## GET /v1/cases/{case_id}

Returns the details and Evidence Graph for a specific case.

## POST /v1/agents/{case_id}/run

Reruns the Agent Orchestrator for a case.

## POST /v1/workflows/{case_id}/approve

Approves the recommended workflow after human review.
