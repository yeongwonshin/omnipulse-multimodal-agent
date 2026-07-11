# Deployment Runbook

## Recommended Production Environment

- API: Kubernetes HPA with CPU-based autoscaling.
- Workers: autoscaling based on queue length.
- GPU workers: dedicated node pools for ASR and VLM workloads.
- Database: managed PostgreSQL with point-in-time recovery (PITR).
- Object storage: an S3-compatible bucket with lifecycle policies.
- Secrets: Vault, AWS Secrets Manager, GCP Secret Manager, or an equivalent service.
- Observability: OpenTelemetry, Prometheus, Grafana, and Loki.

## Pre-Deployment Checklist

1. Replace `JWT_SECRET` in `.env`.
2. Connect cloud object storage instead of MinIO.
3. Replace `InMemoryCaseRepository` with a PostgreSQL repository.
4. Replace the vector store with pgvector, Milvus, Weaviate, or Pinecone.
5. Inject model-provider credentials through a secrets manager.
6. Restrict CORS origins to the production domains.
7. Configure the audit-log retention policy.
8. Test backup and recovery procedures.

## Incident Response

| Symptom | Check First |
|---|---|
| Analysis delays | Worker queue length and GPU-worker health |
| Upload failures | Object-storage permissions and upload-size limits |
| Lower response quality | Knowledge-base index version and provider availability |
| Unexpected cost increase | Model-routing policy and video-length distribution |
| Personal information exposure | PII-masking logs and Policy Guard version |

## Rollback

- Roll the API image tag back to the previous stable version.
- Restore the previous Prompt/Policy version by changing its active flag in the database.
- Keep knowledge indexes immutable and move only the active alias to the previous version.
