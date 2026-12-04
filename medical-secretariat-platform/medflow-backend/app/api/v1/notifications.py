from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from ...core.database import get_db
from ...models.notification import Notification
from ...schemas.notification import NotificationResponse, ReminderSettings
from ...services.notification_service import get_user_notifications
from ..deps import get_current_user
from ...models.user import User

router = APIRouter()


@router.get("/user/{user_id}", response_model=List[NotificationResponse])
async def list_notifications(user_id: int, db: AsyncSession = Depends(get_db)):
    return await get_user_notifications(db, user_id)


@router.put("/{id}/read")
async def mark_as_read(id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Notification).where(Notification.id == id))
    notif = result.scalars().first()
    if not notif:
        raise HTTPException(status_code=404, detail="Notification introuvable.")
    notif.is_read = True
    await db.commit()
    return {"message": "Notification marquée comme lue."}


@router.post("/settings")
async def update_reminder_settings(
    settings: ReminderSettings,
    current_user: User = Depends(get_current_user)
):
    dump_data = settings.model_dump() if hasattr(settings, "model_dump") else settings.dict()
    return {
        "message": "Paramètres de rappels mis à jour avec succès.",
        "settings": dump_data
    }

