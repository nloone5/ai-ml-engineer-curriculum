import os
import time

import pytest

from pykata._loader import load_exercise

m = load_exercise("ex04_context_managers")


def test_timer():
    t = m.Timer()
    assert t.elapsed is None
    with t as same:
        time.sleep(0.01)
    assert same is t
    assert t.elapsed >= 0.005


def test_timer_does_not_swallow_errors():
    t = m.Timer()
    with pytest.raises(ZeroDivisionError):
        with t:
            1 / 0
    assert t.elapsed is not None


class Boom(Exception):
    pass


def test_temp_env_restores_and_deletes():
    os.environ["PYKATA_EXISTING"] = "old"
    os.environ.pop("PYKATA_NEW", None)
    with pytest.raises(Boom):
        with m.temp_env(PYKATA_EXISTING="new", PYKATA_NEW="1"):
            assert os.environ["PYKATA_EXISTING"] == "new"
            assert os.environ["PYKATA_NEW"] == "1"
            raise Boom
    assert os.environ["PYKATA_EXISTING"] == "old"
    assert "PYKATA_NEW" not in os.environ
    del os.environ["PYKATA_EXISTING"]


def test_suppress_and_log():
    log: list[str] = []
    with m.suppress_and_log(KeyError, ValueError, log=log):
        raise ValueError("bad value")
    assert log == ["ValueError: bad value"]
    with pytest.raises(TypeError):
        with m.suppress_and_log(KeyError, log=log):
            raise TypeError("nope")
