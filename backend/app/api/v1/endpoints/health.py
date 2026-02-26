"""
Health Check Endpoints
"""

from fastapi import APIRouter

router = APIRouter()


@router.get("/status")
async def health_status():
    """Get health check status"""
    return {
        "status": "healthy",
        "service": "Medical Report Analyzer API",
        "version": "1.0.0"
    }


@router.get("/ready")
async def readiness():
    """Get readiness status"""
    return {
        "ready": True,
        "message": "Service is ready to accept requests"
    }
