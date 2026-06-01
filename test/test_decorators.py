import time
from src.decorators import timer, retry, expensive_recommendation


# -------------------------
# TIMER TEST
# -------------------------
def test_timer_decorator(capsys):

    @timer
    def add(a, b):
        return a + b

    result = add(2, 3)

    captured = capsys.readouterr()

    assert result == 5
    assert "Execution Time" in captured.out


# -------------------------
# RETRY SUCCESS CASE
# -------------------------
def test_retry_success(capsys):

    @retry(times=3)
    def func():
        return "success"

    result = func()

    captured = capsys.readouterr()

    assert result == "success"
    assert "Retry" not in captured.out


# -------------------------
# RETRY FAILURE CASE
# -------------------------
def test_retry_failure(capsys):

    @retry(times=3)
    def func():
        raise ValueError("fail")

    result = func()

    captured = capsys.readouterr()

    assert result is None
    assert captured.out.count("Retry") == 3


# -------------------------
# LRU CACHE TEST
# -------------------------
def test_lru_cache_behavior(capsys):

    # first call → computes
    result1 = expensive_recommendation()

    # second call → cached (no print)
    result2 = expensive_recommendation()

    captured = capsys.readouterr()

    assert result1 == "Interstellar"
    assert result2 == "Interstellar"

    # only ONE computation should happen
    assert captured.out.count("Computing recommendation...") <= 1