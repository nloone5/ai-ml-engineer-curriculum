# Exercise stub: replace each `raise NotImplementedError` with your implementation.
# Run: uv run pytest tests/test_ex12_algorithms.py -v

"""Exercise 12: interview warm-up (hash maps, heaps, ordered dicts).

AI/ML interviews still include a coding round. These are classic patterns.
"""

import heapq
from collections import Counter, OrderedDict


def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    """Return indices (i, j), i < j, of two numbers adding to target, or None. O(n)."""
    raise NotImplementedError("TODO: implement me")


def top_k_frequent(items: list[str], k: int) -> list[str]:
    """Return the k most frequent items, most frequent first; ties alphabetical.
    Use heapq (heapq.nsmallest with a key works nicely).
    """
    raise NotImplementedError("TODO: implement me")


def merge_sorted(lists: list[list[int]]) -> list[int]:
    """Merge k sorted lists into one sorted list using a heap. O(n log k)."""
    raise NotImplementedError("TODO: implement me")


class LRUCache:
    """Least-recently-used cache with O(1) get/put (use OrderedDict).

    get(key) -> value or -1 (and marks key as recently used)
    put(key, value) -> inserts/updates; evicts least-recently-used when over capacity
    """

    def __init__(self, capacity: int) -> None:
        raise NotImplementedError("TODO: implement me")

    def get(self, key: int) -> int:
        raise NotImplementedError("TODO: implement me")

    def put(self, key: int, value: int) -> None:
        raise NotImplementedError("TODO: implement me")
