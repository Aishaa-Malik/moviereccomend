import { useQuery } from 'react-query';
import { Link } from 'react-router-dom';
import { useFavorites } from '../hooks/useFavorites';
import { apiService } from '../services/api';
import MovieCard from '../components/MovieCard';
import { HeartIcon } from '@heroicons/react/24/outline';

const FavoritesPage = () => {
  const { favorites } = useFavorites();

  // Fetch favorite movies
  const { data: favoriteMovies, isLoading } = useQuery(
    ['favoriteMovies', favorites],
    async () => {
      if (favorites.length === 0) return [];
      
      // Fetch each favorite movie individually
      const moviePromises = favorites.map(id => apiService.getMovie(id));
      const movies = await Promise.allSettled(moviePromises);
      
      // Filter out rejected promises and return successful ones
      return movies
        .filter((result): result is PromiseFulfilledResult<any> => result.status === 'fulfilled')
        .map(result => result.value);
    },
    {
      enabled: favorites.length > 0,
    }
  );

  if (favorites.length === 0) {
    return (
      <div className="text-center py-12">
        <HeartIcon className="w-16 h-16 text-gray-300 mx-auto mb-4" />
        <h2 className="text-2xl font-bold text-gray-900 mb-4">No Favorites Yet</h2>
        <p className="text-gray-600 mb-6">
          Start exploring movies and add them to your favorites by clicking the heart icon.
        </p>
        <Link to="/" className="btn-primary">
          Browse Movies
        </Link>
      </div>
    );
  }

  if (isLoading) {
    return (
      <div>
        <h1 className="text-3xl font-bold text-gray-900 mb-8">My Favorites</h1>
        <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
          {Array.from({ length: favorites.length }).map((_, index) => (
            <div key={index} className="animate-pulse">
              <div className="bg-gray-300 aspect-[2/3] rounded-lg mb-4"></div>
              <div className="h-4 bg-gray-300 rounded mb-2"></div>
              <div className="h-3 bg-gray-300 rounded w-2/3"></div>
            </div>
          ))}
        </div>
      </div>
    );
  }

  return (
    <div>
      <div className="flex items-center justify-between mb-8">
        <h1 className="text-3xl font-bold text-gray-900">My Favorites</h1>
        <p className="text-gray-600">
          {favoriteMovies?.length || 0} movie{(favoriteMovies?.length || 0) !== 1 ? 's' : ''}
        </p>
      </div>

      {favoriteMovies && favoriteMovies.length > 0 ? (
        <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
          {favoriteMovies.map((movie) => (
            <MovieCard key={movie.id} movie={movie} />
          ))}
        </div>
      ) : (
        <div className="text-center py-12">
          <p className="text-gray-600 mb-6">
            Some of your favorite movies couldn't be loaded.
          </p>
          <Link to="/" className="btn-primary">
            Browse Movies
          </Link>
        </div>
      )}
    </div>
  );
};

export default FavoritesPage;