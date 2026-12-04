from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from ..models.message import Message
from ..models.user import User
from .ai_agent import MedFlowAIAgent


async def process_user_message(db: AsyncSession, user_id: int, message_text: str) -> dict:
    # 1. Save user message to DB
    user_msg = Message(
        sender_id=user_id,
        receiver_id=1,  # Secretary or system
        content=message_text,
        type="user",
        is_read=True
    )
    db.add(user_msg)
    await db.commit()

    # 2. Get user info
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalars().first()
    user_name = user.full_name if user else "Patient"

    # 3. Detect intent & generate AI response
    intent_info = MedFlowAIAgent.detect_intent(message_text)
    ai_response = MedFlowAIAgent.generate_ai_reply(intent_info["intent"], user_name=user_name)

    # 4. Save AI reply to DB
    ai_msg = Message(
        sender_id=1,  # System/AI
        receiver_id=user_id,
        content=ai_response["reply"],
        type="ai",
        is_read=True
    )
    db.add(ai_msg)
    await db.commit()

    return ai_response


async def get_conversation_history(db: AsyncSession, user_id: int):
    result = await db.execute(
        select(Message)
        .where((Message.sender_id == user_id) | (Message.receiver_id == user_id))
        .order_by(Message.created_at.asc())
    )
    return result.scalars().all()
