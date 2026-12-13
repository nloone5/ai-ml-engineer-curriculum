# Exercise stub: replace each `raise NotImplementedError` with your implementation.
# Run: uv run pytest tests/test_ex09_async.py -v

"""Exercise 09: asyncio.

LLM apps are I/O bound: you'll embed thousands of chunks or call a model for
hundreds of eval cases. Doing that concurrently, while respecting rate limits
and timeouts, is a core skill.

Test these with asyncio.run(...). No real network needed.
"""

import asyncio
from collections.abc import Awaitable, Callable
from typing import Any


async def gather_with_limit[T](factories: list[Callable[[], Awaitable[T]]], limit: int) -> list[T]:
    """Run the awaitables produced by `factories` concurrently, with at most `limit`
    running at once (asyncio.Semaphore). Return results in the SAME ORDER as `factories`.
    """
    raise NotImplementedError("TODO: implement me")


async def fetch_all(
    fetch: Callable[[str], Awaitable[Any]], urls: list[str], limit: int = 5, timeout: float = 1.0
) -> dict[str, Any]:
    """Call `await fetch(url)` for every url, max `limit` concurrently, each with
    a `timeout` (asyncio.wait_for).

    Return {url: result} for successes and {url: "ERROR: <ExceptionClassName>"} for
    failures, including timeouts (asyncio.TimeoutError / TimeoutError). One failure
    must not cancel the others.
    """
    raise NotImplementedError("TODO: implement me")


async def first_success[T](factories: list[Callable[[], Awaitable[T]]]) -> T:
    """Start all awaitables concurrently and return the result of the first one
    to SUCCEED, cancelling the rest. If all fail, raise the last exception seen.
    (Pattern: hedged requests to multiple model providers.)
    Raise ValueError if `factories` is empty.
    """
    raise NotImplementedError("TODO: implement me")
