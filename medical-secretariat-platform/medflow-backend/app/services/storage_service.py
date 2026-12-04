import os
import shutil
from pathlib import Path
from ..core.config import settings

# MinIO client initialization with local fallback directory
MINIO_AVAILABLE = False
minio_client = None

try:
    from minio import Minio
    endpoint = settings.MINIO_ENDPOINT.replace("http://", "").replace("https://", "")
    minio_client = Minio(
        endpoint=endpoint,
        access_key=settings.MINIO_ACCESS_KEY,
        secret_key=settings.MINIO_SECRET_KEY,
        secure=False,
    )
    MINIO_AVAILABLE = True
except Exception:
    MINIO_AVAILABLE = False

LOCAL_STORAGE_DIR = Path("./uploads")
LOCAL_STORAGE_DIR.mkdir(exist_ok=True, parents=True)


async def upload_file(file_name: str, file_data: bytes, content_type: str = "application/pdf") -> str:
    """Uploads a file to MinIO bucket if available, otherwise stores locally."""
    if MINIO_AVAILABLE and minio_client is not None:
        try:
            import io
            bucket = settings.MINIO_BUCKET
            found = minio_client.bucket_exists(bucket)
            if not found:
                minio_client.make_bucket(bucket)
            
            data_stream = io.BytesIO(file_data)
            minio_client.put_object(
                bucket_name=bucket,
                object_name=file_name,
                data=data_stream,
                length=len(file_data),
                content_type=content_type
            )
            return f"http://{settings.MINIO_ENDPOINT}/{bucket}/{file_name}"
        except Exception:
            pass
    
    # Fallback to local storage
    file_path = LOCAL_STORAGE_DIR / file_name
    with open(file_path, "wb") as f:
        f.write(file_data)
    return f"/uploads/{file_name}"
