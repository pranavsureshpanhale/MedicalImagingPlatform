# API Contracts

## Authentication Service

Base path: `/api/v1/auth`

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/register` | Create account and return JWT/refresh token pair |
| `POST` | `/login` | Authenticate credentials |
| `POST` | `/refresh` | Rotate refresh token and issue new access token |
| `GET` | `/me` | Return authenticated principal |
| `GET` | `/admin/ping` | RBAC-protected admin check |

Example login response:

```json
{
  "accessToken": "jwt",
  "refreshToken": "opaque-refresh-token",
  "expiresInSeconds": 900,
  "user": {
    "id": "d12c81b8-4f92-45fd-8754-03f15fc0f8a3",
    "email": "doctor@healthai.local",
    "fullName": "Dr. Health AI",
    "role": "DOCTOR"
  }
}
```

## Image Upload Service

Base path: `/api/v1/scans`

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/` | Multipart scan upload with patient and modality metadata |
| `GET` | `/` | Paginated scan list |

Multipart fields:

| Field | Type |
| --- | --- |
| `patientId` | UUID |
| `uploadedById` | UUID |
| `modality` | `CT`, `X-Ray`, or `DICOM` |
| `file` | PNG, JPG, JPEG, or DICOM |

## AI Prediction Service

Base path: `/api/v1/predictions`

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/upload-image` | Validate image payload |
| `POST` | `/predict` | Run preprocessing and prediction |
| `GET` | `/history` | Return recent prediction history |

Prediction response:

```json
{
  "prediction_id": "pred_abc",
  "scan_id": "CT-1042",
  "label": "covid_related_abnormality",
  "confidence": 0.914,
  "risk_level": "HIGH",
  "probabilities": {
    "normal": 0.086,
    "covid_related_abnormality": 0.914
  },
  "heatmap_png_base64": "base64-png",
  "model_version": "covid-cnn-demo-v1",
  "created_at": "2026-05-14T18:00:00Z"
}
```

## Reporting, Notifications, and Audit

| Service | Method | Path | Description |
| --- | --- | --- | --- |
| Report | `GET` | `/api/v1/reports/{scanId}` | Retrieve report draft/status |
| Notification | `GET` | `/api/v1/notifications` | Retrieve notifications |
| Notification | WS | `/ws/notifications` | Subscribe to real-time updates |
| Audit | `GET` | `/api/v1/audit-logs` | Retrieve audit events |

