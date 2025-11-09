"""Metrics routes for FinGPT backend."""

from fastapi import APIRouter

router = APIRouter(prefix="/metrics", tags=["metrics"])

@router.get("/system")
def get_system_metrics():
    """Get system metrics."""
    return {"cpu_usage": "45%", "memory_usage": "60%", "uptime": "24h"}