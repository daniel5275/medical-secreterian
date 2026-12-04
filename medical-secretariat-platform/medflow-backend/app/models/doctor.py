from sqlalchemy import Column, Integer, String, Float, ForeignKey, JSON
from sqlalchemy.orm import relationship
from ..core.database import Base


class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    specialty = Column(String(100), nullable=False)
    license_number = Column(String(50), nullable=True)
    consultation_fee = Column(Float, default=70.0, nullable=False)
    availability = Column(JSON, nullable=True)  # e.g., {"mardi": ["09:00", "11:30", "15:00", "16:30"]}
    rating = Column(Float, default=4.9, nullable=True)

    # Relationships
    user = relationship("User", back_populates="doctor_profile")
    appointments = relationship("Appointment", back_populates="doctor", cascade="all, delete-orphan")
    documents = relationship("Document", back_populates="doctor")
