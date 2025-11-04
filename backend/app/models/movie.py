"""
Movie model for the Movie Explorer API.
"""

from sqlalchemy import Column, Integer, String, Date, Text, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from .actor import movie_actor_association
from .genre import movie_genre_association


class Movie(Base):
    """
    Movie model representing movies with relationships to actors, directors, and genres.
    """
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(300), nullable=False, index=True)
    release_year = Column[int](Integer, nullable=False, index=True)
    release_date = Column(Date)
    duration_minutes = Column(Integer)
    plot_summary = Column(Text)
    poster_url = Column(String(500))
    trailer_url = Column(String(500))
    rating = Column(Float, default=0.0)
    budget = Column(Integer)
    box_office = Column(Integer)
    
    # Foreign key to director
    director_id = Column(Integer, ForeignKey("directors.id"), nullable=False)
    
    # Relationships
    director = relationship("Director", back_populates="movies")
    actors = relationship("Actor", secondary=movie_actor_association, back_populates="movies")
    genres = relationship("Genre", secondary=movie_genre_association, back_populates="movies")

    def __repr__(self):
        return f"<Movie(id={self.id}, title='{self.title}', year={self.release_year})>"