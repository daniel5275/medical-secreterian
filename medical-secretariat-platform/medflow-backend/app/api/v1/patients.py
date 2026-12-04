from typing import List, Optional, Union
from fastapi import APIRouter, Depends, HTTPException, Query, Body
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from ...core.database import get_db
from ...models.patient import Patient
from ...models.user import User
from ...schemas.patient import PatientResponse, PatientCreate, PatientUpdate, PatientRegisterRequest
from ...core.security import get_password_hash
from ..deps import get_current_user

router = APIRouter()


@router.get("", response_model=List[PatientResponse])
async def list_patients(
    search: Optional[str] = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = select(Patient).options(selectinload(Patient.user))
    if search:
        query = query.join(User).where(
            User.full_name.ilike(f"%{search}%") | User.email.ilike(f"%{search}%")
        )
    result = await db.execute(query)
    return result.scalars().all()


@router.post("", response_model=PatientResponse)
async def create_patient(
    patient_data: PatientRegisterRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # 1. Create underlying user account
    result = await db.execute(select(User).where(User.email == patient_data.email))
    if result.scalars().first():
        raise HTTPException(status_code=400, detail="Un compte existe déjà avec cet email.")

    user = User(
        email=patient_data.email,
        password_hash=get_password_hash(patient_data.password or "patient123"),
        full_name=patient_data.full_name,
        phone=patient_data.phone,
        role="patient",
        is_active=True
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)

    # 2. Create Patient profile
    patient = Patient(
        user_id=user.id,
        date_of_birth=patient_data.date_of_birth,
        gender=patient_data.gender,
        address=patient_data.address,
        emergency_contact=patient_data.emergency_contact,
        medical_history=patient_data.medical_history,
        allergies=patient_data.allergies,
        current_medications=patient_data.current_medications,
    )
    db.add(patient)
    await db.commit()
    await db.refresh(patient)

    result = await db.execute(select(Patient).options(selectinload(Patient.user)).where(Patient.id == patient.id))
    return result.scalars().first()


@router.get("/{id}", response_model=PatientResponse)
async def get_patient_details(id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Patient).options(selectinload(Patient.user)).where(Patient.id == id)
    )
    patient = result.scalars().first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient introuvable.")
    return patient


@router.put("/{id}", response_model=PatientResponse)
async def update_patient(
    id: int,
    patient_in: PatientUpdate,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Patient).where(Patient.id == id))
    patient = result.scalars().first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient introuvable.")

    dump_data = patient_in.model_dump(exclude_unset=True) if hasattr(patient_in, "model_dump") else patient_in.dict(exclude_unset=True)
    for field, val in dump_data.items():
        setattr(patient, field, val)

    await db.commit()
    await db.refresh(patient)
    res = await db.execute(select(Patient).options(selectinload(Patient.user)).where(Patient.id == id))
    return res.scalars().first()



@router.delete("/{id}")
async def delete_patient(id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Patient).where(Patient.id == id))
    patient = result.scalars().first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient introuvable.")
    await db.delete(patient)
    await db.commit()
    return {"message": "Patient supprimé."}
