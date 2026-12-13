"""Exercise 12: interview warm-up (hash maps, heaps, ordered dicts).

AI/ML interviews still include a coding round. These are classic patterns.
"""

import heapq
from collections import Counter, OrderedDict


def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    """Return indices (i, j), i < j, of two numbers adding to target, or None. O(n)."""
    seen: dict[int, int] = {}
    for j, n in enumerate(nums):
        if target - n in seen:
            return seen[target - n], j
        seen[n] = j
    return None


def top_k_frequent(items: list[str], k: int) -> list[str]:
    """Return the k most frequent items, most frequent first; ties alphabetical.
    Use heapq (heapq.nsmallest with a key works nicely).
    """
    counts = Counter(items)
    return heapq.nsmallest(k, counts, key=lambda w: (-counts[w], w))


def merge_sorted(lists: list[list[int]]) -> list[int]:
    """Merge k sorted lists into one sorted list using a heap. O(n log k)."""
    heap = [(lst[0], i, 0) for i, lst in enumerate(lists) if lst]
    heapq.heapify(heap)
    out: list[int] = []
    while heap:
        value, li, idx = heapq.heappop(heap)
        out.append(value)
        if idx + 1 < len(lists[li]):
            heapq.heappush(heap, (lists[li][idx + 1], li, idx + 1))
    return out


class LRUCache:
    """Least-recently-used cache with O(1) get/put (use OrderedDict).

    get(key) -> value or -1 (and marks key as recently used)
    put(key, value) -> inserts/updates; evicts least-recently-used when over capacity
    """

    def __init__(self, capacity: int) -> None:
        if capacity < 1:
            raise ValueError("capacity must be >= 1")
        self.capacity = capacity
        self._data: OrderedDict[int, int] = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self._data:
            return -1
        self._data.move_to_end(key)
        return self._data[key]

    def put(self, key: int, value: int) -> None:
        self._data[key] = value
        self._data.move_to_end(key)
        if len(self._data) > self.capacity:
            self._data.popitem(last=False)
