from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, ConfigDict


class NotificationBase(BaseModel):
    user_id: int
    type: str
    title: str
    message: str
    is_read: bool = False
    scheduled_date: Optional[str] = None
    channels: str = "mobile,email,chatbot"


class NotificationCreate(NotificationBase):
    pass


class NotificationResponse(NotificationBase):
    id: int
    created_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)



class ReminderSettings(BaseModel):
    j_minus_7: bool = True
    j_minus_2: bool = True
    j_minus_1: bool = True
    channels: list[str] = ["mobile", "email", "chatbot"]
