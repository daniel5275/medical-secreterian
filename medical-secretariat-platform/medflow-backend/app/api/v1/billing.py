from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from ...core.database import get_db
from ...models.billing import Billing
from ...models.payment import Payment
from ...schemas.billing import (
    BillingResponse,
    BillingCreate,
    PaymentCreate,
    PaymentResponse
)
from ...services.billing_service import record_payment, send_payment_reminder
from ..deps import get_current_user

router = APIRouter()


@router.get("", response_model=List[BillingResponse])
async def list_billings(
    patient_id: Optional[int] = None,
    status: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    query = select(Billing).options(selectinload(Billing.payments))
    if patient_id is not None:
        query = query.where(Billing.patient_id == patient_id)
    if status:
        query = query.where(Billing.status == status)
    query = query.order_by(Billing.created_at.desc())
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/patient/{patient_id}", response_model=List[BillingResponse])
async def get_patient_billings(patient_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Billing)
        .options(selectinload(Billing.payments))
        .where(Billing.patient_id == patient_id)
        .order_by(Billing.created_at.desc())
    )
    return result.scalars().all()



@router.post("", response_model=BillingResponse)
async def create_billing(billing_in: BillingCreate, db: AsyncSession = Depends(get_db)):
    new_billing = Billing(
        patient_id=billing_in.patient_id,
        appointment_id=billing_in.appointment_id,
        amount_total=billing_in.amount_total,
        amount_paid=billing_in.amount_paid,
        amount_remaining=max(0.0, billing_in.amount_total - billing_in.amount_paid),
        status="pending" if billing_in.amount_paid == 0 else ("paid" if billing_in.amount_paid >= billing_in.amount_total else "partial"),
        due_date=billing_in.due_date
    )
    db.add(new_billing)
    await db.commit()
    await db.refresh(new_billing)
    res = await db.execute(select(Billing).options(selectinload(Billing.payments)).where(Billing.id == new_billing.id))
    return res.scalars().first()


@router.get("/{id}", response_model=BillingResponse)
async def get_billing_details(id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Billing)
        .options(selectinload(Billing.payments))
        .where(Billing.id == id)
    )
    billing = result.scalars().first()
    if not billing:
        raise HTTPException(status_code=404, detail="Facture non trouvée.")
    return billing


@router.post("/{id}/payment", response_model=PaymentResponse)
async def add_payment(id: int, payment_in: PaymentCreate, db: AsyncSession = Depends(get_db)):
    payment_in.billing_id = id
    payment = await record_payment(db, payment_in)
    return payment


@router.post("/{id}/reminder")
async def trigger_reminder(id: int, db: AsyncSession = Depends(get_db)):
    notif = await send_payment_reminder(db, id)
    return {
        "message": "Rappel de paiement envoyé avec succès au patient.",
        "notification_id": notif.id
    }
