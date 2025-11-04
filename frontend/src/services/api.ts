import { 
  Movie, 
  Actor, 
  Director, 
  Genre, 
  MovieListResponse, 
  ActorListResponse, 
  DirectorListResponse, 
  GenreListResponse,
  MovieFilters 
} from '../types';

const API_BASE_URL = '/api';

class ApiService {
  private async request<T>(endpoint: string, options?: RequestInit): Promise<T> {
    const url = `${API_BASE_URL}${endpoint}`;
    const response = await fetch(url, {
      headers: {
        'Content-Type': 'application/json',
        ...options?.headers,
      },
      ...options,
    });

    if (!response.ok) {
      throw new Error(`API request failed: ${response.statusText}`);
    }

    return response.json();
  }

  // Movies
  async getMovies(filters: MovieFilters = {}): Promise<MovieListResponse> {
    const params = new URLSearchParams();
    Object.entries(filters).forEach(([key, value]) => {
      if (value !== undefined && value !== null) {
        params.append(key, value.toString());
      }
    });
    
    const queryString = params.toString();
    const endpoint = `/movies${queryString ? `?${queryString}` : ''}`;
    return this.request<MovieListResponse>(endpoint);
  }

  async getMovie(id: number): Promise<Movie> {
    return this.request<Movie>(`/movies/${id}`);
  }

  // Actors
  async getActors(page = 1, perPage = 20, search?: string): Promise<ActorListResponse> {
    const params = new URLSearchParams({
      page: page.toString(),
      per_page: perPage.toString(),
    });
    
    if (search) {
      params.append('search', search);
    }
    
    return this.request<ActorListResponse>(`/actors?${params.toString()}`);
  }

  async getActor(id: number): Promise<Actor> {
    return this.request<Actor>(`/actors/${id}`);
  }

  // Directors
  async getDirectors(page = 1, perPage = 20, search?: string): Promise<DirectorListResponse> {
    const params = new URLSearchParams({
      page: page.toString(),
      per_page: perPage.toString(),
    });
    
    if (search) {
      params.append('search', search);
    }
    
    return this.request<DirectorListResponse>(`/directors?${params.toString()}`);
  }

  async getDirector(id: number): Promise<Director> {
    return this.request<Director>(`/directors/${id}`);
  }

  // Genres
  async getGenres(page = 1, perPage = 50): Promise<GenreListResponse> {
    const params = new URLSearchParams({
      page: page.toString(),
      per_page: perPage.toString(),
    });
    
    return this.request<GenreListResponse>(`/genres?${params.toString()}`);
  }

  async getGenre(id: number): Promise<Genre> {
    return this.request<Genre>(`/genres/${id}`);
  }
}

export const apiService = new ApiService();