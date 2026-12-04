import pytest


@pytest.mark.asyncio
async def test_chatbot_intent_and_response(client):
    msg_payload = {
        "user_id": 1,
        "message": "Je voudrais prendre un rendez-vous avec le Dr. Mohamed"
    }
    res = await client.post("/api/v1/chatbot/message", json=msg_payload)
    assert res.status_code == 200
    data = res.json()
    assert data["intent"] == "appointment_booking"
    assert "Mardi à 15:00" in data["reply"]
