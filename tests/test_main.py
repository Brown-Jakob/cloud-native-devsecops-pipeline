from fastapi.testclient import TestClient

from devsecops_demo.main import app

client = TestClient(app)


def test_root_returns_service_status() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "service": "cloud-native-devsecops-pipeline",
        "status": "running",
    }


def test_health_check_returns_ok() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert "checked_at" in body

