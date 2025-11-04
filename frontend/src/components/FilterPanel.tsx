import { useState } from 'react';
import { Genre, MovieFilters } from '../types';
import { ChevronDownIcon } from '@heroicons/react/24/outline';

interface FilterPanelProps {
  genres: Genre[];
  filters: MovieFilters;
  onFilterChange: (filters: Partial<MovieFilters>) => void;
}

const FilterPanel: React.FC<FilterPanelProps> = ({ genres, filters, onFilterChange }) => {
  const [isExpanded, setIsExpanded] = useState(false);

  const currentYear = new Date().getFullYear();
  const years = Array.from({ length: 50 }, (_, i) => currentYear - i);

  const handleGenreChange = (genreId: string) => {
    onFilterChange({ genre: genreId || undefined });
  };

  const handleYearChange = (year: string) => {
    onFilterChange({ release_year: year ? parseInt(year) : undefined });
  };

  const handleRatingChange = (rating: string) => {
    onFilterChange({ min_rating: rating ? parseFloat(rating) : undefined });
  };

  const clearFilters = () => {
    onFilterChange({
      genre: undefined,
      release_year: undefined,
      min_rating: undefined,
    });
  };

  const hasActiveFilters = filters.genre || filters.release_year || filters.min_rating;

  return (
    <div className="bg-white rounded-lg shadow-sm border p-4">
      <div className="flex items-center justify-between">
        <h3 className="text-lg font-semibold text-gray-900">Filters</h3>
        <div className="flex items-center space-x-2">
          {hasActiveFilters && (
            <button
              onClick={clearFilters}
              className="text-sm text-blue-600 hover:text-blue-800"
            >
              Clear all
            </button>
          )}
          <button
            onClick={() => setIsExpanded(!isExpanded)}
            className="flex items-center text-gray-600 hover:text-gray-800"
          >
            <ChevronDownIcon 
              className={`w-5 h-5 transition-transform ${isExpanded ? 'rotate-180' : ''}`} 
            />
          </button>
        </div>
      </div>

      {isExpanded && (
        <div className="mt-4 grid grid-cols-1 md:grid-cols-3 gap-4">
          {/* Genre Filter */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Genre
            </label>
            <select
              value={filters.genre || ''}
              onChange={(e) => handleGenreChange(e.target.value)}
              className="input w-full"
            >
              <option value="">All Genres</option>
              {genres.map((genre) => (
                <option key={genre.id} value={genre.name}>
                  {genre.name}
                </option>
              ))}
            </select>
          </div>

          {/* Year Filter */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Release Year
            </label>
            <select
              value={filters.release_year || ''}
              onChange={(e) => handleYearChange(e.target.value)}
              className="input w-full"
            >
              <option value="">All Years</option>
              {years.map((year) => (
                <option key={year} value={year}>
                  {year}
                </option>
              ))}
            </select>
          </div>

          {/* Rating Filter */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Minimum Rating
            </label>
            <select
              value={filters.min_rating || ''}
              onChange={(e) => handleRatingChange(e.target.value)}
              className="input w-full"
            >
              <option value="">Any Rating</option>
              <option value="7">7.0+</option>
              <option value="8">8.0+</option>
              <option value="9">9.0+</option>
            </select>
          </div>
        </div>
      )}
    </div>
  );
};

export default FilterPanel;