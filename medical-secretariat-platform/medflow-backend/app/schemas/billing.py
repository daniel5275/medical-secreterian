from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, ConfigDict


class PaymentBase(BaseModel):
    amount: float
    method: str = "cash"
    transaction_id: Optional[str] = None


class PaymentCreate(PaymentBase):
    billing_id: int


class PaymentResponse(PaymentBase):
    id: int
    billing_id: int
    status: str
    payment_date: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class BillingBase(BaseModel):
    patient_id: int
    appointment_id: Optional[int] = None
    amount_total: float = 70.0
    amount_paid: float = 0.0
    amount_remaining: float = 70.0
    status: str = "pending"
    due_date: Optional[str] = None


class BillingCreate(BillingBase):
    pass


class BillingUpdate(BaseModel):
    amount_total: Optional[float] = None
    amount_paid: Optional[float] = None
    amount_remaining: Optional[float] = None
    status: Optional[str] = None
    due_date: Optional[str] = None


class BillingResponse(BillingBase):
    id: int
    created_at: Optional[datetime] = None
    payments: List[PaymentResponse] = []

    model_config = ConfigDict(from_attributes=True)

