from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from ...core.database import get_db
from ...models.appointment import Appointment
from ...models.patient import Patient
from ...models.doctor import Doctor
from ...models.user import User
from ...schemas.appointment import (
    AppointmentResponse,
    AppointmentCreate,
    AppointmentUpdate,
    SlotCheckResponse
)
from ...services.appointment_service import get_doctor_available_slots, create_appointment_with_checks
from ..deps import get_current_user

router = APIRouter()


@router.get("", response_model=List[AppointmentResponse])
async def list_appointments(
    date: Optional[str] = None,
    doctor_id: Optional[int] = None,
    patient_id: Optional[int] = None,
    status: Optional[str] = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = select(Appointment).options(
        selectinload(Appointment.patient).selectinload(Patient.user),
        selectinload(Appointment.doctor).selectinload(Doctor.user)
    )

    if date:
        query = query.where(Appointment.date == date)
    if doctor_id:
        query = query.where(Appointment.doctor_id == doctor_id)
    if patient_id:
        query = query.where(Appointment.patient_id == patient_id)
    if status:
        query = query.where(Appointment.status == status)

    query = query.order_by(Appointment.date.desc(), Appointment.time.asc())
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/available-slots", response_model=SlotCheckResponse)
async def get_available_slots(
    doctor_id: int = Query(...),
    date: str = Query(...),
    db: AsyncSession = Depends(get_db)
):
    slots = await get_doctor_available_slots(db, doctor_id, date)
    return SlotCheckResponse(doctor_id=doctor_id, date=date, available_slots=slots)


@router.post("", response_model=AppointmentResponse)
async def create_appointment(
    app_in: AppointmentCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    appointment = await create_appointment_with_checks(db, app_in)
    res = await db.execute(
        select(Appointment)
        .options(
            selectinload(Appointment.patient).selectinload(Patient.user),
            selectinload(Appointment.doctor).selectinload(Doctor.user)
        )
        .where(Appointment.id == appointment.id)
    )
    return res.scalars().first()


@router.get("/{id}", response_model=AppointmentResponse)
async def get_appointment(id: int, db: AsyncSession = Depends(get_db)):
    res = await db.execute(
        select(Appointment)
        .options(
            selectinload(Appointment.patient).selectinload(Patient.user),
            selectinload(Appointment.doctor).selectinload(Doctor.user)
        )
        .where(Appointment.id == id)
    )
    app = res.scalars().first()
    if not app:
        raise HTTPException(status_code=404, detail="Rendez-vous introuvable.")
    return app


@router.put("/{id}", response_model=AppointmentResponse)
async def update_appointment(
    id: int,
    app_in: AppointmentUpdate,
    db: AsyncSession = Depends(get_db)
):
    res = await db.execute(select(Appointment).where(Appointment.id == id))
    app = res.scalars().first()
    if not app:
        raise HTTPException(status_code=404, detail="Rendez-vous introuvable.")

    dump_data = app_in.model_dump(exclude_unset=True) if hasattr(app_in, "model_dump") else app_in.dict(exclude_unset=True)
    for field, value in dump_data.items():
        setattr(app, field, value)

    await db.commit()
    await db.refresh(app)
    
    full_res = await db.execute(
        select(Appointment)
        .options(
            selectinload(Appointment.patient).selectinload(Patient.user),
            selectinload(Appointment.doctor).selectinload(Doctor.user)
        )
        .where(Appointment.id == id)
    )
    return full_res.scalars().first()


@router.post("/confirm")
async def confirm_appointment(appointment_id: int, db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(Appointment).where(Appointment.id == appointment_id))
    app = res.scalars().first()
    if not app:
        raise HTTPException(status_code=404, detail="Rendez-vous introuvable.")

    app.status = "confirmed"
    await db.commit()
    return {"message": "Rendez-vous confirmé avec succès.", "appointment_id": appointment_id}


@router.delete("/{id}")
async def cancel_appointment(id: int, db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(Appointment).where(Appointment.id == id))
    app = res.scalars().first()
    if not app:
        raise HTTPException(status_code=404, detail="Rendez-vous introuvable.")

    app.status = "cancelled"
    await db.commit()
    return {"message": "Rendez-vous annulé."}
