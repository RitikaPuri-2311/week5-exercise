from src.movie import Movie
from src.movie_repository import MovieRepository


def test_add_movie():
    repo = MovieRepository()

    movie = Movie(1, "Interstellar", "Sci-Fi", 9.0)
    repo.add_movie(movie)

    assert len(repo.movies) == 1
    assert repo.movie_lookup[1].title == "Interstellar"
    assert "Sci-Fi" in repo.genres


def test_get_movie_by_int():
    repo = MovieRepository()

    movie = Movie(1, "Dune", "Sci-Fi", 8.5)
    repo.add_movie(movie)

    result = repo.get_movie(1)

    assert result.title == "Dune"


def test_get_movie_by_string():
    repo = MovieRepository()

    movie = Movie(2, "Titanic", "Romance", 7.5)
    repo.add_movie(movie)

    result = repo.get_movie("2")

    assert result.title == "Titanic"


def test_get_movie_not_found():
    repo = MovieRepository()

    result = repo.get_movie(999)

    assert result is None


def test_movie_summary():
    repo = MovieRepository()

    movie = Movie(3, "Inception", "Thriller", 9.2)

    summary = repo.movie_summary(movie)

    assert summary == (3, "Inception", 9.2)