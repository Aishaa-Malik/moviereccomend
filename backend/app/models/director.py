"""
Director model for the Movie Explorer API.
"""

from sqlalchemy import Column, Integer, String, Date, Text
from sqlalchemy.orm import relationship
from app.database import Base


class Director(Base):
    """
    Director model representing movie directors.
    """
    __tablename__ = "directors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False, index=True)
    birth_date = Column(Date)
    nationality = Column(String(100))
    biography = Column(Text)
    image_url = Column(String(500))

    # One-to-many relationship with movies
    movies = relationship("Movie", back_populates="director")

    def __repr__(self):
        return f"<Director(id={self.id}, name='{self.name}')>"