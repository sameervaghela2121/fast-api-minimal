"""API v1 router configuration.

This module sets up the main API router with placeholder routes for future expansion.
"""

from fastapi import APIRouter

from app.routes.servco_routes import router as servco_router
from app.core.logging import logger

api_router = APIRouter()

# Include routers with placeholder structure for future expansion
api_router.include_router(servco_router, prefix="/servco", tags=["servco"])


@api_router.get("/health")
async def health_check():
    """Health check endpoint.

    Returns:
        dict: Health status information.
    """
    logger.info("health_check_called")
    return {"status": "healthy", "version": "1.0.0"}
