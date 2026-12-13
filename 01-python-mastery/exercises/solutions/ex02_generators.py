"""Exercise 02: generator pipelines.

Lazy pipelines let you process files far bigger than RAM, which is common with
training data and document corpora (JSONL is the lingua franca of LLM datasets).
"""

import json
from collections import deque
from collections.abc import Iterable, Iterator
from typing import Any


def read_jsonl(lines: Iterable[str], errors: list[str] | None = None) -> Iterator[dict[str, Any]]:
    """Parse JSON objects from an iterable of lines (e.g. an open file).

    - Skip blank/whitespace-only lines.
    - If a line is not valid JSON, or is valid JSON but not an object (dict),
      skip it and, if `errors` is provided, append a message containing the
      1-based line number, e.g. "line 3: ...".
    """
    for lineno, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as exc:
            if errors is not None:
                errors.append(f"line {lineno}: invalid JSON ({exc.msg})")
            continue
        if not isinstance(obj, dict):
            if errors is not None:
                errors.append(f"line {lineno}: expected object, got {type(obj).__name__}")
            continue
        yield obj


def sliding_window[T](iterable: Iterable[T], n: int) -> Iterator[tuple[T, ...]]:
    """Yield overlapping windows of size n.

    >>> list(sliding_window([1, 2, 3, 4], 3))
    [(1, 2, 3), (2, 3, 4)]

    Yield nothing if the iterable has fewer than n items. Hint: collections.deque(maxlen=n).
    """
    window: deque[T] = deque(maxlen=n)
    for item in iterable:
        window.append(item)
        if len(window) == n:
            yield tuple(window)


def running_mean(values: Iterable[float]) -> Iterator[float]:
    """Yield the mean of all values seen so far, without storing them.

    >>> list(running_mean([2, 4, 6]))
    [2.0, 3.0, 4.0]
    """
    total = 0.0
    count = 0
    for v in values:
        total += v
        count += 1
        yield total / count


def pipeline(lines: Iterable[str], field: str, min_len: int) -> Iterator[str]:
    """Compose the pieces: parse JSONL lines, pull `field` from each record
    (skip records missing it), strip whitespace, and keep only strings with
    length >= min_len. Must be lazy (use generators, not lists).
    """
    records = read_jsonl(lines)
    values = (r[field] for r in records if field in r)
    cleaned = (v.strip() for v in values if isinstance(v, str))
    return (v for v in cleaned if len(v) >= min_len)
