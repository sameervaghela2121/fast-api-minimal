"""Routes package.

This package contains all API route modules.
Each module defines endpoints for specific functionality.
"""

# Import routers for easy access
from .servco_routes import router as servco_router

__all__ = [
    "servco_router",
]
