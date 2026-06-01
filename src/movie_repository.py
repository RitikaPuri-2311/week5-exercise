"""
movie_repository.py

Concepts Covered:
- List
- Dict
- Set
- Tuple
- Optional
- Union
"""

from typing import Optional
from typing import Union

from movie import Movie


class MovieRepository:

    def __init__(self):

        self.movies: list[Movie] = []

        self.movie_lookup: dict[
            int,
            Movie
        ] = {}

        self.genres: set[str] = set()

    def add_movie(
        self,
        movie: Movie
    ) -> None:

        self.movies.append(movie)

        self.movie_lookup[
            movie.movie_id
        ] = movie

        self.genres.add(
            movie.genre
        )

    def get_movie(
        self,
        movie_id: Union[int, str]
    ) -> Optional[Movie]:

        return self.movie_lookup.get(
            int(movie_id)
        )

    def movie_summary(
        self,
        movie: Movie
    ) -> tuple:

        return (
            movie.movie_id,
            movie.title,
            movie.rating
        )