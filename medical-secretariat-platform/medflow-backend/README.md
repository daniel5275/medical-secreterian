# MedFlow Backend

Scaffold FastAPI backend for MedFlow project. Contains models, basic auth service stubs, and configuration.

Run (development):

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Configure `.env` with PostgreSQL and MinIO credentials before running.
