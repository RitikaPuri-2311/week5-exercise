from src.user import User, PremiumUser
from src.movie import Movie


def test_user_creation():
    user = User("Ritika", "pass123")

    assert user.username == "Ritika"
    assert user.password == "pass123"
    assert user.movies == []


def test_password_encapsulation():
    user = User("Ritika", "secret")

    # password should be accessible via property
    assert user.password == "secret"


def test_add_movie():
    user = User("Ritika", "pass123")
    movie = Movie(1, "Interstellar", "Sci-Fi", 9.0)

    user.add_movie(movie)

    assert len(user.movies) == 1
    assert user.movies[0].title == "Interstellar"


def test_total_movies():
    user = User("Ritika", "pass123")

    user.add_movie(Movie(1, "A", "Sci-Fi", 9.0))
    user.add_movie(Movie(2, "B", "Drama", 8.0))

    assert user.total_movies() == 2


def test_premium_user_inheritance():
    user = PremiumUser("Ritika", "pass123")

    assert isinstance(user, User)
    assert isinstance(user, PremiumUser)


def test_recommend_movie():
    user = PremiumUser("Ritika", "pass123")

    user.add_movie(Movie(1, "A", "Sci-Fi", 7.0))
    user.add_movie(Movie(2, "B", "Sci-Fi", 9.0))
    user.add_movie(Movie(3, "C", "Drama", 8.5))

    # should return highest rated movie title
    assert user.recommend_movie() == "B"


def test_recommend_movie_empty():
    user = PremiumUser("Ritika", "pass123")

    assert user.recommend_movie() == "No movies available"