# Exercise stub: replace each `raise NotImplementedError` with your implementation.
# Run: uv run pytest tests/test_ex04_context_managers.py -v

"""Exercise 04: context managers."""

import os
import time
from collections.abc import Iterator
from contextlib import contextmanager
from types import TracebackType


class Timer:
    """Class-based context manager measuring wall time.

    with Timer() as t:
        do_work()
    print(t.elapsed)   # float seconds; None before the block finishes

    Use time.perf_counter. Do not suppress exceptions.
    """

    def __init__(self) -> None:
        raise NotImplementedError("TODO: implement me")

    def __enter__(self) -> "Timer":
        raise NotImplementedError("TODO: implement me")

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> bool:
        raise NotImplementedError("TODO: implement me")


@contextmanager
def temp_env(**overrides: str) -> Iterator[None]:
    """Temporarily set environment variables inside the block.

    On exit (even if an exception occurred) restore the previous values, and
    delete variables that did not exist before.
    """
    raise NotImplementedError("TODO: implement me")


@contextmanager
def suppress_and_log(*exc_types: type[BaseException], log: list[str]) -> Iterator[None]:
    """Like contextlib.suppress, but append f"{type(e).__name__}: {e}" to `log`
    for each suppressed exception. Exceptions not in exc_types propagate.
    """
    raise NotImplementedError("TODO: implement me")
