# Local Setup

## Prerequisites

- Java 21
- Maven 3.9+
- Node.js 22+
- Python 3.12+
- Docker Desktop

## Run With Docker Compose

```powershell
Copy-Item .env.example .env
docker compose up --build
```

Open the main surfaces:

| Surface | URL |
| --- | --- |
| Frontend | http://localhost:5173 |
| API Gateway | http://localhost:8080 |
| Auth Swagger | http://localhost:8081/swagger-ui.html |
| ML Swagger | http://localhost:8000/docs |
| Grafana | http://localhost:3000 |
| Prometheus | http://localhost:9090 |
| MinIO | http://localhost:9001 |

## Run Services Manually

Backend:

```powershell
mvn -f backend/pom.xml test
mvn -f backend/pom.xml -pl auth-service -am spring-boot:run
```

ML service:

```powershell
cd ml-service
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
# Optional trained-model runtime:
# pip install -r requirements-ml.txt
uvicorn app.main:app --reload
```

Frontend:

```powershell
cd frontend
npm install
npm run dev
```
