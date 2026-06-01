"""
file_handler.py

Concepts Covered:
- JSON
- CSV
- pathlib
"""

import json
import csv

from pathlib import Path

from src.movie import Movie


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

DATA_DIR.mkdir(exist_ok=True)

def save_movies_json(
    movies: list[Movie]
):

    path = DATA_DIR / "movies.json"

    with open(
        path,
        "w"
    ) as file:

        json.dump(
            [
                movie.to_dict()
                for movie in movies
            ],
            file,
            indent=4
        )


def load_movies_json():

    path = DATA_DIR / "movies.json"

    if not path.exists():

        return []

    with open(
        path,
        "r"
    ) as file:

        return json.load(file)


def export_movies_csv(
    movies: list[Movie]
):

    path = DATA_DIR / "movies.csv"

    with open(
        path,
        "w",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "movie_id",
                "title",
                "genre",
                "rating",
                "watched"
            ]
        )

        writer.writeheader()

        for movie in movies:

            writer.writerow(
                movie.to_dict()
            )


def read_movies_csv():

    path = DATA_DIR / "movies.csv"

    if not path.exists():

        return []

    with open(
        path,
        "r"
    ) as file:

        reader = csv.DictReader(
            file
        )

        return list(reader)