"""
Movie API routes with filtering capabilities.
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import and_, or_
from typing import List, Optional
from app.database import get_db
from app.models import Movie, Actor, Director, Genre
from app.schemas import MovieCreate, MovieUpdate, MovieResponse, MovieListResponse

router = APIRouter(prefix="/movies", tags=["movies"])


@router.get("/", response_model=MovieListResponse)
def get_movies(
    page: int = Query(1, ge=1, description="Page number"),
    per_page: int = Query(10, ge=1, le=100, description="Items per page"),
    genre: Optional[str] = Query(None, description="Filter by genre name"),
    director: Optional[str] = Query(None, description="Filter by director name"),
    actor: Optional[str] = Query(None, description="Filter by actor name"),
    release_year: Optional[int] = Query(None, description="Filter by release year"),
    min_rating: Optional[float] = Query(None, ge=0, le=10, description="Minimum rating"),
    search: Optional[str] = Query(None, description="Search in movie titles, director names, and actor names"),
    db: Session = Depends(get_db)
):
    """
    Get movies with optional filtering by genre, director, actor, release year, rating, and search.
    """
    query = db.query(Movie).options(
        joinedload(Movie.director),
        joinedload(Movie.actors),
        joinedload(Movie.genres)
    )
    
    # Apply filters
    if genre:
        query = query.join(Movie.genres).filter(Genre.name.ilike(f"%{genre}%"))
    
    if director:
        query = query.join(Movie.director).filter(Director.name.ilike(f"%{director}%"))
    
    if actor:
        query = query.join(Movie.actors).filter(Actor.name.ilike(f"%{actor}%"))
    
    if release_year:
        query = query.filter(Movie.release_year == release_year)
    
    if min_rating is not None:
        query = query.filter(Movie.rating >= min_rating)
    
    if search:
        # Search across movie titles, director names, and actor names
        search_filter = or_(
            Movie.title.ilike(f"%{search}%"),
            Movie.director.has(Director.name.ilike(f"%{search}%")),
            Movie.actors.any(Actor.name.ilike(f"%{search}%"))
        )
        query = query.filter(search_filter)
    
    # Get total count
    total = query.count()
    
    # Apply pagination
    movies = query.offset((page - 1) * per_page).limit(per_page).all()
    
    return MovieListResponse(
        movies=movies,
        total=total,
        page=page,
        per_page=per_page
    )


@router.get("/{movie_id}", response_model=MovieResponse)
def get_movie(movie_id: int, db: Session = Depends(get_db)):
    """
    Get a specific movie by ID with all relationships.
    """
    movie = db.query(Movie).options(
        joinedload(Movie.director),
        joinedload(Movie.actors),
        joinedload(Movie.genres)
    ).filter(Movie.id == movie_id).first()
    
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    
    return movie


@router.post("/", response_model=MovieResponse)
def create_movie(movie: MovieCreate, db: Session = Depends(get_db)):
    """
    Create a new movie.
    """
    # Verify director exists
    director = db.query(Director).filter(Director.id == movie.director_id).first()
    if not director:
        raise HTTPException(status_code=404, detail="Director not found")
    
    # Create movie
    db_movie = Movie(
        title=movie.title,
        release_year=movie.release_year,
        release_date=movie.release_date,
        duration_minutes=movie.duration_minutes,
        plot_summary=movie.plot_summary,
        poster_url=movie.poster_url,
        trailer_url=movie.trailer_url,
        rating=movie.rating,
        budget=movie.budget,
        box_office=movie.box_office,
        director_id=movie.director_id
    )
    
    # Add actors if provided
    if movie.actor_ids:
        actors = db.query(Actor).filter(Actor.id.in_(movie.actor_ids)).all()
        db_movie.actors = actors
    
    # Add genres if provided
    if movie.genre_ids:
        genres = db.query(Genre).filter(Genre.id.in_(movie.genre_ids)).all()
        db_movie.genres = genres
    
    db.add(db_movie)
    db.commit()
    db.refresh(db_movie)
    
    return db_movie


@router.put("/{movie_id}", response_model=MovieResponse)
def update_movie(movie_id: int, movie_update: MovieUpdate, db: Session = Depends(get_db)):
    """
    Update a movie.
    """
    db_movie = db.query(Movie).filter(Movie.id == movie_id).first()
    if not db_movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    
    # Update fields
    update_data = movie_update.dict(exclude_unset=True)
    
    # Handle director update
    if "director_id" in update_data:
        director = db.query(Director).filter(Director.id == update_data["director_id"]).first()
        if not director:
            raise HTTPException(status_code=404, detail="Director not found")
    
    # Handle actors update
    if "actor_ids" in update_data:
        actors = db.query(Actor).filter(Actor.id.in_(update_data["actor_ids"])).all()
        db_movie.actors = actors
        del update_data["actor_ids"]
    
    # Handle genres update
    if "genre_ids" in update_data:
        genres = db.query(Genre).filter(Genre.id.in_(update_data["genre_ids"])).all()
        db_movie.genres = genres
        del update_data["genre_ids"]
    
    # Update other fields
    for field, value in update_data.items():
        setattr(db_movie, field, value)
    
    db.commit()
    db.refresh(db_movie)
    
    return db_movie


@router.delete("/{movie_id}")
def delete_movie(movie_id: int, db: Session = Depends(get_db)):
    """
    Delete a movie.
    """
    db_movie = db.query(Movie).filter(Movie.id == movie_id).first()
    if not db_movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    
    db.delete(db_movie)
    db.commit()
    
    return {"message": "Movie deleted successfully"}