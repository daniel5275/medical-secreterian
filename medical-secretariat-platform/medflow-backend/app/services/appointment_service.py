from typing import List, Optional
from datetime import datetime
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from ..models.appointment import Appointment
from ..models.doctor import Doctor
from ..models.patient import Patient
from ..schemas.appointment import AppointmentCreate, AppointmentUpdate


WEEKDAY_FR = {
    "monday": "lundi",
    "tuesday": "mardi",
    "wednesday": "mercredi",
    "thursday": "jeudi",
    "friday": "vendredi",
    "saturday": "samedi",
    "sunday": "dimanche",
}


async def get_doctor_available_slots(db: AsyncSession, doctor_id: int, date: str) -> List[str]:
    doctor = await db.get(Doctor, doctor_id)
    if not doctor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Médecin introuvable.")

    result = await db.execute(
        select(Appointment).where(
            Appointment.doctor_id == doctor_id,
            Appointment.date == date,
            Appointment.status != "cancelled"
        )
    )
    booked_appointments = result.scalars().all()
    booked_times = {app.time for app in booked_appointments}

    try:
        weekday_name = datetime.strptime(date, "%Y-%m-%d").strftime("%A").lower()
        day_key = WEEKDAY_FR.get(weekday_name, weekday_name)
    except ValueError:
        day_key = None

    configured_slots = []
    if isinstance(doctor.availability, dict):
        configured_slots = doctor.availability.get(day_key, []) or doctor.availability.get(weekday_name, [])

    default_slots = ["09:00", "09:30", "10:00", "10:30", "11:00", "11:30", "14:30", "15:00", "15:30", "16:00", "16:30"]
    candidate_slots = configured_slots or default_slots
    available = [slot for slot in candidate_slots if slot not in booked_times]
    return available


async def create_appointment_with_checks(db: AsyncSession, data: AppointmentCreate) -> Appointment:
    # 1. Validate patient exists
    pat_res = await db.execute(select(Patient).where(Patient.id == data.patient_id))
    if not pat_res.scalars().first():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient introuvable."
        )

    # 2. Validate doctor exists
    doc_res = await db.execute(select(Doctor).where(Doctor.id == data.doctor_id))
    if not doc_res.scalars().first():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Médecin introuvable."
        )

    # 3. Check for existing overlapping booking
    conflict_res = await db.execute(
        select(Appointment).where(
            Appointment.doctor_id == data.doctor_id,
            Appointment.date == data.date,
            Appointment.time == data.time,
            Appointment.status != "cancelled"
        )
    )
    if conflict_res.scalars().first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Le créneau {data.time} du {data.date} est déjà réservé pour ce médecin."
        )

    new_app = Appointment(
        patient_id=data.patient_id,
        doctor_id=data.doctor_id,
        secretary_id=data.secretary_id,
        date=data.date,
        time=data.time,
        duration=data.duration,
        status=data.status or "scheduled",
        reason=data.reason,
        notes=data.notes
    )
    db.add(new_app)
    await db.commit()
    await db.refresh(new_app)
    return new_app

