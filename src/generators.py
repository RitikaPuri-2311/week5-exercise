"""
generators.py

Concepts Covered:
- yield
- yield from
- lazy evaluation
"""


from src.movie import Movie


def unwatched_movies(
    movies: list[Movie]
):

    for movie in movies:

        if not movie.watched:

            yield movie


def high_rated_movies(
    movies: list[Movie]
):

    for movie in movies:

        if movie.rating >= 8:

            yield movie


def all_recommendations(
    movies: list[Movie]
):

    yield from high_rated_movies(
        movies
    )