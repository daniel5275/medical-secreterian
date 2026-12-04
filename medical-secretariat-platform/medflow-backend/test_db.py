import asyncio
from sqlalchemy.ext.asyncio import create_async_engine
from app.core.config import settings


async def test_connection():
    engine = create_async_engine(settings.DATABASE_URL)

    try:
        async with engine.connect():
            print("DATABASE CONNECTION OK")
    except Exception as e:
        print("DATABASE CONNECTION FAILED")
        print(type(e).__name__)
        print(e)
    finally:
        await engine.dispose()


asyncio.run(test_connection())