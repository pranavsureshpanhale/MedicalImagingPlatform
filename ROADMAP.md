# Roadmap

## Phase 1: Recruiter-Ready Vertical Slice

- JWT registration and login.
- Role-aware React dashboard.
- Scan upload workflow.
- FastAPI prediction endpoint with preprocessing and versioned response shape.
- Initial Docker Compose environment.

## Phase 2: Service Completeness

- Complete PostgreSQL migrations for all services.
- Add Flyway migration ownership per service.
- Harden Swagger/OpenAPI documentation.
- Add API integration tests and frontend component tests.
- Push Docker images from CI.

## Phase 3: Distributed Systems

- Kafka event contracts for uploads, predictions, reports, audit logs, and notifications.
- Redis-backed rate limiting and token/session metadata.
- Elasticsearch search across reports and scans.
- Structured log aggregation and correlation ID propagation.

## Phase 4: Production Hardening

- Helm chart.
- Cloud-specific deployment guides for AWS, Azure, GCP, Render, and Railway.
- Secrets management integration.
- Blue/green or canary deployment notes.
- SLO dashboard and alerting rules.

