from main import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_post_notify_email_success():
    response = client.post("/notify/email", json={
        "recipient_email": "test@example.com",
        "template_id": "profile_created",
        "variables": {"name": "Test"}
    })
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "pending"

def test_post_notify_email_invalid_email():
    response = client.post("/notify/email", json={
        "recipient_email": "invalid-email",
        "template_id": "profile_created",
        "variables": {}
    })
    assert response.status_code == 400
    data = response.json()
    print(data)
    assert data["errors"][0]["input"] == "invalid-email"

def test_get_status_not_found():
    response = client.get("/status/nonexistent")
    assert response.status_code == 404