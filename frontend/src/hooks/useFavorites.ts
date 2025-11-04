import { useLocalStorage } from './useLocalStorage';
import { Movie } from '../types';

export function useFavorites() {
  const [favorites, setFavorites] = useLocalStorage<number[]>('movieFavorites', []);

  const addToFavorites = (movieId: number) => {
    setFavorites(prev => {
      if (!prev.includes(movieId)) {
        return [...prev, movieId];
      }
      return prev;
    });
  };

  const removeFromFavorites = (movieId: number) => {
    setFavorites(prev => prev.filter(id => id !== movieId));
  };

  const toggleFavorite = (movieId: number) => {
    if (favorites.includes(movieId)) {
      removeFromFavorites(movieId);
    } else {
      addToFavorites(movieId);
    }
  };

  const isFavorite = (movieId: number) => {
    return favorites.includes(movieId);
  };

  return {
    favorites,
    addToFavorites,
    removeFromFavorites,
    toggleFavorite,
    isFavorite,
  };
}