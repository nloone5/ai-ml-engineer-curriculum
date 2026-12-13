import itertools

import pytest

from pykata._loader import load_exercise

m = load_exercise("ex01_iterators")


def test_chunked_basic():
    assert list(m.chunked([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]


def test_chunked_exact_and_empty():
    assert list(m.chunked("abcd", 2)) == [["a", "b"], ["c", "d"]]
    assert list(m.chunked([], 3)) == []


def test_chunked_is_lazy_on_infinite_iterables():
    first_two = list(itertools.islice(m.chunked(itertools.count(), 3), 2))
    assert first_two == [[0, 1, 2], [3, 4, 5]]


def test_chunked_rejects_bad_size():
    with pytest.raises(ValueError):
        list(m.chunked([1], 0))


def test_flatten():
    assert list(m.flatten([1, [2, (3, [4])], "ab"])) == [1, 2, 3, 4, "ab"]
    assert list(m.flatten([[], [[[]]], [b"x"]])) == [b"x"]


def test_word_freq_sorting_and_case():
    text = "The cat and the hat. THE end, and fin"
    assert m.word_freq(text, 3) == [("the", 3), ("and", 2), ("cat", 1)]


def test_invert_index():
    idx = m.invert_index({"a": "Hello world", "b": "hello there"})
    assert idx["hello"] == {"a", "b"}
    assert idx["world"] == {"a"}
    assert "Hello" not in idx
