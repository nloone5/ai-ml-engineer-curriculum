"""Exercise 01: iterators and comprehensions.

Read: Fluent Python ch. 17; docs for `itertools` and `collections.Counter`.
"""

import re
from collections import Counter
from collections.abc import Iterable, Iterator
from itertools import islice
from typing import Any


def chunked[T](iterable: Iterable[T], size: int) -> Iterator[list[T]]:
    """Yield successive lists of length `size` from `iterable` (last one may be shorter).

    Must work lazily on any iterable, including infinite generators.
    Raise ValueError if size < 1.

    >>> list(chunked([1, 2, 3, 4, 5], 2))
    [[1, 2], [3, 4], [5]]
    """
    if size < 1:
        raise ValueError("size must be >= 1")
    it = iter(iterable)
    while batch := list(islice(it, size)):
        yield batch


def flatten(nested: Iterable[Any]) -> Iterator[Any]:
    """Recursively flatten nested lists/tuples, yielding leaf values in order.

    Strings and bytes are leaves (do NOT split them into characters).

    >>> list(flatten([1, [2, (3, [4])], "ab"]))
    [1, 2, 3, 4, 'ab']
    """
    for item in nested:
        if isinstance(item, (list, tuple)):
            yield from flatten(item)
        else:
            yield item


def word_freq(text: str, top_n: int) -> list[tuple[str, int]]:
    """Return the `top_n` most common words as (word, count) pairs.

    - Words are runs of letters/digits/apostrophes, compared case-insensitively (lowercase them).
    - Sort by count descending, then alphabetically for ties.

    >>> word_freq("the cat and the hat", 2)
    [('the', 2), ('and', 1)]
    """
    words = re.findall(r"[a-z0-9']+", text.lower())
    counts = Counter(words)
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:top_n]


def invert_index(docs: dict[str, str]) -> dict[str, set[str]]:
    """Build an inverted index: lowercase word -> set of doc ids containing it.

    Use a dict/set comprehension or `defaultdict(set)`. Split on whitespace.

    >>> invert_index({"a": "Hello world", "b": "hello"})["hello"] == {"a", "b"}
    True
    """
    index: dict[str, set[str]] = {}
    for doc_id, text in docs.items():
        for word in text.lower().split():
            index.setdefault(word, set()).add(doc_id)
    return index
