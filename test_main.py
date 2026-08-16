from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "ip" in response.json()

def test_computer_param():
    response = client.get("/?computer=test-pc")
    assert response.status_code == 200
    assert response.json()["computer"] == "test-pc"
    assert "ttl" in response.json()