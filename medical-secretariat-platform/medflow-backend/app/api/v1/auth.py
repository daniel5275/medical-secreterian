from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from ...core.database import get_db
from ...core.security import create_access_token, create_refresh_token
from ...schemas.user import LoginRequest, RegisterRequest, UserResponse
from ...schemas.token import Token
from ...services.auth_service import authenticate_user, register_user
from ..deps import get_current_user
from ...models.user import User

router = APIRouter()


@router.post("/login", response_model=dict)
async def login(login_data: LoginRequest, db: AsyncSession = Depends(get_db)):
    user = await authenticate_user(db, login_data)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou mot de passe incorrect."
        )

    access_token = create_access_token({"sub": str(user.id), "email": user.email, "role": user.role})
    refresh_token = create_refresh_token({"sub": str(user.id)})

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "email": user.email,
            "full_name": user.full_name,
            "phone": user.phone,
            "role": user.role,
        }
    }


@router.post("/register", response_model=dict)
async def register(register_data: RegisterRequest, db: AsyncSession = Depends(get_db)):
    user = await register_user(db, register_data)
    access_token = create_access_token({"sub": str(user.id), "email": user.email, "role": user.role})
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "email": user.email,
            "full_name": user.full_name,
            "role": user.role,
        }
    }


@router.post("/refresh", response_model=dict)
async def refresh_token_endpoint(refresh_token: str):
    from ...core.security import decode_token
    payload = decode_token(refresh_token)
    if not payload or payload.get("type") != "refresh":
        raise HTTPException(status_code=401, detail="Refresh token invalide.")
    user_id = payload.get("sub")
    access_token = create_access_token({"sub": str(user_id)})
    return {"access_token": access_token, "token_type": "bearer"}


@router.post("/logout")
async def logout():
    return {"message": "Déconnexion réussie."}


@router.get("/me", response_model=UserResponse)
async def get_me(current_user: User = Depends(get_current_user)):
    return current_user
