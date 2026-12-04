from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, ConfigDict
from .patient import PatientResponse
from .doctor import DoctorResponse


class AppointmentBase(BaseModel):
    patient_id: int
    doctor_id: int
    secretary_id: Optional[int] = None
    date: str  # YYYY-MM-DD
    time: str  # HH:MM
    duration: int = 30
    status: str = "scheduled"  # scheduled, confirmed, cancelled, completed
    reason: Optional[str] = None
    notes: Optional[str] = None


class AppointmentCreate(AppointmentBase):
    pass


class AppointmentUpdate(BaseModel):
    date: Optional[str] = None
    time: Optional[str] = None
    duration: Optional[int] = None
    status: Optional[str] = None
    reason: Optional[str] = None
    notes: Optional[str] = None


class AppointmentResponse(AppointmentBase):
    id: int
    created_at: Optional[datetime] = None
    patient: Optional[PatientResponse] = None
    doctor: Optional[DoctorResponse] = None

    model_config = ConfigDict(from_attributes=True)



class SlotCheckRequest(BaseModel):
    doctor_id: int
    date: str


class SlotCheckResponse(BaseModel):
    doctor_id: int
    date: str
    available_slots: list[str]
