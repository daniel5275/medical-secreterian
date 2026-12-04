from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..core.database import Base


class Billing(Base):
    __tablename__ = "billings"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id", ondelete="CASCADE"), nullable=False)
    appointment_id = Column(Integer, ForeignKey("appointments.id"), nullable=True)
    amount_total = Column(Float, default=70.0, nullable=False)
    amount_paid = Column(Float, default=0.0, nullable=False)
    amount_remaining = Column(Float, default=70.0, nullable=False)
    status = Column(String(50), default="pending", nullable=False)  # pending, partial, paid, overdue
    due_date = Column(String(20), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    patient = relationship("Patient", back_populates="billings")
    appointment = relationship("Appointment", back_populates="billing")
    payments = relationship("Payment", back_populates="billing", cascade="all, delete-orphan")
