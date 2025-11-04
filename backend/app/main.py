"""
Main FastAPI application for the Movie Explorer API.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routes import movies_router, actors_router, directors_router, genres_router

# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI app with comprehensive documentation
app = FastAPI(
    title="Movie Explorer API",
    description="""
    A comprehensive Movie Explorer API that allows film enthusiasts to explore movies, actors, directors, and genres.
    
    ## Features
    
    * **Movies**: Browse, search, and filter movies by various criteria
    * **Actors**: Explore actors and their filmography
    * **Directors**: Discover directors and their works
    * **Genres**: Browse movies by genre
    
    ## Filtering Capabilities
    
    * Movies can be filtered by genre, director, actor, release year, and rating
    * Actors can be filtered by movies or genres they acted in
    * Full-text search available for titles and names
    
    ## Relationships
    
    * Movies belong to multiple genres (many-to-many)
    * Movies have multiple actors (many-to-many)
    * Movies have a single director (one-to-many)
    """,
    version="1.0.0",
    contact={
        "name": "Movie Explorer API",
        "email": "support@movieexplorer.com",
    },
    license_info={
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT",
    },
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],  # React dev servers
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(movies_router)
app.include_router(actors_router)
app.include_router(directors_router)
app.include_router(genres_router)


@app.get("/", tags=["root"])
def read_root():
    """
    Root endpoint providing API information.
    """
    return {
        "message": "Welcome to the Movie Explorer API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health", tags=["health"])
def health_check():
    """
    Health check endpoint.
    """
    return {"status": "healthy", "message": "Movie Explorer API is running"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)