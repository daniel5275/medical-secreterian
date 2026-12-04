from typing import Optional
from datetime import datetime
from pydantic import BaseModel, ConfigDict


class DocumentBase(BaseModel):
    patient_id: int
    doctor_id: Optional[int] = None
    type: str  # prescription, certificate, analysis, other
    file_url: str
    status: str = "pending"


class DocumentCreate(DocumentBase):
    pass


class DocumentUpdateStatus(BaseModel):
    status: str  # pending, approved, rejected


class DocumentResponse(DocumentBase):
    id: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)

