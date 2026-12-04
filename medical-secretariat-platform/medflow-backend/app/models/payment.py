from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..core.database import Base


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    billing_id = Column(Integer, ForeignKey("billings.id", ondelete="CASCADE"), nullable=False)
    amount = Column(Float, nullable=False)
    method = Column(String(50), default="cash", nullable=False)  # cash, card, online
    transaction_id = Column(String(100), nullable=True)
    status = Column(String(50), default="completed", nullable=False)
    payment_date = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    billing = relationship("Billing", back_populates="payments")
