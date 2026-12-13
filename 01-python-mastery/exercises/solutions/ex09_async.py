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
    semaphore = asyncio.Semaphore(limit)

    async def run(factory: Callable[[], Awaitable[T]]) -> T:
        async with semaphore:
            return await factory()

    return await asyncio.gather(*(run(f) for f in factories))


async def fetch_all(
    fetch: Callable[[str], Awaitable[Any]],
    urls: list[str],
    limit: int = 5,
    timeout: float = 1.0,
) -> dict[str, Any]:
    """Call `await fetch(url)` for every url, max `limit` concurrently, each with
    a `timeout` (asyncio.wait_for).

    Return {url: result} for successes and {url: "ERROR: <ExceptionClassName>"} for
    failures, including timeouts (asyncio.TimeoutError / TimeoutError). One failure
    must not cancel the others.
    """
    semaphore = asyncio.Semaphore(limit)

    async def one(url: str) -> tuple[str, Any]:
        async with semaphore:
            try:
                return url, await asyncio.wait_for(fetch(url), timeout)
            except Exception as exc:
                return url, f"ERROR: {type(exc).__name__}"

    pairs = await asyncio.gather(*(one(u) for u in urls))
    return dict(pairs)


async def first_success[T](factories: list[Callable[[], Awaitable[T]]]) -> T:
    """Start all awaitables concurrently and return the result of the first one
    to SUCCEED, cancelling the rest. If all fail, raise the last exception seen.
    (Pattern: hedged requests to multiple model providers.)
    Raise ValueError if `factories` is empty.
    """
    if not factories:
        raise ValueError("no factories given")
    tasks = [asyncio.ensure_future(f()) for f in factories]
    last_exc: BaseException | None = None
    try:
        for next_done in asyncio.as_completed(tasks):
            try:
                return await next_done
            except Exception as exc:
                last_exc = exc
        assert last_exc is not None
        raise last_exc
    finally:
        for t in tasks:
            t.cancel()
