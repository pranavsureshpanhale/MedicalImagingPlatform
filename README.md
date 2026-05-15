# HealthAI COVID Imaging Platform

[![CI](https://github.com/example/healthai-covid-platform/actions/workflows/ci.yml/badge.svg)](https://github.com/example/healthai-covid-platform/actions)
![Java](https://img.shields.io/badge/Java-21-007396)
![Spring Boot](https://img.shields.io/badge/Spring%20Boot-3.x-6DB33F)
![React](https://img.shields.io/badge/React-TypeScript-61DAFB)
![FastAPI](https://img.shields.io/badge/FastAPI-ML%20Service-009688)
![Kubernetes](https://img.shields.io/badge/Kubernetes-ready-326CE5)

HealthAI is a production-oriented full-stack medical imaging platform for detecting COVID-related abnormalities from chest CT and X-ray scans. It is structured as a healthcare SaaS reference project with secure APIs, microservices, async processing, ML inference, observability, and cloud-native deployment artifacts.

> This repository is intentionally phased. Phase 1 provides a working vertical slice for authentication, scan upload, AI prediction, and a recruiter-ready frontend shell. Later phases harden scale, operations, and analytics.

## Architecture

```mermaid
flowchart LR
  Web[React TypeScript Frontend] --> Gateway[API Gateway]
  Gateway --> Auth[Authentication Service]
  Gateway --> Users[User Management Service]
  Gateway --> Images[Image Upload Service]
  Gateway --> Reports[Report Generation Service]
  Gateway --> Notifications[Notification Service]
  Gateway --> Audit[Audit Logging Service]
  Images --> MinIO[(S3/MinIO Object Storage)]
  Auth --> Postgres[(PostgreSQL)]
  Users --> Postgres
  Images --> Postgres
  Reports --> Postgres
  Notifications --> Redis[(Redis)]
  Images --> Kafka[(Kafka)]
  Auth --> Kafka
  Kafka --> ML[FastAPI AI Prediction Service]
  Kafka --> Audit
  ML --> Postgres
  ML --> Elastic[(Elasticsearch)]
  Notifications --> WebSocket[WebSocket Updates]
  Gateway --> Prometheus[Prometheus Metrics]
  Prometheus --> Grafana[Grafana Dashboards]
```

## Services

| Service | Stack | Responsibility |
| --- | --- | --- |
| API Gateway | Spring Cloud Gateway | Routing, CORS, rate limiting, service entrypoint |
| Authentication Service | Spring Boot, Security, JPA | JWT auth, refresh tokens, RBAC, password hashing |
| User Management Service | Spring Boot, JPA | User profile and role administration |
| Image Upload Service | Spring Boot, MinIO, Kafka | Upload scans, persist metadata, publish scan events |
| AI Prediction Service | Python, FastAPI, OpenCV, TensorFlow-ready | Image preprocessing, probability scoring, versioned inference |
| Report Generation Service | Spring Boot | Clinical report API and report status |
| Notification Service | Spring Boot, WebSockets | Real-time user notifications |
| Audit Logging Service | Spring Boot, Kafka-ready | Audit trail for uploads, predictions, and user activity |

## Quick Start

1. Copy `.env.example` to `.env`.
2. Start platform dependencies and services:

```powershell
docker compose up --build
```

3. Open:

| App | URL |
| --- | --- |
| Frontend | http://localhost:5173 |
| API Gateway | http://localhost:8080 |
| Auth Swagger | http://localhost:8081/swagger-ui.html |
| ML Swagger | http://localhost:8000/docs |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |
| MinIO Console | http://localhost:9001 |

## Phase Roadmap

- **Phase 1:** Auth, Spring Boot service foundation, React SaaS frontend, ML inference API.
- **Phase 2:** PostgreSQL persistence completion, Docker polish, CI/CD, OpenAPI contracts.
- **Phase 3:** Kafka workflows, Redis rate limiting/session support, centralized logs, monitoring.
- **Phase 4:** advanced analytics, Helm, security hardening, production deployment automation.

## Documentation

- [Architecture](docs/architecture.md)
- [API Contracts](docs/api-contracts.md)
- [ER Diagram](docs/er-diagram.md)
- [Local Setup](docs/local-setup.md)
- [Deployment Guide](docs/deployment-guide.md)
- [Production Hardening](docs/production-hardening.md)
- [Roadmap](ROADMAP.md)
- [Contributing](CONTRIBUTING.md)

## Recruiter Signal

This project is designed to show enterprise Java/full-stack skills beyond tutorial CRUD:

- Java 21, Spring Boot, Spring Security, Spring Cloud, JPA/Hibernate.
- JWT authentication, RBAC, refresh tokens, validation, exception handling.
- Kafka-backed async architecture and audit trail design.
- FastAPI AI service with preprocessing and versioned model boundary.
- React TypeScript dashboard with healthcare SaaS workflows.
- Docker, Kubernetes manifests, GitHub Actions, Prometheus, Grafana, load tests.

