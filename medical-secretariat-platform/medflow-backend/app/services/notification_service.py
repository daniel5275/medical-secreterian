from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from ..models.notification import Notification


async def create_notification(
    db: AsyncSession,
    user_id: int,
    type_str: str,
    title: str,
    message: str,
    channels: str = "mobile,email,chatbot",
    scheduled_date: str = None
) -> Notification:
    notif = Notification(
        user_id=user_id,
        type=type_str,
        title=title,
        message=message,
        channels=channels,
        scheduled_date=scheduled_date,
        is_read=False
    )
    db.add(notif)
    await db.commit()
    await db.refresh(notif)
    return notif


async def get_user_notifications(db: AsyncSession, user_id: int):
    result = await db.execute(
        select(Notification)
        .where(Notification.user_id == user_id)
        .order_by(Notification.created_at.desc())
    )
    return result.scalars().all()
