import pytest

from pykata._loader import load_exercise

m = load_exercise("ex12_algorithms")


def test_two_sum():
    assert m.two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert m.two_sum([3, 2, 4], 6) == (1, 2)
    assert m.two_sum([1, 2], 10) is None


def test_top_k_frequent():
    items = ["b", "a", "c", "a", "b", "d"]
    assert m.top_k_frequent(items, 2) == ["a", "b"]
    assert m.top_k_frequent(items, 3) == ["a", "b", "c"]


def test_merge_sorted():
    assert m.merge_sorted([[1, 4, 7], [2, 5], [], [0, 9]]) == [0, 1, 2, 4, 5, 7, 9]
    assert m.merge_sorted([]) == []


def test_lru_cache():
    c = m.LRUCache(2)
    c.put(1, 1)
    c.put(2, 2)
    assert c.get(1) == 1
    c.put(3, 3)  # evicts 2
    assert c.get(2) == -1
    c.put(1, 10)
    c.put(4, 4)  # evicts 3
    assert c.get(3) == -1
    assert c.get(1) == 10
    with pytest.raises(ValueError):
        m.LRUCache(0)
