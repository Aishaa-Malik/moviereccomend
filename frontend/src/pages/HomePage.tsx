import { useState, useEffect } from 'react';
import { useQuery } from 'react-query';
import { apiService } from '../services/api';
import { Movie, Genre, MovieFilters } from '../types';
import MovieCard from '../components/MovieCard';
import SearchBar from '../components/SearchBar';
import FilterPanel from '../components/FilterPanel';
import Pagination from '../components/Pagination';

const HomePage = () => {
  const [filters, setFilters] = useState<MovieFilters>({
    page: 1,
    per_page: 12,
  });

  const { data: moviesData, isLoading: moviesLoading, error: moviesError } = useQuery(
    ['movies', filters],
    () => apiService.getMovies(filters),
    {
      keepPreviousData: true,
    }
  );

  const { data: genresData } = useQuery(
    'genres',
    () => apiService.getGenres(1, 50)
  );

  const handleSearch = (searchTerm: string) => {
    setFilters(prev => ({
      ...prev,
      search: searchTerm || undefined,
      page: 1,
    }));
  };

  const handleFilterChange = (newFilters: Partial<MovieFilters>) => {
    setFilters(prev => ({
      ...prev,
      ...newFilters,
      page: 1,
    }));
  };

  const handlePageChange = (page: number) => {
    setFilters(prev => ({ ...prev, page }));
  };

  if (moviesError) {
    return (
      <div className="text-center py-12">
        <h2 className="text-2xl font-bold text-gray-900 mb-4">Error Loading Movies</h2>
        <p className="text-gray-600">Please try again later.</p>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="text-center">
        <h1 className="text-4xl font-bold text-gray-900 mb-4">
          Discover Amazing Movies
        </h1>
        <p className="text-lg text-gray-600 max-w-2xl mx-auto">
          Explore our vast collection of movies, find your favorites, and discover new gems.
        </p>
      </div>

      {/* Search Bar */}
      <SearchBar onSearch={handleSearch} />

      {/* Filter Panel */}
      <FilterPanel
        genres={genresData?.genres || []}
        filters={filters}
        onFilterChange={handleFilterChange}
      />

      {/* Movies Grid */}
      {moviesLoading ? (
        <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
          {Array.from({ length: 12 }).map((_, index) => (
            <div key={index} className="animate-pulse">
              <div className="bg-gray-300 aspect-[2/3] rounded-lg mb-4"></div>
              <div className="h-4 bg-gray-300 rounded mb-2"></div>
              <div className="h-3 bg-gray-300 rounded w-2/3"></div>
            </div>
          ))}
        </div>
      ) : (
        <>
          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
            {moviesData?.movies.map((movie) => (
              <MovieCard key={movie.id} movie={movie} />
            ))}
          </div>

          {moviesData?.movies.length === 0 && (
            <div className="text-center py-12">
              <h3 className="text-xl font-semibold text-gray-900 mb-2">
                No movies found
              </h3>
              <p className="text-gray-600">
                Try adjusting your search or filter criteria.
              </p>
            </div>
          )}

          {/* Pagination */}
          {moviesData && moviesData.total > moviesData.per_page && (
            <Pagination
              currentPage={moviesData.page}
              totalPages={Math.ceil(moviesData.total / moviesData.per_page)}
              onPageChange={handlePageChange}
            />
          )}
        </>
      )}
    </div>
  );
};

export default HomePage;