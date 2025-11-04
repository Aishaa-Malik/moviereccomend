"""
API routes for the Movie Explorer API.
"""

from .movies import router as movies_router
from .actors import router as actors_router
from .directors import router as directors_router
from .genres import router as genres_router

__all__ = ["movies_router", "actors_router", "directors_router", "genres_router"]