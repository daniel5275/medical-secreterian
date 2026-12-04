import os
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base
from .config import settings

DATABASE_URL = os.getenv("DATABASE_URL", settings.DATABASE_URL)

if not DATABASE_URL.startswith("postgresql"):
    raise RuntimeError(
        "PostgreSQL is required for this backend. Set DATABASE_URL to a postgresql+asyncpg URL."
    )

try:
    import asyncpg  # noqa: F401
except ImportError as exc:
    raise RuntimeError(
        "The PostgreSQL async driver 'asyncpg' is required. Install it with pip install asyncpg."
    ) from exc

engine = create_async_engine(DATABASE_URL, echo=False, future=True)

AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)

Base = declarative_base()


async def get_db() -> AsyncSession:
    async with AsyncSessionLocal() as session:
        yield session


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
