from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from ..models.billing import Billing
from ..models.payment import Payment
from ..models.patient import Patient
from ..models.notification import Notification
from ..schemas.billing import PaymentCreate


async def record_payment(db: AsyncSession, payment_data: PaymentCreate) -> Payment:
    # 1. Fetch Billing record
    result = await db.execute(select(Billing).where(Billing.id == payment_data.billing_id))
    billing = result.scalars().first()
    if not billing:
        raise ValueError("Facture introuvable")

    # 2. Record new payment
    new_payment = Payment(
        billing_id=payment_data.billing_id,
        amount=payment_data.amount,
        method=payment_data.method,
        transaction_id=payment_data.transaction_id,
        status="completed"
    )
    db.add(new_payment)

    # 3. Update billing amounts and status
    billing.amount_paid += payment_data.amount
    billing.amount_remaining = max(0.0, billing.amount_total - billing.amount_paid)

    if billing.amount_remaining == 0:
        billing.status = "paid"
    elif billing.amount_paid > 0:
        billing.status = "partial"

    await db.commit()
    await db.refresh(new_payment)
    await db.refresh(billing)
    return new_payment


async def send_payment_reminder(db: AsyncSession, billing_id: int) -> Notification:
    result = await db.execute(select(Billing).where(Billing.id == billing_id))
    billing = result.scalars().first()
    if not billing:
        raise ValueError("Facture introuvable")

    # Resolve Patient -> User ID
    patient_res = await db.execute(select(Patient).where(Patient.id == billing.patient_id))
    patient = patient_res.scalars().first()
    target_user_id = patient.user_id if patient else billing.patient_id

    notification = Notification(
        user_id=target_user_id,
        type="billing",
        title="Rappel de Paiement - MedFlow",
        message=f"Bonjour, il vous reste un solde de {billing.amount_remaining:.2f} DT à régler pour votre consultation.",
        is_read=False,
        channels="mobile,email,chatbot"
    )
    db.add(notification)
    await db.commit()
    await db.refresh(notification)
    return notification

