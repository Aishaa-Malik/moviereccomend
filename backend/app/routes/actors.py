"""
Actor API routes with filtering capabilities.
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, joinedload
from typing import List, Optional
from app.database import get_db
from app.models import Actor, Movie, Genre
from app.schemas import ActorCreate, ActorUpdate, ActorResponse, ActorListResponse

router = APIRouter(prefix="/actors", tags=["actors"])


@router.get("/", response_model=ActorListResponse)
def get_actors(
    page: int = Query(1, ge=1, description="Page number"),
    per_page: int = Query(10, ge=1, le=100, description="Items per page"),
    movie: Optional[str] = Query(None, description="Filter by movie title"),
    genre: Optional[str] = Query(None, description="Filter by genre"),
    search: Optional[str] = Query(None, description="Search in actor names"),
    db: Session = Depends(get_db)
):
    """
    Get actors with optional filtering by movies or genres they acted in.
    """
    query = db.query(Actor).options(joinedload(Actor.movies))
    
    # Apply filters
    if movie:
        query = query.join(Actor.movies).filter(Movie.title.ilike(f"%{movie}%"))
    
    if genre:
        query = query.join(Actor.movies).join(Movie.genres).filter(Genre.name.ilike(f"%{genre}%"))
    
    if search:
        query = query.filter(Actor.name.ilike(f"%{search}%"))
    
    # Get total count
    total = query.count()
    
    # Apply pagination
    actors = query.offset((page - 1) * per_page).limit(per_page).all()
    
    return ActorListResponse(
        actors=actors,
        total=total,
        page=page,
        per_page=per_page
    )


@router.get("/{actor_id}", response_model=ActorResponse)
def get_actor(actor_id: int, db: Session = Depends(get_db)):
    """
    Get a specific actor by ID.
    """
    actor = db.query(Actor).options(joinedload(Actor.movies)).filter(Actor.id == actor_id).first()
    
    if not actor:
        raise HTTPException(status_code=404, detail="Actor not found")
    
    return actor


@router.post("/", response_model=ActorResponse)
def create_actor(actor: ActorCreate, db: Session = Depends(get_db)):
    """
    Create a new actor.
    """
    db_actor = Actor(**actor.dict())
    db.add(db_actor)
    db.commit()
    db.refresh(db_actor)
    
    return db_actor


@router.put("/{actor_id}", response_model=ActorResponse)
def update_actor(actor_id: int, actor_update: ActorUpdate, db: Session = Depends(get_db)):
    """
    Update an actor.
    """
    db_actor = db.query(Actor).filter(Actor.id == actor_id).first()
    if not db_actor:
        raise HTTPException(status_code=404, detail="Actor not found")
    
    update_data = actor_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_actor, field, value)
    
    db.commit()
    db.refresh(db_actor)
    
    return db_actor


@router.delete("/{actor_id}")
def delete_actor(actor_id: int, db: Session = Depends(get_db)):
    """
    Delete an actor.
    """
    db_actor = db.query(Actor).filter(Actor.id == actor_id).first()
    if not db_actor:
        raise HTTPException(status_code=404, detail="Actor not found")
    
    db.delete(db_actor)
    db.commit()
    
    return {"message": "Actor deleted successfully"}