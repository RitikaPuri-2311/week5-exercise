import pytest
from src.movie import Movie


def test_movie_creation():
    movie = Movie(1, "Interstellar", "Sci-Fi", 9.0)

    assert movie.movie_id == 1
    assert movie.title == "Interstellar"
    assert movie.genre == "Sci-Fi"
    assert movie.rating == 9.0
    assert movie.watched is False


def test_rating_setter_valid():
    movie = Movie(1, "Dune", "Sci-Fi", 8.5)

    movie.rating = 7.5
    assert movie.rating == 7.5


def test_rating_setter_invalid_low():
    movie = Movie(1, "Dune", "Sci-Fi", 8.5)

    with pytest.raises(ValueError):
        movie.rating = -1


def test_rating_setter_invalid_high():
    movie = Movie(1, "Dune", "Sci-Fi", 8.5)

    with pytest.raises(ValueError):
        movie.rating = 11


def test_mark_watched():
    movie = Movie(1, "Titanic", "Romance", 7.5)

    movie.mark_watched()

    assert movie.watched is True


def test_to_dict():
    movie = Movie(1, "Inception", "Thriller", 9.2, True)

    data = movie.to_dict()

    assert data == {
        "movie_id": 1,
        "title": "Inception",
        "genre": "Thriller",
        "rating": 9.2,
        "watched": True
    }


def test_repr():
    movie = Movie(1, "Interstellar", "Sci-Fi", 9.0)

    assert repr(movie) == "Movie(1, Interstellar, Sci-Fi, 9.0)"