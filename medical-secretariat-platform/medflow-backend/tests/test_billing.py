import pytest
from app.models import User, Patient, Doctor, Appointment, Billing
from app.core.security import get_password_hash


@pytest.mark.asyncio
async def test_billing_and_payment_flow(client, db_session):
    # 1. Create Patient
    user = User(
        email="patient.bill@test.tn",
        password_hash=get_password_hash("pass"),
        full_name="Patient Bill",
        role="patient"
    )
    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)

    patient = Patient(user_id=user.id)
    db_session.add(patient)
    await db_session.commit()
    await db_session.refresh(patient)

    # 2. Create Billing
    bill_payload = {
        "patient_id": patient.id,
        "amount_total": 70.0,
        "amount_paid": 0.0,
        "amount_remaining": 70.0,
        "due_date": "2026-08-10"
    }
    bill_res = await client.post("/api/v1/billing", json=bill_payload)
    assert bill_res.status_code == 200
    bill_data = bill_res.json()
    bill_id = bill_data["id"]
    assert bill_data["amount_remaining"] == 70.0
    assert bill_data["status"] == "pending"

    # 3. Add Partial Payment (30 DT)
    pay_payload = {
        "billing_id": bill_id,
        "amount": 30.0,
        "method": "cash",
        "transaction_id": "TN-TX-001"
    }
    pay_res = await client.post(f"/api/v1/billing/{bill_id}/payment", json=pay_payload)
    assert pay_res.status_code == 200
    pay_data = pay_res.json()
    assert pay_data["amount"] == 30.0

    # 4. Check Billing Details
    get_res = await client.get(f"/api/v1/billing/{bill_id}")
    assert get_res.status_code == 200
    updated_bill = get_res.json()
    assert updated_bill["amount_paid"] == 30.0
    assert updated_bill["amount_remaining"] == 40.0
    assert updated_bill["status"] == "partial"
    assert len(updated_bill["payments"]) == 1

    # 5. Send Payment Reminder
    rem_res = await client.post(f"/api/v1/billing/{bill_id}/reminder")
    assert rem_res.status_code == 200
    assert "succès" in rem_res.json()["message"]

    # 6. List billings endpoint
    list_res = await client.get("/api/v1/billing")
    assert list_res.status_code == 200
    assert len(list_res.json()) >= 1
