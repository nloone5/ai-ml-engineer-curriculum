import pytest

from pykata._loader import load_exercise

m = load_exercise("ex08_errors")


def test_hierarchy():
    assert issubclass(m.MissingKeyError, m.ConfigError)
    assert issubclass(m.InvalidValueError, m.ConfigError)


def test_valid_config_with_default_temperature():
    cfg = m.load_config({"model": "llama", "max_tokens": 256})
    assert cfg == m.LLMConfig(model="llama", temperature=0.7, max_tokens=256)


@pytest.mark.parametrize(
    "raw, exc",
    [
        ({"max_tokens": 10}, "MissingKeyError"),
        ({"model": "x"}, "MissingKeyError"),
        ({"model": "", "max_tokens": 10}, "InvalidValueError"),
        ({"model": "x", "max_tokens": 0}, "InvalidValueError"),
        ({"model": "x", "max_tokens": True}, "InvalidValueError"),
        ({"model": "x", "max_tokens": 10, "temperature": 2.5}, "InvalidValueError"),
        ({"model": "x", "max_tokens": 10, "temperature": "hot"}, "InvalidValueError"),
        ({"model": "x", "max_tokens": 10, "temperature": False}, "InvalidValueError"),
    ],
)
def test_invalid_configs(raw, exc):
    with pytest.raises(getattr(m, exc)):
        m.load_config(raw)


def test_load_many():
    ok, errors = m.load_many([{"model": "a", "max_tokens": 1}, {"model": "b"}])
    assert len(ok) == 1
    assert len(errors) == 1 and errors[0].startswith("[1] MissingKeyError")


def test_load_many_does_not_hide_bugs():
    with pytest.raises(TypeError):  # not a ConfigError, so it must propagate
        m.load_many([None])  # type: ignore[list-item]
