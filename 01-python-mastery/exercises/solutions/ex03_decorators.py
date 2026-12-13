"""Exercise 03: decorators.

Retries with backoff are mandatory when calling LLM APIs (rate limits, 5xx errors).
"""

import functools
import time
from collections.abc import Callable
from typing import Any


def retry(
    times: int,
    exceptions: tuple[type[BaseException], ...] = (Exception,),
    delay: float = 0.0,
    sleep: Callable[[float], None] = time.sleep,
) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Decorator factory: call the function up to `times` total attempts.

    - Only retry on the given exception types; anything else propagates immediately.
    - Between attempts call sleep(delay * 2**attempt_index) (exponential backoff,
      attempt_index starting at 0). Don't sleep after the final failure.
    - If all attempts fail, re-raise the last exception.
    - Preserve the wrapped function's __name__ and __doc__ (functools.wraps).
    """

    def decorator(fn: Callable[..., Any]) -> Callable[..., Any]:
        @functools.wraps(fn)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(times):
                try:
                    return fn(*args, **kwargs)
                except exceptions:
                    if attempt == times - 1:
                        raise
                    sleep(delay * 2**attempt)
            raise RuntimeError("unreachable")

        return wrapper

    return decorator


def timed(fn: Callable[..., Any]) -> Callable[..., Any]:
    """Decorator: after each call, store the elapsed seconds (time.perf_counter)
    on the wrapper as `wrapper.last_elapsed` (a float). Initialize it to None.
    Preserve metadata with functools.wraps.
    """

    @functools.wraps(fn)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start = time.perf_counter()
        try:
            return fn(*args, **kwargs)
        finally:
            wrapper.last_elapsed = time.perf_counter() - start  # type: ignore[attr-defined]

    wrapper.last_elapsed = None  # type: ignore[attr-defined]
    return wrapper


def memoize(fn: Callable[..., Any]) -> Callable[..., Any]:
    """Decorator: cache results keyed by positional + keyword args (assume hashable).

    The wrapper must expose `cache_info()` returning {"hits": int, "misses": int}
    and `cache_clear()` which empties the cache and resets both counters.
    (Don't use functools.lru_cache; build it yourself.)
    """
    cache: dict[Any, Any] = {}
    stats = {"hits": 0, "misses": 0}

    @functools.wraps(fn)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        key = (args, tuple(sorted(kwargs.items())))
        if key in cache:
            stats["hits"] += 1
            return cache[key]
        stats["misses"] += 1
        result = fn(*args, **kwargs)
        cache[key] = result
        return result

    def cache_info() -> dict[str, int]:
        return dict(stats)

    def cache_clear() -> None:
        cache.clear()
        stats["hits"] = stats["misses"] = 0

    wrapper.cache_info = cache_info  # type: ignore[attr-defined]
    wrapper.cache_clear = cache_clear  # type: ignore[attr-defined]
    return wrapper
