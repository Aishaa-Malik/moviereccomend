"""
Seed script to populate the database with sample movie data.
"""

import os
import sys
from datetime import date

# Add the current directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.database import engine, SessionLocal, Base
from app.models import Movie, Actor, Director, Genre

# Create tables
Base.metadata.create_all(bind=engine)

def seed_data():
    """Seed the database with sample data."""
    db = SessionLocal()
    
    try:
        # Check if data already exists
        if db.query(Movie).first():
            print("Database already contains data. Skipping seed.")
            return
        
        # Create Genres
        genres_data = [
            {"name": "Action", "description": "High-energy films with exciting sequences"},
            {"name": "Drama", "description": "Character-driven stories with emotional depth"},
            {"name": "Comedy", "description": "Films designed to entertain and amuse"},
            {"name": "Thriller", "description": "Suspenseful films that keep you on edge"},
            {"name": "Romance", "description": "Love stories and romantic relationships"},
            {"name": "Sci-Fi", "description": "Science fiction and futuristic themes"},
            {"name": "Horror", "description": "Films designed to frighten and create suspense"},
            {"name": "Adventure", "description": "Exciting journeys and quests"},
            {"name": "Crime", "description": "Stories involving criminal activities"},
            {"name": "Fantasy", "description": "Magical and supernatural elements"}
        ]
        
        genres = []
        for genre_data in genres_data:
            genre = Genre(**genre_data)
            db.add(genre)
            genres.append(genre)
        
        db.commit()
        
        # Create Directors
        directors_data = [
            {
                "name": "Christopher Nolan",
                "birth_date": date(1970, 7, 30),
                "nationality": "British",
                "biography": "Known for complex narratives and innovative filmmaking techniques.",
                "image_url": "https://example.com/nolan.jpg"
            },
            {
                "name": "Quentin Tarantino",
                "birth_date": date(1963, 3, 27),
                "nationality": "American",
                "biography": "Famous for nonlinear storylines and pop culture references.",
                "image_url": "https://example.com/tarantino.jpg"
            },
            {
                "name": "Steven Spielberg",
                "birth_date": date(1946, 12, 18),
                "nationality": "American",
                "biography": "One of the most influential filmmakers in cinema history.",
                "image_url": "https://example.com/spielberg.jpg"
            },
            {
                "name": "Martin Scorsese",
                "birth_date": date(1942, 11, 17),
                "nationality": "American",
                "biography": "Master of crime dramas and character studies.",
                "image_url": "https://example.com/scorsese.jpg"
            },
            {
                "name": "Denis Villeneuve",
                "birth_date": date(1967, 10, 3),
                "nationality": "Canadian",
                "biography": "Known for thoughtful science fiction and thriller films.",
                "image_url": "https://example.com/villeneuve.jpg"
            }
        ]
        
        directors = []
        for director_data in directors_data:
            director = Director(**director_data)
            db.add(director)
            directors.append(director)
        
        db.commit()
        
        # Create Actors
        actors_data = [
            {
                "name": "Leonardo DiCaprio",
                "birth_date": date(1974, 11, 11),
                "nationality": "American",
                "biography": "Academy Award-winning actor known for diverse roles.",
                "image_url": "https://example.com/dicaprio.jpg"
            },
            {
                "name": "Scarlett Johansson",
                "birth_date": date(1984, 11, 22),
                "nationality": "American",
                "biography": "Versatile actress known for both indie and blockbuster films.",
                "image_url": "https://example.com/johansson.jpg"
            },
            {
                "name": "Christian Bale",
                "birth_date": date(1974, 1, 30),
                "nationality": "British",
                "biography": "Method actor known for dramatic physical transformations.",
                "image_url": "https://example.com/bale.jpg"
            },
            {
                "name": "Marion Cotillard",
                "birth_date": date(1975, 9, 30),
                "nationality": "French",
                "biography": "Academy Award-winning French actress.",
                "image_url": "https://example.com/cotillard.jpg"
            },
            {
                "name": "Ryan Gosling",
                "birth_date": date(1980, 11, 12),
                "nationality": "Canadian",
                "biography": "Known for both dramatic and musical performances.",
                "image_url": "https://example.com/gosling.jpg"
            },
            {
                "name": "Amy Adams",
                "birth_date": date(1974, 8, 20),
                "nationality": "American",
                "biography": "Multiple Academy Award nominee known for versatile performances.",
                "image_url": "https://example.com/adams.jpg"
            }
        ]
        
        actors = []
        for actor_data in actors_data:
            actor = Actor(**actor_data)
            db.add(actor)
            actors.append(actor)
        
        db.commit()
        
        # Create Movies
        movies_data = [
            {
                "title": "Inception",
                "release_year": 2010,
                "release_date": date(2010, 7, 16),
                "duration_minutes": 148,
                "plot_summary": "A thief who steals corporate secrets through dream-sharing technology is given the inverse task of planting an idea into the mind of a C.E.O.",
                "poster_url": "https://encrypted-tbn3.gstatic.com/images?q=tbn:ANd9GcQovCe0H45fWwAtV31ajOdXRPTxSsMQgPIQ3lcZX_mAW0jXV3kH",
                "rating": 8.8,
                "director": directors[0],  # Nolan
                "actors": [actors[0], actors[3]],  # DiCaprio, Cotillard
                "genres": [genres[0], genres[5], genres[3]]  # Action, Sci-Fi, Thriller
            },
            {
                "title": "The Dark Knight",
                "release_year": 2008,
                "release_date": date(2008, 7, 18),
                "duration_minutes": 152,
                "plot_summary": "When the menace known as the Joker wreaks havoc and chaos on the people of Gotham, Batman must accept one of the greatest psychological and physical tests.",
                "poster_url": "https://media.timeout.com/images/132671/750/422/image.jpg",
                "rating": 9.0,
                "director": directors[0],  # Nolan
                "actors": [actors[2]],  # Bale
                "genres": [genres[0], genres[8], genres[3]]  # Action, Crime, Thriller
            },
            {
                "title": "Pulp Fiction",
                "release_year": 1994,
                "release_date": date(1994, 10, 14),
                "duration_minutes": 154,
                "plot_summary": "The lives of two mob hitmen, a boxer, a gangster and his wife intertwine in four tales of violence and redemption.",
                "poster_url": "https://assets-in.bmscdn.com/iedb/movies/images/mobile/thumbnail/xlarge/pulp-fiction-1994-et00036921-25-05-2017-01-28-25.jpg",
                "rating": 8.9,
                "director": directors[1],  # Tarantino
                "actors": [actors[0]],  # DiCaprio (placeholder)
                "genres": [genres[8], genres[1]]  # Crime, Drama
            },
            {
                "title": "Blade Runner 2049",
                "release_year": 2017,
                "release_date": date(2017, 10, 6),
                "duration_minutes": 164,
                "plot_summary": "A young blade runner's discovery of a long-buried secret leads him to track down former blade runner Rick Deckard.",
                "poster_url": "https://assets-in.bmscdn.com/iedb/movies/images/mobile/thumbnail/xlarge/pulp-fiction-1994-et00036921-25-05-2017-01-28-25.jpg",
                "rating": 8.0,
                "director": directors[4],  # Villeneuve
                "actors": [actors[4]],  # Gosling
                "genres": [genres[5], genres[3], genres[1]]  # Sci-Fi, Thriller, Drama
            },
            {
                "title": "Arrival",
                "release_year": 2016,
                "release_date": date(2016, 11, 11),
                "duration_minutes": 116,
                "plot_summary": "A linguist works with the military to communicate with alien lifeforms after twelve mysterious spacecraft appear around the world.",
                "poster_url": "https://assets-in.bmscdn.com/iedb/movies/images/mobile/thumbnail/xlarge/pulp-fiction-1994-et00036921-25-05-2017-01-28-25.jpg",
                "rating": 7.9,
                "director": directors[4],  # Villeneuve
                "actors": [actors[5]],  # Amy Adams
                "genres": [genres[5], genres[1], genres[3]]  # Sci-Fi, Drama, Thriller
            }
        ]
        
        for movie_data in movies_data:
            movie = Movie(
                title=movie_data["title"],
                release_year=movie_data["release_year"],
                release_date=movie_data["release_date"],
                duration_minutes=movie_data["duration_minutes"],
                plot_summary=movie_data["plot_summary"],
                poster_url=movie_data["poster_url"],
                rating=movie_data["rating"],
                director=movie_data["director"]
            )
            
            # Add actors and genres
            movie.actors = movie_data["actors"]
            movie.genres = movie_data["genres"]
            
            db.add(movie)
        
        db.commit()
        print("Database seeded successfully!")
        
    except Exception as e:
        print(f"Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    seed_data()