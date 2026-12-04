from typing import Optional
from pydantic import BaseModel, ConfigDict
from .user import UserResponse


class PatientBase(BaseModel):
    date_of_birth: Optional[str] = None
    gender: Optional[str] = None
    address: Optional[str] = None
    emergency_contact: Optional[str] = None
    medical_history: Optional[str] = None
    allergies: Optional[str] = None
    current_medications: Optional[str] = None


class PatientCreate(PatientBase):
    user_id: int


class PatientRegisterRequest(PatientBase):
    full_name: str
    email: str
    phone: Optional[str] = None
    password: Optional[str] = "patient123"


class PatientUpdate(PatientBase):
    pass


class PatientResponse(PatientBase):
    id: int
    user_id: int
    user: Optional[UserResponse] = None

    model_config = ConfigDict(from_attributes=True)

