"""
main.py

Movie Watchlist Application

Concepts Demonstrated:
- OOP
- Inheritance
- JSON Handling
- CSV Handling
- Generators
- Decorators
"""

from movie import Movie
from user import PremiumUser

from movie_repository import MovieRepository

from file_handler import (
    save_movies_json,
    load_movies_json,
    export_movies_csv,
    read_movies_csv
)

from generators import (
    unwatched_movies,
    high_rated_movies
)

from decorators import (
    timer,
    expensive_recommendation
)


@timer
def main():

    print("\n===== MOVIE WATCHLIST =====\n")

    # Create User

    user = PremiumUser(
        "Ritika",
        "secret123"
    )

    print(
        f"Welcome {user.username}"
    )

    # Create Repository

    repository = MovieRepository()

    # Create Movies

    movie1 = Movie(
        1,
        "Interstellar",
        "Sci-Fi",
        9.0
    )

    movie2 = Movie(
        2,
        "Dune",
        "Sci-Fi",
        8.5
    )

    movie3 = Movie(
        3,
        "Titanic",
        "Romance",
        7.5
    )

    movie4 = Movie(
        4,
        "Inception",
        "Thriller",
        9.2,
        True
    )

    # Add Movies To User

    user.add_movie(movie1)
    user.add_movie(movie2)
    user.add_movie(movie3)
    user.add_movie(movie4)

    # Add Movies To Repository

    repository.add_movie(movie1)
    repository.add_movie(movie2)
    repository.add_movie(movie3)
    repository.add_movie(movie4)

    print("\nMovies Added Successfully\n")

    # Show Total Movies

    print(
        "Total Movies:",
        user.total_movies()
    )

    # Movie Summary Tuple

    print(
        "\nMovie Summary Tuple:"
    )

    print(
        repository.movie_summary(
            movie1
        )
    )

    # Set Demonstration

    print(
        "\nGenres Available:"
    )

    print(
        repository.genres
    )

    # Dictionary Demonstration

    print(
        "\nMovie Lookup:"
    )

    print(
        repository.movie_lookup
    )

    # Save JSON

    save_movies_json(
        repository.movies
    )

    print(
        "\nMovies Saved To JSON"
    )

    # Load JSON

    movies_data = (
        load_movies_json()
    )

    print(
        "\nLoaded JSON Data:"
    )

    print(
        movies_data
    )

    # Export CSV

    export_movies_csv(
        repository.movies
    )

    print(
        "\nMovies Exported To CSV"
    )

    # Read CSV

    csv_data = (
        read_movies_csv()
    )

    print(
        "\nCSV Data:"
    )

    print(
        csv_data
    )

    # Generator 1

    print(
        "\nUnwatched Movies:"
    )

    for movie in unwatched_movies(
        repository.movies
    ):

        print(
            movie.title
        )

    # Generator 2

    print(
        "\nHigh Rated Movies:"
    )

    for movie in high_rated_movies(
        repository.movies
    ):

        print(
            movie.title
        )

    # Inheritance

    print(
        "\nRecommended Movie:"
    )

    print(
        user.recommend_movie()
    )

    # LRU Cache Demo

    print(
        "\nCached Recommendation:"
    )

    print(
        expensive_recommendation()
    )

    print(
        expensive_recommendation()
    )


if __name__ == "__main__":

    main()