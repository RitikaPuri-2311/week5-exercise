from src.movie import Movie
from src.generators import (
    unwatched_movies,
    high_rated_movies,
    all_recommendations
)


def test_unwatched_movies():
    movies = [
        Movie(1, "A", "Sci-Fi", 9.0, watched=False),
        Movie(2, "B", "Drama", 7.0, watched=True),
        Movie(3, "C", "Action", 8.5, watched=False)
    ]

    result = list(unwatched_movies(movies))

    assert len(result) == 2
    assert result[0].title == "A"
    assert result[1].title == "C"


def test_high_rated_movies():
    movies = [
        Movie(1, "A", "Sci-Fi", 9.0),
        Movie(2, "B", "Drama", 7.0),
        Movie(3, "C", "Action", 8.0)
    ]

    result = list(high_rated_movies(movies))

    assert len(result) == 2
    assert result[0].title == "A"
    assert result[1].title == "C"


def test_all_recommendations():
    movies = [
        Movie(1, "A", "Sci-Fi", 9.0),
        Movie(2, "B", "Drama", 7.0),
        Movie(3, "C", "Action", 8.5)
    ]

    result = list(all_recommendations(movies))

    assert len(result) == 2
    assert all(m.rating >= 8 for m in result)


def test_generator_lazy_evaluation():
    # generator should not execute immediately
    movies = [
        Movie(1, "A", "Sci-Fi", 9.0),
        Movie(2, "B", "Drama", 7.0)
    ]

    gen = high_rated_movies(movies)

    # generator object exists
    assert gen is not None

    # actual execution happens only when iterated
    result = list(gen)

    assert len(result) == 1