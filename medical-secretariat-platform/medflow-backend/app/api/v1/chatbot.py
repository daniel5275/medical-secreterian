from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from ...core.database import get_db
from ...schemas.message import ChatbotMessageRequest, ChatbotActionRequest, ChatbotResponse, MessageResponse
from ...services.chatbot_service import process_user_message, get_conversation_history
from ...services.ai_agent import MedFlowAIAgent

router = APIRouter()


@router.post("/message", response_model=ChatbotResponse)
async def send_chatbot_message(
    req: ChatbotMessageRequest,
    db: AsyncSession = Depends(get_db)
):
    response = await process_user_message(db, req.user_id, req.message)
    return ChatbotResponse(**response)


@router.get("/conversation/{user_id}", response_model=List[MessageResponse])
async def get_history(user_id: int, db: AsyncSession = Depends(get_db)):
    messages = await get_conversation_history(db, user_id)
    return messages


@router.post("/action", response_model=ChatbotResponse)
async def execute_ai_action(
    req: ChatbotActionRequest,
    db: AsyncSession = Depends(get_db)
):
    if req.action == "check_slots":
        reply = MedFlowAIAgent.generate_ai_reply("availability_check")
    elif req.action == "request_certificate":
        reply = MedFlowAIAgent.generate_ai_reply("document_request")
    elif req.action == "check_balance":
        reply = MedFlowAIAgent.generate_ai_reply("billing_inquiry")
    else:
        reply = MedFlowAIAgent.generate_ai_reply("appointment_booking")
    return ChatbotResponse(**reply)
