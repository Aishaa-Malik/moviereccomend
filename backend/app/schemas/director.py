"""
Pydantic schemas for Director model.
"""

from pydantic import BaseModel
from typing import List, Optional
from datetime import date

class MovieInDirector(BaseModel):
    """Simplified Movie schema for embedding in Director responses."""
    id: int
    title: str
    release_year: int
    poster_url: Optional[str] = None

    class Config:
        from_attributes = True


class DirectorBase(BaseModel):
    """Base schema for Director."""
    name: str
    birth_date: Optional[date] = None
    nationality: Optional[str] = None
    biography: Optional[str] = None
    image_url: Optional[str] = None


class DirectorCreate(DirectorBase):
    """Schema for creating a new director."""
    pass


class DirectorUpdate(BaseModel):
    """Schema for updating a director."""
    name: Optional[str] = None
    birth_date: Optional[date] = None
    nationality: Optional[str] = None
    biography: Optional[str] = None
    image_url: Optional[str] = None


class DirectorResponse(DirectorBase):
    """Schema for director response."""
    id: int
    movies: List[MovieInDirector] = []
    
    class Config:
        from_attributes = True


class DirectorListResponse(BaseModel):
    """Schema for director list response."""
    directors: List[DirectorResponse]
    total: int
    page: int
    per_page: int