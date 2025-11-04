import { useParams, Link } from 'react-router-dom';
import { useQuery } from 'react-query';
import { apiService } from '../services/api';
import { ArrowLeftIcon } from '@heroicons/react/24/solid';

const ActorDetailPage = () => {
  const { id } = useParams<{ id: string }>();
  const actorId = parseInt(id || '0');

  const { data: actor, isLoading, error } = useQuery(
    ['actor', actorId],
    () => apiService.getActor(actorId),
    {
      enabled: !!actorId,
    }
  );

  if (isLoading) {
    return (
      <div className="animate-pulse max-w-4xl mx-auto">
        <div className="h-8 bg-gray-300 rounded w-1/4 mb-6"></div>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          <div className="bg-gray-300 aspect-[3/4] rounded-lg"></div>
          <div className="md:col-span-2 space-y-4">
            <div className="h-8 bg-gray-300 rounded w-3/4"></div>
            <div className="h-4 bg-gray-300 rounded w-1/2"></div>
            <div className="h-20 bg-gray-300 rounded"></div>
          </div>
        </div>
      </div>
    );
  }

  if (error || !actor) {
    return (
      <div className="text-center py-12">
        <h2 className="text-2xl font-bold text-gray-900 mb-4">Actor Not Found</h2>
        <p className="text-gray-600 mb-4">The actor you're looking for doesn't exist.</p>
        <Link to="/" className="btn-primary">
          Back to Home
        </Link>
      </div>
    );
  }

  return (
    <div className="max-w-4xl mx-auto">
      {/* Back Button */}
      <Link
        to="/"
        className="inline-flex items-center text-gray-600 hover:text-gray-800 mb-6"
      >
        <ArrowLeftIcon className="w-4 h-4 mr-2" />
        Back to Movies
      </Link>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
        {/* Actor Photo */}
        <div className="md:col-span-1">
          <img
            src={actor.image_url || '/placeholder-person.svg'}
            alt={actor.name}
            className="w-full max-w-sm rounded-lg shadow-lg"
            onError={(e) => {
              const target = e.target as HTMLImageElement;
              target.src = '/placeholder-person.svg';
            }}
          />
        </div>

        {/* Actor Details */}
        <div className="md:col-span-2">
          <h1 className="text-4xl font-bold text-gray-900 mb-4">{actor.name}</h1>

          <div className="space-y-4 mb-6">
            {actor.birth_date && (
              <div>
                <span className="text-gray-600">Born:</span>
                <span className="ml-2 font-medium">
                  {new Date(actor.birth_date).toLocaleDateString('en-US', {
                    year: 'numeric',
                    month: 'long',
                    day: 'numeric',
                  })}
                </span>
              </div>
            )}

            {actor.nationality && (
              <div>
                <span className="text-gray-600">Nationality:</span>
                <span className="ml-2 font-medium">{actor.nationality}</span>
              </div>
            )}
          </div>

          {actor.biography && (
            <div className="mb-6">
              <h2 className="text-xl font-semibold text-gray-900 mb-2">Biography</h2>
              <p className="text-gray-700 leading-relaxed">{actor.biography}</p>
            </div>
          )}

          {/* Movies the actor has worked in */}
          <div>
            <h2 className="text-xl font-semibold text-gray-900 mb-4">Known For</h2>
            {actor.movies && actor.movies.length > 0 ? (
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                {actor.movies.map(movie => (
                  <Link 
                    to={`/movies/${movie.id}`} 
                    key={movie.id}
                    className="flex items-center p-3 border rounded-lg hover:bg-gray-50 transition-colors"
                  >
                    <img 
                      src={movie.poster_url || '/placeholder-movie.svg'} 
                      alt={movie.title}
                      className="w-12 h-16 object-cover rounded mr-3"
                      onError={(e) => {
                        const target = e.target as HTMLImageElement;
                        target.src = '/placeholder-movie.svg';
                      }}
                    />
                    <div>
                      <h3 className="font-medium text-gray-900">{movie.title}</h3>
                      <p className="text-sm text-gray-500">{movie.release_year}</p>
                    </div>
                  </Link>
                ))}
              </div>
            ) : (
              <p className="text-gray-600">No movies found for this actor.</p>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default ActorDetailPage;