# Exercise stub: replace each `raise NotImplementedError` with your implementation.
# Run: uv run pytest tests/test_ex07_functional.py -v

"""Exercise 07: functional tools."""

import copy
from collections import defaultdict
from collections.abc import Callable, Hashable, Iterable
from typing import Any


def compose(*fns: Callable[[Any], Any]) -> Callable[[Any], Any]:
    """compose(f, g, h)(x) == f(g(h(x))). compose() with no functions is the identity."""
    raise NotImplementedError("TODO: implement me")


def group_by[T, K: Hashable](items: Iterable[T], key: Callable[[T], K]) -> dict[K, list[T]]:
    """Group items into a dict of lists by key(item), preserving input order within groups."""
    raise NotImplementedError("TODO: implement me")


def deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    """Recursively merge `override` into `base`, returning a NEW dict (don't mutate inputs).

    When both values for a key are dicts, merge them recursively; otherwise the
    override wins. Useful for layered configs (defaults <- file <- CLI flags).
    """
    raise NotImplementedError("TODO: implement me")


def pluck(records: Iterable[dict[str, Any]], *keys: str) -> list[tuple[Any, ...]]:
    """Return a tuple of the given keys from each record (None if a key is missing)."""
    raise NotImplementedError("TODO: implement me")
