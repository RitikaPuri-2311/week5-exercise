import json
from src.movie import Movie
from src.file_handler import (
    save_movies_json,
    load_movies_json,
    export_movies_csv,
    read_movies_csv
)


def test_save_and_load_json(tmp_path, monkeypatch):
    # Redirect DATA_DIR to temporary folder
    monkeypatch.setattr("src.file_handler.DATA_DIR", tmp_path)

    movies = [
        Movie(1, "Interstellar", "Sci-Fi", 9.0),
        Movie(2, "Dune", "Sci-Fi", 8.5)
    ]

    save_movies_json(movies)

    file_path = tmp_path / "movies.json"
    assert file_path.exists()

    data = load_movies_json()
    assert isinstance(data, list)
    assert data[0]["title"] == "Interstellar"
    assert data[1]["title"] == "Dune"


def test_export_and_read_csv(tmp_path, monkeypatch):
    monkeypatch.setattr("src.file_handler.DATA_DIR", tmp_path)

    movies = [
        Movie(1, "Inception", "Thriller", 9.2),
        Movie(2, "Titanic", "Romance", 7.5)
    ]

    export_movies_csv(movies)

    file_path = tmp_path / "movies.csv"
    assert file_path.exists()

    data = read_movies_csv()
    data = list(data)

    assert len(data) == 2
    assert data[0]["title"] == "Inception"
    assert data[1]["genre"] == "Romance"
