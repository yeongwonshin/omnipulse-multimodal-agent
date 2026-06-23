# Deployment Runbook

## 운영 환경 권장 구성

- API: Kubernetes HPA, CPU 기반 autoscaling
- Worker: queue length 기반 autoscaling
- GPU Worker: ASR/VLM 전용 node pool
- DB: managed PostgreSQL with PITR
- Object Storage: S3 compatible bucket with lifecycle policy
- Secrets: Vault, AWS Secrets Manager, GCP Secret Manager 중 하나
- Observability: OpenTelemetry, Prometheus, Grafana, Loki

## 배포 전 체크리스트

1. `.env`의 `JWT_SECRET` 교체
2. MinIO 대신 cloud object storage 연결
3. `InMemoryCaseRepository`를 Postgres repository로 교체
4. Vector store를 pgvector/Milvus/Weaviate/Pinecone 중 하나로 교체
5. 모델 provider 키를 secret으로 주입
6. CORS origin을 실제 도메인으로 제한
7. 감사 로그 보관 정책 설정
8. 백업/복구 테스트 수행

## 장애 대응

| 증상 | 우선 확인 |
|---|---|
| 분석 지연 | Worker queue length, GPU worker 상태 |
| 업로드 실패 | object storage permission, upload size limit |
| 답변 품질 하락 | knowledge base index version, provider outage |
| 비용 급증 | model routing policy, video length distribution |
| 개인정보 노출 | PII masking logs, policy guard version |

## Rollback

- API image tag를 이전 stable 버전으로 되돌림
- Prompt/Policy version은 DB에서 active flag를 이전 버전으로 전환
- Knowledge index는 immutable version 방식으로 보관 후 alias만 이동

