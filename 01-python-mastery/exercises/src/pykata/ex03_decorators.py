# Exercise stub: replace each `raise NotImplementedError` with your implementation.
# Run: uv run pytest tests/test_ex03_decorators.py -v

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
    raise NotImplementedError("TODO: implement me")


def timed(fn: Callable[..., Any]) -> Callable[..., Any]:
    """Decorator: after each call, store the elapsed seconds (time.perf_counter)
    on the wrapper as `wrapper.last_elapsed` (a float). Initialize it to None.
    Preserve metadata with functools.wraps.
    """
    raise NotImplementedError("TODO: implement me")


def memoize(fn: Callable[..., Any]) -> Callable[..., Any]:
    """Decorator: cache results keyed by positional + keyword args (assume hashable).

    The wrapper must expose `cache_info()` returning {"hits": int, "misses": int}
    and `cache_clear()` which empties the cache and resets both counters.
    (Don't use functools.lru_cache; build it yourself.)
    """
    raise NotImplementedError("TODO: implement me")
