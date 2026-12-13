"""Exercise 07: functional tools."""

import copy
from collections import defaultdict
from collections.abc import Callable, Hashable, Iterable
from typing import Any


def compose(*fns: Callable[[Any], Any]) -> Callable[[Any], Any]:
    """compose(f, g, h)(x) == f(g(h(x))). compose() with no functions is the identity."""

    def composed(x: Any) -> Any:
        for fn in reversed(fns):
            x = fn(x)
        return x

    return composed


def group_by[T, K: Hashable](items: Iterable[T], key: Callable[[T], K]) -> dict[K, list[T]]:
    """Group items into a dict of lists by key(item), preserving input order within groups."""
    groups: defaultdict[K, list[T]] = defaultdict(list)
    for item in items:
        groups[key(item)].append(item)
    return dict(groups)


def deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    """Recursively merge `override` into `base`, returning a NEW dict (don't mutate inputs).

    When both values for a key are dicts, merge them recursively; otherwise the
    override wins. Useful for layered configs (defaults <- file <- CLI flags).
    """
    result = copy.deepcopy(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(result.get(key), dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = copy.deepcopy(value)
    return result


def pluck(records: Iterable[dict[str, Any]], *keys: str) -> list[tuple[Any, ...]]:
    """Return a tuple of the given keys from each record (None if a key is missing)."""
    return [tuple(r.get(k) for k in keys) for r in records]
