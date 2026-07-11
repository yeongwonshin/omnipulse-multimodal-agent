# Operations and Security Guide

## Purpose

This guide consolidates production deployment, privacy, authorization, observability, incident response, backup, and rollback requirements. The repository is a local reference implementation; the controls below describe the minimum work required before production use.

## Recommended Production Environment

| Component | Recommendation |
| --- | --- |
| API | Stateless replicas with health checks and horizontal autoscaling |
| Workers | Queue-based autoscaling with separate pools by workload type |
| GPU Workers | Dedicated node pools for ASR, video, and VLM processing |
| Database | Managed PostgreSQL with encryption and point-in-time recovery |
| Object Storage | S3-compatible storage with encryption, versioning, and lifecycle rules |
| Queue | Managed Redis, Redis Streams, Celery-compatible broker, or equivalent |
| Secrets | Vault or a managed cloud secrets service |
| Observability | OpenTelemetry, metrics, centralized logs, and alerting |
| Network | WAF, private subnets, restricted egress, and service-to-service controls |

## Pre-Deployment Checklist

### Application and Data

- Replace the in-memory case repository with PostgreSQL persistence.
- Replace local artifact storage with tenant-aware object storage.
- Replace mock providers with approved production providers.
- Add durable asynchronous processing and retry policies.
- Set upload limits and validate allowed MIME types.
- Define retention periods for original files, derived artifacts, and audit events.
- Test schema migration, backup, restore, and index-rebuild procedures.

### Configuration and Secrets

- Replace `JWT_SECRET` and remove default credentials.
- Store model, database, and object-storage credentials in a secrets manager.
- Restrict CORS to approved production origins.
- Separate development, staging, and production credentials.
- Disable public access to internal data services.
- Record configuration and policy versions with each case or model call.

### Identity and Authorization

- Integrate SSO through SAML or OIDC.
- Enforce tenant scope on every query, retrieval, file access, and workflow action.
- Apply least privilege to users, services, databases, and object-storage roles.
- Require strong authentication for supervisors and administrators.
- Review privileged access regularly.

## Privacy Principles

1. Store original media separately from derived analysis artifacts.
2. Inspect and mask supported PII before sending data to external models.
3. Apply tenant and role scope to every search, retrieval, and execution path.
4. Keep audit events append-only or tamper-evident.
5. Require human review for high-risk or policy-sensitive actions.
6. Minimize collected data and retain it only for a documented purpose.
7. Use approved providers and regions based on customer requirements.

## PII and Sensitive Media

Production controls should support:

- phone-number, email-address, and identity-number detection
- face and license-plate de-identification
- document redaction
- audio transcript redaction
- restricted access to original media
- configurable retention and legal holds
- deletion workflows across databases, object storage, caches, and indexes

Masking should be evaluated for recall and reviewed against domain-specific identifiers. A masking failure must be treated as a security event when external transmission is possible.

## Authorization Model

| Role | Typical Permissions |
| --- | --- |
| Viewer | View authorized cases and evidence |
| Analyst | Rerun analysis, add notes, and prepare recommendations |
| Supervisor | Approve, reject, or override controlled workflows |
| Admin | Manage users, tenants, policies, providers, and knowledge sources |

Production authorization should be enforced in backend services rather than only in the user interface.

## Audit Events

At minimum, record:

- `case.created`
- `media.uploaded`
- `text.masked`
- `model.called`
- `knowledge.retrieved`
- `agent.plan.generated`
- `workflow.approved`
- `workflow.rejected`
- `workflow.executed`
- `workflow.closed`
- `user.override`
- `artifact.deleted`
- `policy.version.changed`

Each event should include tenant, actor, timestamp, request or correlation ID, affected resource, and relevant version metadata. Avoid writing raw sensitive content into audit payloads.

## Observability and Alerts

Track the following operational signals:

- request volume, latency, and error rate
- queue age, queue length, retries, and dead-letter volume
- worker health and GPU utilization
- provider latency, errors, and fallback frequency
- model and infrastructure cost per case
- upload failures and rejected file types
- high-risk-case volume and missed-review conditions
- PII-masking failures
- database saturation and object-storage errors
- workflow approval and completion time

Recommended alerts include:

- API availability or latency SLO breach
- sustained queue backlog
- repeated provider failures
- unusual cost increase
- audit pipeline interruption
- database replication or backup failure
- confirmed or suspected sensitive-data exposure

## Incident Response

| Symptom | First Checks | Immediate Action |
| --- | --- | --- |
| Analysis delays | Queue age, worker health, provider latency | Pause noncritical workloads and scale workers |
| Upload failures | Object-storage permissions, size limits, MIME validation | Preserve request IDs and verify storage access |
| Lower response quality | Model version, prompt version, knowledge index, provider status | Route affected cases to review and roll back if needed |
| Unexpected cost increase | Model routing, media duration, retry loops | Apply provider caps and disable expensive routes |
| PII exposure | Masking logs, payload destinations, audit events | Stop affected outbound processing and begin security response |
| Incorrect authorization | Tenant filters, role mapping, cache behavior | Disable impacted access path and audit affected resources |

### Security Incident Sequence

1. Contain the affected route, provider, credential, or tenant.
2. Preserve logs, audit events, request IDs, and relevant versions.
3. Identify the data and customers affected.
4. Rotate credentials or keys when exposure is possible.
5. Notify the appropriate internal and external stakeholders.
6. Restore service through a reviewed configuration or version.
7. Document root cause, corrective actions, and follow-up tests.

## Backup and Recovery

- Enable PostgreSQL point-in-time recovery.
- Version critical object-storage buckets where appropriate.
- Back up prompts, policies, workflow templates, and knowledge-index metadata.
- Test full and partial restoration on a scheduled basis.
- Define recovery time and recovery point objectives per customer tier.
- Verify that restored systems preserve tenant boundaries and audit continuity.

## Rollback Strategy

- Roll API and worker images back to the previous stable tag.
- Revert the active prompt, policy, or model-route version.
- Keep knowledge indexes immutable and change only the active alias.
- Use backward-compatible database migrations whenever possible.
- Pause automated workflow execution when model or policy correctness is uncertain.
- Reprocess affected cases only after the rollback is validated.

## Release Gate

Before a production release:

1. Run unit, integration, smoke, and regression tests.
2. Evaluate the golden dataset and red-team scenarios.
3. Review dependency and container vulnerabilities.
4. Confirm secrets, network policies, and tenant filters.
5. Verify backup health and rollback instructions.
6. Confirm observability dashboards and alert routing.
7. Obtain security and operational approval for model or policy changes.

See [Evaluation and Demo](EVALUATION_AND_DEMO.md) for release metrics and red-team cases.
