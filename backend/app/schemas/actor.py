"""
Pydantic schemas for Actor model.
"""

from pydantic import BaseModel
from typing import List, Optional
from datetime import date
from typing import TYPE_CHECKING, List

# Import MovieResponse only when type checking to avoid circular imports
if TYPE_CHECKING:
    from .movie import MovieResponse


class ActorBase(BaseModel):
    """Base schema for Actor."""
    name: str
    birth_date: Optional[date] = None
    nationality: Optional[str] = None
    biography: Optional[str] = None
    image_url: Optional[str] = None


class ActorCreate(ActorBase):
    """Schema for creating a new actor."""
    pass


class ActorUpdate(BaseModel):
    """Schema for updating an actor."""
    name: Optional[str] = None
    birth_date: Optional[date] = None
    nationality: Optional[str] = None
    biography: Optional[str] = None
    image_url: Optional[str] = None


class MovieInActor(BaseModel):
    """Simplified Movie schema for use in ActorResponse to avoid circular imports."""
    id: int
    title: str
    release_year: int
    poster_url: Optional[str] = None
    
    class Config:
        from_attributes = True


class ActorResponse(ActorBase):
    """Schema for actor response."""
    id: int
    movies: List[MovieInActor] = []
    
    class Config:
        from_attributes = True


class ActorListResponse(BaseModel):
    """Schema for actor list response."""
    actors: List[ActorResponse]
    total: int
    page: int
    per_page: int