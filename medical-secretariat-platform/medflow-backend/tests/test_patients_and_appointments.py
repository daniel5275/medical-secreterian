import pytest
from app.models import User, Doctor, Patient, Appointment
from app.core.security import get_password_hash


@pytest.mark.asyncio
async def test_patient_and_appointment_lifecycle(client, db_session):
    # 1. Create a doctor user & profile
    doc_user = User(
        email="dr.test@medflow.tn",
        password_hash=get_password_hash("pass123"),
        full_name="Dr. Test Specialist",
        role="doctor",
        is_active=True
    )
    db_session.add(doc_user)
    await db_session.commit()
    await db_session.refresh(doc_user)

    doc_profile = Doctor(
        user_id=doc_user.id,
        specialty="Cardiologie",
        consultation_fee=70.0,
        availability={"mardi": ["09:00", "15:00"]}
    )
    db_session.add(doc_profile)
    await db_session.commit()
    await db_session.refresh(doc_profile)

    # 2. Create a patient via API
    pat_payload = {
        "full_name": "Sonia Mansour",
        "email": "sonia.mansour@gmail.com",
        "phone": "+216 50 123 456",
        "date_of_birth": "1992-05-14",
        "gender": "Femme",
        "address": "Tunis",
        "medical_history": "Aucun",
        "password": "patient123"
    }
    pat_res = await client.post("/api/v1/patients", json=pat_payload)
    assert pat_res.status_code == 200
    pat_data = pat_res.json()
    assert pat_data["id"] is not None
    assert pat_data["user"]["full_name"] == "Sonia Mansour"
    patient_id = pat_data["id"]

    # 3. Check available slots for doctor
    slot_res = await client.get(f"/api/v1/appointments/available-slots?doctor_id={doc_profile.id}&date=2026-08-04")
    assert slot_res.status_code == 200
    slots_data = slot_res.json()
    assert "09:00" in slots_data["available_slots"]
    assert "15:00" in slots_data["available_slots"]

    # 4. Book appointment
    app_payload = {
        "patient_id": patient_id,
        "doctor_id": doc_profile.id,
        "date": "2026-08-04",
        "time": "09:00",
        "duration": 30,
        "reason": "Consultation initiale"
    }
    app_res = await client.post("/api/v1/appointments", json=app_payload)
    assert app_res.status_code == 200
    app_data = app_res.json()
    assert app_data["status"] == "scheduled"
    assert app_data["time"] == "09:00"

    # 5. Attempt booking the SAME slot (conflict prevention check)
    dup_res = await client.post("/api/v1/appointments", json=app_payload)
    assert dup_res.status_code == 400
    assert "déjà réservé" in dup_res.json()["detail"]

    # 6. Check available slots again -> "09:00" should no longer be available
    slot_res2 = await client.get(f"/api/v1/appointments/available-slots?doctor_id={doc_profile.id}&date=2026-08-04")
    assert slot_res2.status_code == 200
    assert "09:00" not in slot_res2.json()["available_slots"]
