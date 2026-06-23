# Data Model

## Core Entities

### Tenant

- `id`
- `name`
- `plan`
- `retention_policy_days`
- `model_policy`

### Case

- `id`
- `tenant_id`
- `title`
- `source`
- `status`
- `risk_level`
- `created_at`
- `updated_at`

### Artifact

- `id`
- `case_id`
- `artifact_type`: text/audio/video/image/document
- `storage_uri`
- `sha256`
- `metadata`

### Evidence

- `id`
- `case_id`
- `artifact_id`
- `modality`
- `claim`
- `confidence`
- `time_start_ms`
- `time_end_ms`
- `source_span`

### AgentPlan

- `id`
- `case_id`
- `summary`
- `recommended_actions`
- `workflow_steps`
- `requires_human_review`
- `model_version`

### AuditLog

- `id`
- `tenant_id`
- `actor`
- `event_type`
- `payload`
- `created_at`

