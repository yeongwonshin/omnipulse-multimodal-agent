# Security and Compliance

## Privacy Principles

1. Store original media separately from analysis artifacts.
2. Mask personally identifiable information (PII) before sending data to external models.
3. Apply `tenant_id` and role scope to every search, retrieval, and execution path.
4. Record audit logs in append-only form.
5. Require human review for high-risk automated actions.

## PII Handling

- Detect patterns such as phone numbers, email addresses, and national identification numbers.
- Support integrations for de-identifying faces, vehicle license plates, and personal information in documents.
- Limit retention of sensitive original files through object-storage lifecycle policies.

## Authorization Model

| Role | Permissions |
|---|---|
| Viewer | View cases |
| Analyst | Rerun analysis and add comments |
| Supervisor | Approve or reject workflows |
| Admin | Manage policies, knowledge bases, and users |

## Audit-Log Events

- `case.created`
- `media.uploaded`
- `model.called`
- `pii.masked`
- `agent.plan.generated`
- `workflow.approved`
- `workflow.executed`
- `user.override`

## Pre-Production Checklist

- Integrate SSO and SAML.
- Configure a data-retention period for each customer.
- Review data-use terms for every model provider.
- Complete a privacy impact assessment.
- Prepare an incident-response runbook.
- Conduct a backup and recovery rehearsal.
- Separate administrative privileges.
