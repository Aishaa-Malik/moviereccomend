"""
Pydantic schemas for the Movie Explorer API.
"""

from .movie import MovieCreate, MovieUpdate, MovieResponse, MovieListResponse
from .actor import ActorCreate, ActorUpdate, ActorResponse, ActorListResponse
from .director import DirectorCreate, DirectorUpdate, DirectorResponse, DirectorListResponse
from .genre import GenreCreate, GenreUpdate, GenreResponse, GenreListResponse

__all__ = [
    "MovieCreate", "MovieUpdate", "MovieResponse", "MovieListResponse",
    "ActorCreate", "ActorUpdate", "ActorResponse", "ActorListResponse",
    "DirectorCreate", "DirectorUpdate", "DirectorResponse", "DirectorListResponse",
    "GenreCreate", "GenreUpdate", "GenreResponse", "GenreListResponse"
]