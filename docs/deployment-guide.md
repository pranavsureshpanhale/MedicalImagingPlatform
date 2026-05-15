# Deployment Guide

## Docker Images

Each deployable service has a multi-stage Dockerfile:

- `backend/api-gateway/Dockerfile`
- `backend/auth-service/Dockerfile`
- `backend/user-service/Dockerfile`
- `backend/image-service/Dockerfile`
- `backend/report-service/Dockerfile`
- `backend/notification-service/Dockerfile`
- `backend/audit-service/Dockerfile`
- `ml-service/Dockerfile`
- `frontend/Dockerfile`

Build locally:

```powershell
docker compose build
```

## Kubernetes

1. Create a real secret from `infra/k8s/base/secret.example.yaml`.
2. Update image names in `infra/k8s/base/deployments.yaml`.
3. Apply manifests:

```powershell
kubectl apply -f infra/k8s/base
```

## Cloud Deployment Notes

| Platform | Recommendation |
| --- | --- |
| AWS | EKS, RDS PostgreSQL, MSK or MSK Serverless, ElastiCache, S3, OpenSearch |
| Azure | AKS, Azure Database for PostgreSQL, Event Hubs Kafka API, Azure Cache for Redis, Blob Storage |
| GCP | GKE, Cloud SQL, Managed Service for Kafka, Memorystore, Cloud Storage |
| Render/Railway | Deploy as independent Docker services with managed PostgreSQL and Redis |

## Release Flow

1. Pull request runs backend, frontend, ML, and security scans.
2. Merge to `main` builds and pushes container images.
3. Deployment job applies Kubernetes manifests using `KUBE_CONFIG`.
4. Prometheus and Grafana validate service health after rollout.

