"""
user.py

Concepts Covered:
- Inheritance
- Encapsulation
- Properties
- Type Hints
"""

from src.movie import Movie


class User:

    def __init__(
        self,
        username: str,
        password: str
    ):

        self.username = username

        # Encapsulation
        self._password = password

        self.movies: list[Movie] = []

    @property
    def password(self):

        return self._password

    def add_movie(
        self,
        movie: Movie
    ) -> None:

        self.movies.append(movie)

    def total_movies(self) -> int:

        return len(self.movies)


class PremiumUser(User):

    def recommend_movie(self) -> str:

        if not self.movies:
            return "No movies available"

        best_movie = max(
            self.movies,
            key=lambda movie: movie.rating
        )

        return best_movie.title