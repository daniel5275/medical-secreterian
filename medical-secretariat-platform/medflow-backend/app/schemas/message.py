from typing import Optional, List, Dict, Any
from datetime import datetime
from pydantic import BaseModel, ConfigDict


class MessageBase(BaseModel):
    content: str
    receiver_id: Optional[int] = None
    appointment_id: Optional[int] = None
    type: str = "user"


class MessageCreate(MessageBase):
    sender_id: int


class MessageResponse(MessageBase):
    id: int
    sender_id: int
    is_read: bool
    created_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)



class ChatbotMessageRequest(BaseModel):
    user_id: int
    message: str
    context: Optional[dict] = None


class ChatbotActionRequest(BaseModel):
    action: str  # check_slots, request_certificate, check_balance, book_slot
    params: Optional[dict] = None


class ChatbotResponse(BaseModel):
    reply: str
    intent: str
    data: Optional[dict] = None
    suggested_actions: list[str] = []
