export interface Genre {
  id: number;
  name: string;
  description?: string;
}

export interface Director {
  id: number;
  name: string;
  birth_date?: string;
  nationality?: string;
  biography?: string;
  image_url?: string;
  movies?: Movie[];
}

export interface Actor {
  id: number;
  name: string;
  birth_date?: string;
  nationality?: string;
  biography?: string;
  image_url?: string;
  movies?: Movie[];
}

export interface Movie {
  id: number;
  title: string;
  release_year: number;
  release_date?: string;
  duration_minutes?: number;
  plot_summary?: string;
  poster_url?: string;
  trailer_url?: string;
  rating?: number;
  budget?: number;
  box_office?: number;
  director: Director;
  actors: Actor[];
  genres: Genre[];
}

export interface MovieListResponse {
  movies: Movie[];
  total: number;
  page: number;
  per_page: number;
}

export interface ActorListResponse {
  actors: Actor[];
  total: number;
  page: number;
  per_page: number;
}

export interface DirectorListResponse {
  directors: Director[];
  total: number;
  page: number;
  per_page: number;
}

export interface GenreListResponse {
  genres: Genre[];
  total: number;
  page: number;
  per_page: number;
}

export interface MovieFilters {
  page?: number;
  per_page?: number;
  genre?: string;
  director?: string;
  actor?: string;
  release_year?: number;
  min_rating?: number;
  search?: string;
}