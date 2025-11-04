"""
Pydantic schemas for Genre model.
"""

from pydantic import BaseModel
from typing import List, Optional


class GenreBase(BaseModel):
    """Base schema for Genre."""
    name: str
    description: Optional[str] = None


class GenreCreate(GenreBase):
    """Schema for creating a new genre."""
    pass


class GenreUpdate(BaseModel):
    """Schema for updating a genre."""
    name: Optional[str] = None
    description: Optional[str] = None


class GenreResponse(GenreBase):
    """Schema for genre response."""
    id: int
    
    class Config:
        from_attributes = True


class GenreListResponse(BaseModel):
    """Schema for genre list response."""
    genres: List[GenreResponse]
    total: int
    page: int
    per_page: int