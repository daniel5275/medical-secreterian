import pytest


@pytest.mark.asyncio
async def test_health_check(client):
    response = await client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "online"


@pytest.mark.asyncio
async def test_user_registration_and_login(client):
    # 1. Register new user
    reg_payload = {
        "email": "sarah.test@medflow.tn",
        "password": "password123",
        "full_name": "Sarah Test",
        "phone": "+216 90000000",
        "role": "secretary"
    }
    res = await client.post("/api/v1/auth/register", json=reg_payload)
    assert res.status_code == 200
    data = res.json()
    assert "access_token" in data
    assert data["user"]["email"] == "sarah.test@medflow.tn"

    # 2. Login user
    login_payload = {
        "email": "sarah.test@medflow.tn",
        "password": "password123"
    }
    login_res = await client.post("/api/v1/auth/login", json=login_payload)
    assert login_res.status_code == 200
    login_data = login_res.json()
    assert "access_token" in login_data
