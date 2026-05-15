# Production Hardening

## Security

- Use managed secrets, not inline Kubernetes secrets.
- Enforce HTTPS through ingress or cloud load balancer.
- Configure JWT issuer/audience and rotate signing keys.
- Add per-service authorization checks for every protected endpoint.
- Restrict MinIO/S3 bucket policies and use signed URLs.
- Add antivirus scanning for uploaded files.
- Store audit logs in append-only storage.

## Reliability

- Add readiness and liveness probes for every deployment.
- Use managed PostgreSQL with backups and PITR.
- Configure Kafka topic retention and dead-letter topics.
- Add idempotency keys for upload and report generation workflows.
- Add object lifecycle policies for scan artifacts.

## Observability

- Export Micrometer metrics from all Spring services.
- Add FastAPI Prometheus instrumentation.
- Centralize JSON logs through Loki, OpenSearch, or an ELK stack.
- Alert on p95 latency, 5xx rate, Kafka consumer lag, prediction failures, and disk pressure.

## AI Governance

- Version every model and prediction.
- Persist preprocessing metadata.
- Add model drift monitoring and retrospective evaluation.
- Keep clinical disclaimer visible in signed reports.
- Require radiologist review before releasing model-assisted results.

