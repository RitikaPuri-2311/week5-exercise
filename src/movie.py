"""
movie.py

Movie class for Movie Watchlist Project.

Concepts Covered:
- Classes & Objects
- Constructor (__init__)
- Encapsulation
- Properties
- Type Hints
- Validation
- __repr__
"""

from typing import Any


class Movie:

    def __init__(
        self,
        movie_id: int,
        title: str,
        genre: str,
        rating: float,
        watched: bool = False
    ):

        self.movie_id = movie_id
        self.title = title
        self.genre = genre

        # Encapsulation
        self._rating = rating

        self.watched = watched

    @property
    def rating(self) -> float:
        return self._rating

    @rating.setter
    def rating(self, value: float):

        if not 0 <= value <= 10:
            raise ValueError(
                "Rating must be between 0 and 10"
            )

        self._rating = value

    def mark_watched(self) -> None:
        self.watched = True

    def to_dict(self) -> dict[str, Any]:

        return {
            "movie_id": self.movie_id,
            "title": self.title,
            "genre": self.genre,
            "rating": self.rating,
            "watched": self.watched
        }

    def __repr__(self):

        return (
            f"Movie("
            f"{self.movie_id}, "
            f"{self.title}, "
            f"{self.genre}, "
            f"{self.rating}"
            f")"
        )