import math

import pytest

from pykata._loader import load_exercise

m = load_exercise("ex11_dunders")
V = m.Vector


def test_construction_len_iter_repr():
    v = V([1, 2, 3])
    assert len(v) == 3
    assert list(v) == [1.0, 2.0, 3.0]
    assert repr(v) == "Vector([1.0, 2.0, 3.0])"
    assert list(V(range(2))) == [0.0, 1.0]


def test_indexing_and_slicing():
    v = V([1, 2, 3])
    assert v[0] == 1.0 and v[-1] == 3.0
    assert v[1:] == V([2, 3])


def test_arithmetic():
    a, b = V([1, 2]), V([3, 4])
    assert a + b == V([4, 6])
    assert b - a == V([2, 2])
    assert a * 2 == V([2, 4])
    assert 2 * a == V([2, 4])
    assert a @ b == 11.0
    with pytest.raises(ValueError):
        a + V([1, 2, 3])


def test_norm_and_normalized():
    v = V([3, 4])
    assert abs(v) == 5.0
    assert math.isclose(abs(v.normalized()), 1.0)
    with pytest.raises(ValueError):
        V([0, 0]).normalized()


def test_eq_and_hash():
    assert V([1, 2]) == V([1.0, 2.0])
    assert V([1, 2]) != [1.0, 2.0]
    assert {V([1, 2]): "x"}[V([1, 2])] == "x"
