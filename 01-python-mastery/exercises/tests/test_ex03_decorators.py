import pytest

from pykata._loader import load_exercise

m = load_exercise("ex03_decorators")


def test_retry_succeeds_after_failures_with_backoff():
    sleeps: list[float] = []
    calls = {"n": 0}

    @m.retry(times=4, exceptions=(ConnectionError,), delay=0.5, sleep=sleeps.append)
    def flaky():
        """doc"""
        calls["n"] += 1
        if calls["n"] < 3:
            raise ConnectionError("nope")
        return "ok"

    assert flaky() == "ok"
    assert calls["n"] == 3
    assert sleeps == [0.5, 1.0]
    assert flaky.__name__ == "flaky"
    assert flaky.__doc__ == "doc"


def test_retry_reraises_last_and_does_not_sleep_after_final():
    sleeps: list[float] = []

    @m.retry(times=3, exceptions=(ValueError,), delay=1, sleep=sleeps.append)
    def always_fails():
        raise ValueError("boom")

    with pytest.raises(ValueError, match="boom"):
        always_fails()
    assert sleeps == [1, 2]


def test_retry_does_not_catch_other_exceptions():
    calls = {"n": 0}

    @m.retry(times=5, exceptions=(ValueError,), sleep=lambda s: None)
    def wrong_kind():
        calls["n"] += 1
        raise KeyError("x")

    with pytest.raises(KeyError):
        wrong_kind()
    assert calls["n"] == 1


def test_timed():
    @m.timed
    def add(a, b):
        return a + b

    assert add.last_elapsed is None
    assert add(1, 2) == 3
    assert isinstance(add.last_elapsed, float) and add.last_elapsed >= 0
    assert add.__name__ == "add"


def test_memoize():
    calls = {"n": 0}

    @m.memoize
    def square(x, *, offset=0):
        calls["n"] += 1
        return x * x + offset

    assert square(3) == 9
    assert square(3) == 9
    assert square(3, offset=1) == 10
    assert calls["n"] == 2
    assert square.cache_info() == {"hits": 1, "misses": 2}
    square.cache_clear()
    assert square.cache_info() == {"hits": 0, "misses": 0}
    square(3)
    assert calls["n"] == 3
