from fastapi.testclient import TestClient
from app.api.main import app

client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200

def test_create_request():
    r = client.post("/api/v1/requests", json={"project_id": "draven-finance", "prompt": "Teste"})
    assert r.status_code == 200
    j = r.json()
    assert "request_id" in j
