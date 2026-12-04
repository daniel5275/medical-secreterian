from typing import Optional, Dict, List, Any
from pydantic import BaseModel, ConfigDict
from .user import UserResponse


class DoctorBase(BaseModel):
    specialty: str
    license_number: Optional[str] = None
    consultation_fee: float = 70.0
    availability: Optional[Dict[str, List[str]]] = None
    rating: Optional[float] = 4.9


class DoctorCreate(DoctorBase):
    user_id: int


class DoctorUpdate(BaseModel):
    specialty: Optional[str] = None
    license_number: Optional[str] = None
    consultation_fee: Optional[float] = None
    availability: Optional[Dict[str, List[str]]] = None
    rating: Optional[float] = None


class DoctorResponse(DoctorBase):
    id: int
    user_id: int
    user: Optional[UserResponse] = None

    model_config = ConfigDict(from_attributes=True)

