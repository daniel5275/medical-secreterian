import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv

load_dotenv()

from .core.database import init_db
from .api.v1 import api_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Auto initialize database tables
    try:
        await init_db()
        print("✅ Base de données MedFlow initialisée avec succès.")
    except Exception as e:
        print(f"⚠️ Initialisation DB : {e}")
    yield


app = FastAPI(
    title="MedFlow API - Smart Medical Secretariat",
    description="Backend FastAPI system for MedFlow platform with PostgreSQL, MinIO, JWT, and AI workflows.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/health", tags=["system"])
def health_check():
    return {
        "status": "online",
        "service": "MedFlow Backend",
        "version": "1.0.0",
        "timestamp": "2026-08-04"
    }


app.include_router(api_router, prefix="/api/v1")
