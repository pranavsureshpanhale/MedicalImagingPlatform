# ER Diagram

```mermaid
erDiagram
  USERS ||--o{ REFRESH_TOKENS : owns
  USERS ||--o{ SCANS : patient
  USERS ||--o{ SCANS : uploads
  SCANS ||--o{ PREDICTIONS : receives
  SCANS ||--o{ REPORTS : has
  PREDICTIONS ||--o{ REPORTS : supports
  USERS ||--o{ REPORTS : authors
  USERS ||--o{ NOTIFICATIONS : receives
  USERS ||--o{ AUDIT_LOGS : acts

  USERS {
    uuid id PK
    varchar email UK
    text password_hash
    varchar full_name
    varchar role
    boolean enabled
    timestamptz created_at
  }

  REFRESH_TOKENS {
    uuid id PK
    uuid user_id FK
    varchar token UK
    timestamptz expires_at
    boolean revoked
    timestamptz created_at
  }

  SCANS {
    uuid id PK
    uuid patient_id FK
    uuid uploaded_by_id FK
    text object_key
    text file_name
    varchar modality
    varchar status
    timestamptz created_at
  }

  PREDICTIONS {
    uuid id PK
    uuid scan_id FK
    varchar model_version
    varchar label
    numeric confidence
    jsonb probabilities
    text heatmap_object_key
    timestamptz created_at
  }

  REPORTS {
    uuid id PK
    uuid scan_id FK
    uuid prediction_id FK
    uuid author_id FK
    varchar status
    text summary
    timestamptz signed_at
    timestamptz created_at
  }

  NOTIFICATIONS {
    uuid id PK
    uuid user_id FK
    varchar type
    text message
    timestamptz read_at
    timestamptz created_at
  }

  AUDIT_LOGS {
    uuid id PK
    uuid actor_id FK
    varchar actor_type
    varchar action
    varchar resource_type
    varchar resource_id
    varchar correlation_id
    inet ip_address
    jsonb metadata
    timestamptz created_at
  }
```

The concrete SQL draft lives in `infra/db/schema.sql`.

