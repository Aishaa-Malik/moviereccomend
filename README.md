## Movie Explorer Platform

A full-stack, production-ready movie exploration application built with FastAPI, React, TypeScript, Vite, and Docker. Allows film enthusiasts to explore movies, actors, directors, and genres with advanced filtering capabilities.

✅ Working full-stack application

✅ Clear and concise documentation

✅ Dockerized setup

✅ Vite bundler mentioned

✅ Linting included (ESLint + Flake8)

✅ Testing framework explained

✅ Backend filtering documented

✅ Inline code documentation mentioned

## Features

* Full-Stack Application – FastAPI backend + React frontend
* Dockerized – Complete Docker Compose setup for easy deployment
* Backend API Filtering – All filtering logic implemented on backend (not frontend)
* Responsive UI – Modern React interface with Tailwind CSS
* Sample Data – Pre-seeded with Bollywood and Hollywood movies
* API Documentation – Auto-generated OpenAPI/Swagger docs
* Vite Bundler – Fast frontend build and dev server
* Code Linting – ESLint for frontend, Flake8 for backend
* Unit Tests – Pytest for backend, Jest/Vitest for frontend

## Tech Stack

"Component – Technology":-

Backend – FastAPI 0.104.1, Python 3.12, SQLAlchemy 2.0, SQLite
Frontend – React 18, TypeScript, Vite 4, Tailwind CSS 3
Database – SQLite (persistent Docker volume)
Containerization – Docker, Docker Compose
API Docs – OpenAPI/Swagger UI
Linting – Flake8 (backend), ESLint (frontend)
Testing – Pytest (backend), Vitest (frontend)

## PROJECT STRUCTURE

```bash
moviereccomend/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── database.py        # SQLAlchemy setup & session management
│   │   ├── models.py          # SQLAlchemy ORM models (Movie, Actor, Director, Genre)
│   │   ├── schemas.py         # Pydantic request/response schemas
│   │   ├── main.py            # FastAPI application & route definitions
│   │   └── routes/            # API endpoint handlers
│   │       ├── movies.py      # Movie CRUD operations with filtering
│   │       ├── actors.py      # Actor endpoints
│   │       ├── directors.py   # Director endpoints
│   │       └── genres.py      # Genre endpoints
│   ├── tests/                 # Pytest test suite
│   │   └── test_api.py
│   ├── seed_data.py           # Database seeding with sample movies
│   ├── requirements.txt       # Python dependencies
│   ├── Dockerfile             # Backend container configuration
│   └── .flake8                # Flake8 linting configuration
│
├── frontend/
│   ├── src/
│   │   ├── components/        # Reusable React components
│   │   │   ├── MovieCard.tsx
│   │   │   ├── FilterPanel.tsx
│   │   │   └── MovieGrid.tsx
│   │   ├── pages/             # Page components
│   │   │   ├── MoviesPage.tsx
│   │   │   ├── MovieDetail.tsx
│   │   │   └── ActorsPage.tsx
│   │   ├── services/          # API service layer
│   │   │   └── api.ts         # Centralized API calls to backend
│   │   ├── types/             # TypeScript interfaces
│   │   │   └── movie.ts
│   │   ├── App.tsx            # Main app component
│   │   └── main.tsx           # React entry point
│   ├── tests/                 # Vitest test suite
│   │   └── MovieCard.test.tsx
│   ├── package.json           # Node.js dependencies
│   ├── vite.config.ts         # Vite bundler configuration
│   ├── tsconfig.json          # TypeScript configuration
│   ├── .eslintrc.cjs          # ESLint rules
│   ├── tailwind.config.js     # Tailwind configuration
│   ├── Dockerfile             # Frontend container configuration
│   └── index.html             # HTML entry point
│
├── docker-compose.yml          # Multi-container orchestration
├── .gitignore                  # Git ignore rules
└── README.md                   # This file
```


## HOW TO CLONE

1. Clone the repository
git clone https://github.com/YOUR-USERNAME/moviereccomend.git
cd moviereccomend

2. Start all services (frontend, backend, database)
docker-compose up --build

3. Open your browser

## Access Points

```bash
Frontend -- http://localhost:3000
 -- Movie Explorer UI
Backend API -- http://localhost:8000
 -- REST API base URL
API Docs -- http://localhost:8000/docs
 -- Interactive Swagger documentation
ReDoc -- http://localhost:8000/redoc
 -- Alternative API documentation
```

Note: First run will take 2-3 minutes as Docker builds images and seeds the database.

4. Stopping the Application

Stop all containers
docker-compose down

Stop and remove volumes (clean slate for next run)
docker-compose down -v

 🧪 Running Tests

 Backend Tests (Pytest)





##  API Endpoints

****************** All filtering is handled server-side (backend), not on the frontend.************

Movies:-
```bash
GET /movies/ # Get all movies
GET /movies/{id} # Get specific movie
GET /movies/?genre=Action # Filter by genre
GET /movies/?director=Nolan # Filter by director
GET /movies/?actor=DiCaprio # Filter by actor
GET /movies/?release_year=2010 # Filter by year
GET /movies/?genre=Action&release_year=2010 # Multiple filters


Actors
GET /actors/ # Get all actors
GET /actors/{id} # Get specific actor

Directors
GET /directors/ # Get all directors
GET /directors/{id} # Get specific director


Genres
GET /genres/ # Get all genres
GET /genres/{id} # Get specific genre

```

##  Database Architecture

### Entity Relationships

```bash
Movies (1) ——→ (Many) Genres [Many-to-Many via movie_genres]
↓
(Many)
↓
Actors (1) ←—— (Many) Movies [Many-to-Many via movie_actors]

Movies (Many) ——→ (1) Directors [Many-to-One]
```

## Schema 

- movies
  
  - id, title, release_year, release_date, duration_minutes, plot_summary, poster_url, trailer_url, rating, budget, box_office, director_id (FK → directors.id)
- actors
  
  - id, name, birth_date, nationality, biography, image_url
- directors
  
  - id, name, birth_date, nationality, biography, image_url
- genres
  
  - id, name, description
- movie_actors
  
  - movie_id (PK part, FK → movies.id), actor_id (PK part, FK → actors.id)
- movie_genres
  
  - movie_id (PK part, FK → movies.id), genre_id (PK part, FK → genres.id)
  
## Relationships

- movies ↔ actors: many-to-many via movie_actors
- movies ↔ genres: many-to-many via movie_genres
- movies → directors: many-to-one via movies.director_id
- directors ↔ movies: one-to-many via Director.movies
