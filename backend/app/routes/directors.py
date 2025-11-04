"""
Director API routes.
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, joinedload
from typing import Optional
from app.database import get_db
from app.models import Director
from app.schemas import DirectorCreate, DirectorUpdate, DirectorResponse, DirectorListResponse

router = APIRouter(prefix="/directors", tags=["directors"])


@router.get("/", response_model=DirectorListResponse)
def get_directors(
    page: int = Query(1, ge=1, description="Page number"),
    per_page: int = Query(10, ge=1, le=100, description="Items per page"),
    search: Optional[str] = Query(None, description="Search in director names"),
    db: Session = Depends(get_db)
):
    """
    Get directors with optional search.
    """
    query = db.query(Director).options(joinedload(Director.movies))
    
    if search:
        query = query.filter(Director.name.ilike(f"%{search}%"))
    
    # Get total count
    total = query.count()
    
    # Apply pagination
    directors = query.offset((page - 1) * per_page).limit(per_page).all()
    
    return DirectorListResponse(
        directors=directors,
        total=total,
        page=page,
        per_page=per_page
    )


@router.get("/{director_id}", response_model=DirectorResponse)
def get_director(director_id: int, db: Session = Depends(get_db)):
    """
    Get a specific director by ID.
    """
    director = db.query(Director).options(joinedload(Director.movies)).filter(Director.id == director_id).first()
    
    if not director:
        raise HTTPException(status_code=404, detail="Director not found")
    
    return director


@router.post("/", response_model=DirectorResponse)
def create_director(director: DirectorCreate, db: Session = Depends(get_db)):
    """
    Create a new director.
    """
    db_director = Director(**director.dict())
    db.add(db_director)
    db.commit()
    db.refresh(db_director)
    
    return db_director


@router.put("/{director_id}", response_model=DirectorResponse)
def update_director(director_id: int, director_update: DirectorUpdate, db: Session = Depends(get_db)):
    """
    Update a director.
    """
    db_director = db.query(Director).filter(Director.id == director_id).first()
    if not db_director:
        raise HTTPException(status_code=404, detail="Director not found")
    
    update_data = director_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_director, field, value)
    
    db.commit()
    db.refresh(db_director)
    
    return db_director


@router.delete("/{director_id}")
def delete_director(director_id: int, db: Session = Depends(get_db)):
    """
    Delete a director.
    """
    db_director = db.query(Director).filter(Director.id == director_id).first()
    if not db_director:
        raise HTTPException(status_code=404, detail="Director not found")
    
    db.delete(db_director)
    db.commit()
    
    return {"message": "Director deleted successfully"}