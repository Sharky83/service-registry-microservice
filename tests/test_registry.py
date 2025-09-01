import pytest
from fastapi.testclient import TestClient
from app.service_registry import app

client = TestClient(app)

service_payload = {
    "service_id": "encryption-service",
    "host": "encryption.local",
    "port": 3004,
    "endpoints": ["/encrypt", "/decrypt"],
    "algorithms": ["AES", "RSA"],
    "tags": ["encryption", "security"]
}

def test_register_service():
    response = client.post("/register", json=service_payload)
    assert response.status_code == 200
    assert response.json()["status"] == "registered"

def test_list_services():
    client.post("/register", json=service_payload)
    response = client.get("/services")
    assert response.status_code == 200
    assert any(s["service_id"] == "encryption-service" for s in response.json())

def test_get_service():
    client.post("/register", json=service_payload)
    response = client.get(f"/services/{service_payload['service_id']}")
    assert response.status_code == 200
    assert response.json()["service_id"] == "encryption-service"

def test_deregister_service():
    client.post("/register", json=service_payload)
    response = client.delete(f"/deregister/{service_payload['service_id']}")
    assert response.status_code == 200
    assert response.json()["status"] == "deregistered"
    response = client.get(f"/services/{service_payload['service_id']}")
    assert response.status_code == 404

def test_health_check():
    client.post("/register", json=service_payload)
    response = client.get(f"/health/{service_payload['service_id']}")
    assert response.status_code == 200
    assert response.json()["healthy"] is True
