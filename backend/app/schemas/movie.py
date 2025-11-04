"""
Pydantic schemas for Movie model.
"""

from pydantic import BaseModel
from typing import List, Optional
from datetime import date
from .actor import ActorResponse
from .director import DirectorResponse
from .genre import GenreResponse


class MovieBase(BaseModel):
    """Base schema for Movie."""
    title: str
    release_year: int
    release_date: Optional[date] = None
    duration_minutes: Optional[int] = None
    plot_summary: Optional[str] = None
    poster_url: Optional[str] = None
    trailer_url: Optional[str] = None
    rating: Optional[float] = 0.0
    budget: Optional[int] = None
    box_office: Optional[int] = None


class MovieCreate(MovieBase):
    """Schema for creating a new movie."""
    director_id: int
    actor_ids: Optional[List[int]] = []
    genre_ids: Optional[List[int]] = []


class MovieUpdate(BaseModel):
    """Schema for updating a movie."""
    title: Optional[str] = None
    release_year: Optional[int] = None
    release_date: Optional[date] = None
    duration_minutes: Optional[int] = None
    plot_summary: Optional[str] = None
    poster_url: Optional[str] = None
    trailer_url: Optional[str] = None
    rating: Optional[float] = None
    budget: Optional[int] = None
    box_office: Optional[int] = None
    director_id: Optional[int] = None
    actor_ids: Optional[List[int]] = None
    genre_ids: Optional[List[int]] = None


class MovieResponse(MovieBase):
    """Schema for movie response with relationships."""
    id: int
    director: DirectorResponse
    actors: List[ActorResponse] = []
    genres: List[GenreResponse] = []
    
    class Config:
        from_attributes = True


class MovieListResponse(BaseModel):
    """Schema for movie list response."""
    movies: List[MovieResponse]
    total: int
    page: int
    per_page: int