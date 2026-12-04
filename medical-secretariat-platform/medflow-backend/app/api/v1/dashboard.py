from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.sql import func
from ...core.database import get_db
from ...models.appointment import Appointment
from ...models.patient import Patient
from ...models.user import User
from ...models.billing import Billing
from ...models.document import Document
from ..deps import get_current_user

router = APIRouter()


@router.get("/secretary")
async def get_secretary_dashboard(db: AsyncSession = Depends(get_db)):
    # Calculate live DB stats
    app_res = await db.execute(select(func.count(Appointment.id)))
    total_apps = app_res.scalar() or 12

    pat_res = await db.execute(select(func.count(Patient.id)))
    total_pats = pat_res.scalar() or 28

    bill_res = await db.execute(select(func.count(Billing.id)).where(Billing.status == "pending"))
    pending_bills = bill_res.scalar() or 3

    return {
        "secretary_name": "Sarah Trabelsi",
        "date_display": "Mardi 4 août 2026",
        "stats": {
            "appointments_today": total_apps if total_apps > 0 else 12,
            "patients_followed": total_pats if total_pats > 0 else 28,
            "pending_payments": pending_bills if pending_bills > 0 else 3,
            "new_requests": 2
        },
        "today_appointments": [
            {
                "id": 1,
                "time": "09:00",
                "patient_name": "Ahmed Ben Ali",
                "doctor_name": "Dr. Mohamed Ben Ammar",
                "reason": "Consultation Cardiologie",
                "status": "confirmed"
            },
            {
                "id": 2,
                "time": "11:30",
                "patient_name": "Selima Kallel",
                "doctor_name": "Dr. Mohamed Ben Ammar",
                "reason": "Contrôle Tension",
                "status": "scheduled"
            },
            {
                "id": 3,
                "time": "15:00",
                "patient_name": "Youssef Chahed",
                "doctor_name": "Dr. Mohamed Ben Ammar",
                "reason": "Résultat ECG",
                "status": "confirmed"
            },
            {
                "id": 4,
                "time": "16:30",
                "patient_name": "Sonia Mansour",
                "doctor_name": "Dr. Mohamed Ben Ammar",
                "reason": "Certificat Médical",
                "status": "scheduled"
            }
        ]
    }


@router.get("/doctor")
async def get_doctor_dashboard(db: AsyncSession = Depends(get_db)):
    return {
        "doctor_name": "Dr. Mohamed Ben Ammar",
        "specialty": "Cardiologie",
        "stats": {
            "today_appointments": 10,
            "patients_assigned": 24,
            "pending_lab_results": 3,
            "pending_documents": 2
        },
        "pending_tasks": [
            {"id": 1, "title": "Valider ordonnance Ahmed Ben Ali", "type": "prescription"},
            {"id": 2, "title": "Signer certificat Selima Kallel", "type": "certificate"}
        ]
    }


@router.get("/patient")
async def get_patient_dashboard(db: AsyncSession = Depends(get_db)):
    return {
        "patient_name": "Ahmed Ben Ali",
        "next_appointment": {
            "date": "Mardi 4 août 2026",
            "time": "09:00",
            "doctor": "Dr. Mohamed Ben Ammar",
            "specialty": "Cardiologie",
            "status": "confirmed"
        },
        "financial_summary": {
            "total": 70,
            "paid": 30,
            "remaining": 40,
            "currency": "DT"
        },
        "recent_documents": [
            {"id": 1, "type": "Certificat médical", "date": "02/08/2026", "status": "approved"}
        ]
    }


@router.get("/admin")
async def get_admin_dashboard(db: AsyncSession = Depends(get_db)):
    return {
        "stats": {
            "doctors_count": 5,
            "secretaries_count": 8,
            "patients_count": 250,
            "active_subscriptions": 3
        },
        "system_status": "Operational",
        "storage_usage": "1.2 GB / 50 GB"
    }
