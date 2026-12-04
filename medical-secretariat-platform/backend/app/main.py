from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.database import engine, get_db, Base
from app import models

# Créer les tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Medical Secretariat Platform")

@app.get("/")
def root():
    return {"message": "Medical Secretariat Platform API"}

@app.get("/health")
def health_check(db: Session = Depends(get_db)):
    try:
        # Test connection DB
        db.execute("SELECT 1")
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        return {"status": "unhealthy", "database": "error", "error": str(e)}
