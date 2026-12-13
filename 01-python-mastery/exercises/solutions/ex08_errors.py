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
    if "model" not in raw:
        raise MissingKeyError("model")
    if "max_tokens" not in raw:
        raise MissingKeyError("max_tokens")

    model = raw["model"]
    if not isinstance(model, str) or not model.strip():
        raise InvalidValueError("model must be a non-empty string")

    temperature = raw.get("temperature", 0.7)
    if isinstance(temperature, bool) or not isinstance(temperature, (int, float)):
        raise InvalidValueError("temperature must be a number")
    if not 0 <= temperature <= 2:
        raise InvalidValueError("temperature must be between 0 and 2")

    max_tokens = raw["max_tokens"]
    if isinstance(max_tokens, bool) or not isinstance(max_tokens, int) or max_tokens <= 0:
        raise InvalidValueError("max_tokens must be a positive integer")

    return LLMConfig(model=model, temperature=float(temperature), max_tokens=max_tokens)


def load_many(raws: list[dict[str, Any]]) -> tuple[list[LLMConfig], list[str]]:
    """Validate each config. Return (valid_configs, error_messages) where each
    error message is f"[{index}] {ExceptionClassName}: {message}".
    Catch only ConfigError; let anything else propagate.
    """
    ok: list[LLMConfig] = []
    errors: list[str] = []
    for i, raw in enumerate(raws):
        try:
            ok.append(load_config(raw))
        except ConfigError as exc:
            errors.append(f"[{i}] {type(exc).__name__}: {exc}")
    return ok, errors
