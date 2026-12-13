from pykata._loader import load_exercise

m = load_exercise("ex07_functional")


def test_compose():
    inc = lambda x: x + 1  # noqa: E731
    dbl = lambda x: x * 2  # noqa: E731
    assert m.compose(inc, dbl)(5) == 11
    assert m.compose(dbl, inc)(5) == 12
    assert m.compose()(7) == 7


def test_group_by():
    words = ["apple", "avocado", "banana", "blueberry", "cherry"]
    assert m.group_by(words, lambda w: w[0]) == {
        "a": ["apple", "avocado"],
        "b": ["banana", "blueberry"],
        "c": ["cherry"],
    }


def test_deep_merge_does_not_mutate():
    base = {"model": {"name": "small", "params": {"temp": 0.7, "top_p": 1}}, "debug": False}
    override = {"model": {"params": {"temp": 0.2}}, "debug": True}
    merged = m.deep_merge(base, override)
    assert merged == {
        "model": {"name": "small", "params": {"temp": 0.2, "top_p": 1}},
        "debug": True,
    }
    assert base["model"]["params"]["temp"] == 0.7
    merged["model"]["params"]["top_p"] = 0.5
    assert base["model"]["params"]["top_p"] == 1


def test_pluck():
    rows = [{"a": 1, "b": 2}, {"a": 3}]
    assert m.pluck(rows, "a", "b") == [(1, 2), (3, None)]
