# Architecture

HealthAI follows a microservice architecture with a React frontend, Spring Cloud API gateway, Spring Boot domain services, and a separate FastAPI AI prediction service.

## Runtime View

```mermaid
flowchart LR
  F["React TypeScript Frontend"] --> G["Spring Cloud API Gateway"]
  G --> A["Authentication Service"]
  G --> U["User Management Service"]
  G --> I["Image Upload Service"]
  G --> R["Report Generation Service"]
  G --> N["Notification Service"]
  G --> L["Audit Logging Service"]
  G --> M["FastAPI AI Prediction Service"]
  A --> P[("PostgreSQL")]
  U --> P
  I --> P
  R --> P
  I --> O[("MinIO / S3")]
  I --> K[("Kafka")]
  K --> M
  K --> L
  N --> W["WebSocket Topics"]
  G --> RD[("Redis Rate Limiter")]
  M --> E[("Elasticsearch")]
  G --> PM["Prometheus"]
  PM --> GF["Grafana"]
```

## Request Flow

1. Frontend calls the API Gateway with an `X-Correlation-ID`.
2. Gateway applies CORS, rate limiting, routing, and correlation propagation.
3. Auth service validates credentials and issues JWT access and refresh tokens.
4. Image service stores scans in MinIO and publishes `scan.uploaded` to Kafka.
5. AI service preprocesses the image and returns versioned probabilities, confidence, and heatmap data.
6. Report service exposes report drafts for clinical review.
7. Notification service emits WebSocket updates for completed predictions.
8. Audit service stores compliance events with actor, action, resource, and correlation ID.

## Event Topics

| Topic | Producer | Consumers | Purpose |
| --- | --- | --- | --- |
| `scan.uploaded` | Image Service | AI Service, Audit Service | Start async prediction and log upload |
| `prediction.completed` | AI Service | Report Service, Notification Service, Audit Service | Generate report draft and notify reviewer |
| `report.signed` | Report Service | Notification Service, Audit Service | Notify care team and preserve compliance trace |
| `user.activity` | Gateway/Auth/User services | Audit Service | Track login, role, and profile events |

## Security Boundary

- Authentication is owned by `auth-service`.
- Authorization is enforced at service endpoints with role-aware Spring Security policies.
- Gateway is the public API entrypoint and applies rate limiting.
- Secrets are injected through environment variables or Kubernetes secrets.
- Object storage is private by default; production access should use signed URLs.

