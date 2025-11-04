"""
Actor model for the Movie Explorer API.
"""

from sqlalchemy import Column, Integer, String, Date, Text, Table, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

# Association table for many-to-many relationship between movies and actors
movie_actor_association = Table(
    'movie_actors',
    Base.metadata,
    Column('movie_id', Integer, ForeignKey('movies.id'), primary_key=True),
    Column('actor_id', Integer, ForeignKey('actors.id'), primary_key=True)
)


class Actor(Base):
    """
    Actor model representing movie actors.
    """
    __tablename__ = "actors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False, index=True)
    birth_date = Column(Date)
    nationality = Column(String(100))
    biography = Column(Text)
    image_url = Column(String(500))

    # Many-to-many relationship with movies
    movies = relationship("Movie", secondary=movie_actor_association, back_populates="actors")

    def __repr__(self):
        return f"<Actor(id={self.id}, name='{self.name}')>"