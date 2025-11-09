"""Admin routes for FinGPT backend."""

from fastapi import APIRouter

router = APIRouter(prefix="/admin", tags=["admin"])

@router.get("/status")
def get_admin_status():

    return {"status": "active", "message": "Admin panel operational"}


logs_storage = []

@router.get("/logs")
def get_logs(limit: int = 100):

    return logs_storage[-limit:] if logs_storage else []

@router.post("/logs")
def add_log(log_data: dict):

    logs_storage.append(log_data)
    return {"status": "success"}