import { Link } from 'react-router-dom';
import { Movie } from '../types';
import { useFavorites } from '../hooks/useFavorites';
import { HeartIcon } from '@heroicons/react/24/outline';
import { HeartIcon as HeartSolidIcon } from '@heroicons/react/24/solid';

interface MovieCardProps {
  movie: Movie;
}

const MovieCard: React.FC<MovieCardProps> = ({ movie }) => {
  const { isFavorite, toggleFavorite } = useFavorites();
  const favorite = isFavorite(movie.id);

  const handleFavoriteClick = (e: React.MouseEvent) => {
    e.preventDefault();
    e.stopPropagation();
    toggleFavorite(movie.id);
  };

  return (
    <div className="card overflow-hidden hover:shadow-lg transition-shadow duration-300">
      <Link to={`/movie/${movie.id}`} className="block">
        <div className="relative">
          <img
            src={movie.poster_url || '/placeholder-movie.svg'}
            alt={movie.title}
            className="w-full h-64 object-cover rounded-lg mb-4"
            onError={(e) => {
              const target = e.target as HTMLImageElement;
              target.src = '/placeholder-movie.svg';
            }}
          />
          <button
            onClick={handleFavoriteClick}
            className="absolute top-2 right-2 p-2 bg-white/80 rounded-full hover:bg-white transition-colors"
          >
            {favorite ? (
              <HeartSolidIcon className="w-5 h-5 text-red-500" />
            ) : (
              <HeartIcon className="w-5 h-5 text-gray-600" />
            )}
          </button>
        </div>
        
        <div className="p-4">
          <h3 className="font-semibold text-lg text-gray-900 mb-2 line-clamp-2">
            {movie.title}
          </h3>
          
          <div className="space-y-1 text-sm text-gray-600">
            <p>{movie.release_year}</p>
            <p>Director: {movie.director.name}</p>
            
            {movie.rating && (
              <div className="flex items-center">
                <span className="text-yellow-500">★</span>
                <span className="ml-1">{movie.rating.toFixed(1)}</span>
              </div>
            )}
            
            <div className="flex flex-wrap gap-1 mt-2">
              {movie.genres.slice(0, 2).map((genre) => (
                <span
                  key={genre.id}
                  className="px-2 py-1 bg-gray-100 text-gray-700 text-xs rounded-full"
                >
                  {genre.name}
                </span>
              ))}
              {movie.genres.length > 2 && (
                <span className="px-2 py-1 bg-gray-100 text-gray-700 text-xs rounded-full">
                  +{movie.genres.length - 2}
                </span>
              )}
            </div>
          </div>
        </div>
      </Link>
    </div>
  );
};

export default MovieCard;