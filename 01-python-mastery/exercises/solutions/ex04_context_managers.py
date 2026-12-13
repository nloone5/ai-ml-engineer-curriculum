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
        self.elapsed: float | None = None
        self._start = 0.0

    def __enter__(self) -> "Timer":
        self._start = time.perf_counter()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> bool:
        self.elapsed = time.perf_counter() - self._start
        return False


@contextmanager
def temp_env(**overrides: str) -> Iterator[None]:
    """Temporarily set environment variables inside the block.

    On exit (even if an exception occurred) restore the previous values, and
    delete variables that did not exist before.
    """
    previous = {key: os.environ.get(key) for key in overrides}
    os.environ.update(overrides)
    try:
        yield
    finally:
        for key, old in previous.items():
            if old is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = old


@contextmanager
def suppress_and_log(*exc_types: type[BaseException], log: list[str]) -> Iterator[None]:
    """Like contextlib.suppress, but append f"{type(e).__name__}: {e}" to `log`
    for each suppressed exception. Exceptions not in exc_types propagate.
    """
    try:
        yield
    except exc_types as exc:
        log.append(f"{type(exc).__name__}: {exc}")
