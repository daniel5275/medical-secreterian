from fastapi import APIRouter
from .auth import router as auth_router
from .users import router as users_router
from .patients import router as patients_router
from .appointments import router as appointments_router
from .billing import router as billing_router
from .documents import router as documents_router
from .notifications import router as notifications_router
from .chatbot import router as chatbot_router
from .dashboard import router as dashboard_router

api_router = APIRouter()

api_router.include_router(auth_router, prefix="/auth", tags=["auth"])
api_router.include_router(users_router, prefix="/users", tags=["users"])
api_router.include_router(patients_router, prefix="/patients", tags=["patients"])
api_router.include_router(appointments_router, prefix="/appointments", tags=["appointments"])
api_router.include_router(billing_router, prefix="/billing", tags=["billing"])
api_router.include_router(documents_router, prefix="/documents", tags=["documents"])
api_router.include_router(notifications_router, prefix="/notifications", tags=["notifications"])
api_router.include_router(chatbot_router, prefix="/chatbot", tags=["chatbot"])
api_router.include_router(dashboard_router, prefix="/dashboard", tags=["dashboard"])
