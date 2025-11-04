import { useParams, Link } from 'react-router-dom';
import { useQuery } from 'react-query';
import { apiService } from '../services/api';
import { useFavorites } from '../hooks/useFavorites';
import { HeartIcon } from '@heroicons/react/24/outline';
import { HeartIcon as HeartSolidIcon, ArrowLeftIcon } from '@heroicons/react/24/solid';

const MovieDetailPage = () => {
  const { id } = useParams<{ id: string }>();
  const movieId = parseInt(id || '0');
  const { isFavorite, toggleFavorite } = useFavorites();

  const { data: movie, isLoading, error } = useQuery(
    ['movie', movieId],
    () => apiService.getMovie(movieId),
    {
      enabled: !!movieId,
    }
  );

  if (isLoading) {
    return (
      <div className="animate-pulse">
        <div className="h-8 bg-gray-300 rounded w-1/4 mb-6"></div>
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          <div className="bg-gray-300 aspect-[2/3] rounded-lg"></div>
          <div className="lg:col-span-2 space-y-4">
            <div className="h-8 bg-gray-300 rounded w-3/4"></div>
            <div className="h-4 bg-gray-300 rounded w-1/2"></div>
            <div className="h-20 bg-gray-300 rounded"></div>
          </div>
        </div>
      </div>
    );
  }

  if (error || !movie) {
    return (
      <div className="text-center py-12">
        <h2 className="text-2xl font-bold text-gray-900 mb-4">Movie Not Found</h2>
        <p className="text-gray-600 mb-4">The movie you're looking for doesn't exist.</p>
        <Link to="/" className="btn-primary">
          Back to Home
        </Link>
      </div>
    );
  }

  const favorite = isFavorite(movie.id);

  return (
    <div className="max-w-6xl mx-auto">
      {/* Back Button */}
      <Link
        to="/"
        className="inline-flex items-center text-gray-600 hover:text-gray-800 mb-6"
      >
        <ArrowLeftIcon className="w-4 h-4 mr-2" />
        Back to Movies
      </Link>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Movie Poster */}
        <div className="lg:col-span-1">
          <img
            src={movie.poster_url || '/placeholder-movie.svg'}
            alt={movie.title}
            className="w-full max-w-sm rounded-lg shadow-lg"
            onError={(e) => {
              const target = e.target as HTMLImageElement;
              target.src = '/placeholder-movie.svg';
            }}
          />
        </div>

        {/* Movie Details */}
        <div className="lg:col-span-2">
          <div className="flex items-start justify-between mb-4">
            <h1 className="text-4xl font-bold text-gray-900">{movie.title}</h1>
            <button
              onClick={() => toggleFavorite(movie.id)}
              className="p-2 rounded-full hover:bg-gray-100 transition-colors"
            >
              {favorite ? (
                <HeartSolidIcon className="w-8 h-8 text-red-500" />
              ) : (
                <HeartIcon className="w-8 h-8 text-gray-400" />
              )}
            </button>
          </div>

          <div className="space-y-4 mb-6">
            <div className="flex flex-wrap gap-4 text-sm text-gray-600">
              <span>{movie.release_year}</span>
              {movie.duration_minutes && (
                <span>{Math.floor(movie.duration_minutes / 60)}h {movie.duration_minutes % 60}m</span>
              )}
              {movie.rating && (
                <div className="flex items-center">
                  <span className="text-yellow-500 mr-1">★</span>
                  <span>{movie.rating.toFixed(1)}</span>
                </div>
              )}
            </div>

            <div className="flex flex-wrap gap-2">
              {movie.genres.map((genre) => (
                <span
                  key={genre.id}
                  className="px-3 py-1 bg-blue-100 text-blue-800 text-sm rounded-full"
                >
                  {genre.name}
                </span>
              ))}
            </div>
          </div>

          {movie.plot_summary && (
            <div className="mb-6">
              <h2 className="text-xl font-semibold text-gray-900 mb-2">Plot</h2>
              <p className="text-gray-700 leading-relaxed">{movie.plot_summary}</p>
            </div>
          )}

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {/* Director */}
            <div>
              <h3 className="text-lg font-semibold text-gray-900 mb-2">Director</h3>
              <Link
                to={`/director/${movie.director.id}`}
                className="flex items-center space-x-3 p-3 bg-gray-50 rounded-lg hover:bg-gray-100 transition-colors"
              >
                {movie.director.image_url && (
                  <img
                    src={movie.director.image_url}
                    alt={movie.director.name}
                    className="w-12 h-12 rounded-full object-cover"
                  />
                )}
                <div>
                  <p className="font-medium text-gray-900">{movie.director.name}</p>
                  {movie.director.nationality && (
                    <p className="text-sm text-gray-600">{movie.director.nationality}</p>
                  )}
                </div>
              </Link>
            </div>

            {/* Cast */}
            <div>
              <h3 className="text-lg font-semibold text-gray-900 mb-2">Cast</h3>
              <div className="space-y-2">
                {movie.actors.slice(0, 5).map((actor) => (
                  <Link
                    key={actor.id}
                    to={`/actor/${actor.id}`}
                    className="flex items-center space-x-3 p-2 rounded-lg hover:bg-gray-50 transition-colors"
                  >
                    {actor.image_url && (
                      <img
                        src={actor.image_url}
                        alt={actor.name}
                        className="w-10 h-10 rounded-full object-cover"
                      />
                    )}
                    <p className="font-medium text-gray-900">{actor.name}</p>
                  </Link>
                ))}
                {movie.actors.length > 5 && (
                  <p className="text-sm text-gray-600 pl-2">
                    +{movie.actors.length - 5} more actors
                  </p>
                )}
              </div>
            </div>
          </div>

          {/* Additional Info */}
          {(movie.budget || movie.box_office) && (
            <div className="mt-6 p-4 bg-gray-50 rounded-lg">
              <h3 className="text-lg font-semibold text-gray-900 mb-2">Box Office</h3>
              <div className="grid grid-cols-2 gap-4 text-sm">
                {movie.budget && (
                  <div>
                    <span className="text-gray-600">Budget:</span>
                    <span className="ml-2 font-medium">${movie.budget.toLocaleString()}</span>
                  </div>
                )}
                {movie.box_office && (
                  <div>
                    <span className="text-gray-600">Box Office:</span>
                    <span className="ml-2 font-medium">${movie.box_office.toLocaleString()}</span>
                  </div>
                )}
              </div>
            </div>
          )}

          {/* Trailer */}
          {movie.trailer_url && (
            <div className="mt-6">
              <a
                href={movie.trailer_url}
                target="_blank"
                rel="noopener noreferrer"
                className="btn-primary inline-flex items-center"
              >
                Watch Trailer
              </a>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default MovieDetailPage;