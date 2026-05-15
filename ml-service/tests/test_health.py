from fastapi.testclient import TestClient

from app.main import app


def test_health_endpoint_returns_model_version():
    client = TestClient(app)

    response = client.get("/health")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["model_version"]

