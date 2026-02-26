"""
API v1 Router
Main router that includes all API endpoints
"""

from fastapi import APIRouter

from app.api.v1.endpoints import reports, health, users

api_router = APIRouter()

# Include endpoint routers
api_router.include_router(health.router, prefix="/health", tags=["health"])
api_router.include_router(reports.router, prefix="/reports", tags=["reports"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
