from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from ...core.database import get_db
from ...models.document import Document
from ...schemas.document import DocumentResponse, DocumentUpdateStatus
from ...services.storage_service import upload_file
from ..deps import get_current_user

router = APIRouter()


@router.post("/upload", response_model=DocumentResponse)
async def upload_document(
    patient_id: int = Form(...),
    type: str = Form(...),  # prescription, certificate, analysis, other
    doctor_id: Optional[int] = Form(None),
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db)
):
    contents = await file.read()
    file_name = f"patient_{patient_id}_{file.filename}"
    file_url = await upload_file(file_name, contents, file.content_type)

    doc = Document(
        patient_id=patient_id,
        doctor_id=doctor_id,
        type=type,
        file_url=file_url,
        status="pending"
    )
    db.add(doc)
    await db.commit()
    await db.refresh(doc)
    return doc


@router.get("/patient/{patient_id}", response_model=List[DocumentResponse])
async def get_patient_documents(patient_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Document)
        .where(Document.patient_id == patient_id)
        .order_by(Document.created_at.desc())
    )
    return result.scalars().all()


@router.put("/{id}/status", response_model=DocumentResponse)
async def update_document_status(
    id: int,
    status_in: DocumentUpdateStatus,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Document).where(Document.id == id))
    doc = result.scalars().first()
    if not doc:
        raise HTTPException(status_code=404, detail="Document non trouvé.")
    doc.status = status_in.status
    await db.commit()
    await db.refresh(doc)
    return doc


@router.get("/{id}/download")
async def download_document(id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Document).where(Document.id == id))
    doc = result.scalars().first()
    if not doc:
        raise HTTPException(status_code=404, detail="Document non trouvé.")
    return {"file_url": doc.file_url, "type": doc.type, "status": doc.status}
