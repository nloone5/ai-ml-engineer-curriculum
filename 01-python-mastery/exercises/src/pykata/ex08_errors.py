# Exercise stub: replace each `raise NotImplementedError` with your implementation.
# Run: uv run pytest tests/test_ex08_errors.py -v

"""Exercise 08: exceptions and validation."""

from dataclasses import dataclass
from typing import Any


class ConfigError(Exception):
    """Base class for config problems."""


class MissingKeyError(ConfigError):
    """A required key is missing."""


class InvalidValueError(ConfigError):
    """A key has the wrong type or an out-of-range value."""


@dataclass(frozen=True)
class LLMConfig:
    model: str
    temperature: float
    max_tokens: int


def load_config(raw: dict[str, Any]) -> LLMConfig:
    """Validate a raw dict into an LLMConfig.

    Rules:
    - "model": required, non-empty str
    - "temperature": optional, default 0.7; int or float (NOT bool) with 0 <= t <= 2
    - "max_tokens": required, int (NOT bool) > 0
    Raise MissingKeyError / InvalidValueError with a message naming the key.
    """
    raise NotImplementedError("TODO: implement me")


def load_many(raws: list[dict[str, Any]]) -> tuple[list[LLMConfig], list[str]]:
    """Validate each config. Return (valid_configs, error_messages) where each
    error message is f"[{index}] {ExceptionClassName}: {message}".
    Catch only ConfigError; let anything else propagate.
    """
    raise NotImplementedError("TODO: implement me")
