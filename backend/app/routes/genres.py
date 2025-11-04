"""
Genre API routes.
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, joinedload
from typing import Optional
from app.database import get_db
from app.models import Genre
from app.schemas import GenreCreate, GenreUpdate, GenreResponse, GenreListResponse

router = APIRouter(prefix="/genres", tags=["genres"])


@router.get("/", response_model=GenreListResponse)
def get_genres(
    page: int = Query(1, ge=1, description="Page number"),
    per_page: int = Query(10, ge=1, le=100, description="Items per page"),
    search: Optional[str] = Query(None, description="Search in genre names"),
    db: Session = Depends(get_db)
):
    """
    Get genres with optional search.
    """
    query = db.query(Genre).options(joinedload(Genre.movies))
    
    if search:
        query = query.filter(Genre.name.ilike(f"%{search}%"))
    
    # Get total count
    total = query.count()
    
    # Apply pagination
    genres = query.offset((page - 1) * per_page).limit(per_page).all()
    
    return GenreListResponse(
        genres=genres,
        total=total,
        page=page,
        per_page=per_page
    )


@router.get("/{genre_id}", response_model=GenreResponse)
def get_genre(genre_id: int, db: Session = Depends(get_db)):
    """
    Get a specific genre by ID.
    """
    genre = db.query(Genre).options(joinedload(Genre.movies)).filter(Genre.id == genre_id).first()
    
    if not genre:
        raise HTTPException(status_code=404, detail="Genre not found")
    
    return genre


@router.post("/", response_model=GenreResponse)
def create_genre(genre: GenreCreate, db: Session = Depends(get_db)):
    """
    Create a new genre.
    """
    # Check if genre already exists
    existing_genre = db.query(Genre).filter(Genre.name.ilike(genre.name)).first()
    if existing_genre:
        raise HTTPException(status_code=400, detail="Genre already exists")
    
    db_genre = Genre(**genre.dict())
    db.add(db_genre)
    db.commit()
    db.refresh(db_genre)
    
    return db_genre


@router.put("/{genre_id}", response_model=GenreResponse)
def update_genre(genre_id: int, genre_update: GenreUpdate, db: Session = Depends(get_db)):
    """
    Update a genre.
    """
    db_genre = db.query(Genre).filter(Genre.id == genre_id).first()
    if not db_genre:
        raise HTTPException(status_code=404, detail="Genre not found")
    
    update_data = genre_update.dict(exclude_unset=True)
    
    # Check if new name already exists
    if "name" in update_data:
        existing_genre = db.query(Genre).filter(
            Genre.name.ilike(update_data["name"]),
            Genre.id != genre_id
        ).first()
        if existing_genre:
            raise HTTPException(status_code=400, detail="Genre name already exists")
    
    for field, value in update_data.items():
        setattr(db_genre, field, value)
    
    db.commit()
    db.refresh(db_genre)
    
    return db_genre


@router.delete("/{genre_id}")
def delete_genre(genre_id: int, db: Session = Depends(get_db)):
    """
    Delete a genre.
    """
    db_genre = db.query(Genre).filter(Genre.id == genre_id).first()
    if not db_genre:
        raise HTTPException(status_code=404, detail="Genre not found")
    
    db.delete(db_genre)
    db.commit()
    
    return {"message": "Genre deleted successfully"}