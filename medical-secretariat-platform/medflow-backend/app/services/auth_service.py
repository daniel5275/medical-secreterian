from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from fastapi import HTTPException, status
from ..models.user import User
from ..schemas.user import RegisterRequest, LoginRequest
from ..core.security import verify_password, get_password_hash, create_access_token, create_refresh_token


async def authenticate_user(db: AsyncSession, login_data: LoginRequest):
    result = await db.execute(select(User).where(User.email == login_data.email))
    user = result.scalars().first()
    if not user:
        return None
    if not verify_password(login_data.password, user.password_hash):
        return None
    return user


async def register_user(db: AsyncSession, register_data: RegisterRequest):
    result = await db.execute(select(User).where(User.email == register_data.email))
    existing_user = result.scalars().first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Un utilisateur avec cet email existe déjà.",
        )
    
    hashed_pwd = get_password_hash(register_data.password)
    new_user = User(
        email=register_data.email,
        password_hash=hashed_pwd,
        full_name=register_data.full_name,
        phone=register_data.phone,
        role=register_data.role,
        is_active=True
    )
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return new_user
