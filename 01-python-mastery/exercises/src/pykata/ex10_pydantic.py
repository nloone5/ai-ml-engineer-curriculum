# Exercise stub: define the models and implement the functions.
# Run: uv run pytest tests/test_ex10_pydantic.py -v

"""Exercise 10: pydantic v2.

pydantic is how Python AI apps validate everything: API requests (FastAPI),
configs, and especially *structured LLM output* (you ask a model for JSON and
validate it into a model class).

Docs: https://docs.pydantic.dev/latest/concepts/models/
      https://docs.pydantic.dev/latest/concepts/validators/
"""

from typing import Literal  # noqa: F401

from pydantic import BaseModel, Field, ValidationError, field_validator, model_validator  # noqa: F401


class ChatMessage(BaseModel):
    """role: one of "system" | "user" | "assistant"   (hint: Literal[...])
    content: str, must be non-empty after stripping whitespace (strip it, too)
             (hint: a @field_validator("content") classmethod)
    """

    # TODO: define fields + validator


class ChatRequest(BaseModel):
    """model: non-empty str                       (hint: Field(min_length=1))
    messages: list[ChatMessage], at least one
    temperature: float, 0 <= t <= 2, default 0.7  (hint: Field(default=..., ge=..., le=...))
    max_tokens: int, 1..32000, default 1024

    Model-level rules (@model_validator(mode="after")):
    - a "system" message may only appear as the FIRST message
    - the LAST message must have role "user"
    Raise ValueError in the validator; pydantic turns it into a ValidationError.
    """

    # TODO: define fields + model validator


class ExtractedInvoice(BaseModel):
    """Target schema for an LLM "extract structured data" call.

    vendor: str
    total: float, >= 0
    currency: 3-letter alphabetic code; strip + normalize to uppercase, else invalid
    line_items: list of LineItem (description: str, amount: float), default empty list

    Hint: define `class LineItem(BaseModel)` nested inside this class.
    """

    # TODO: define nested LineItem, fields + currency validator


def parse_request(json_text: str) -> ChatRequest:
    """Parse and validate a JSON string into a ChatRequest (model_validate_json)."""
    raise NotImplementedError("TODO: implement me")


def parse_llm_output(text: str) -> ExtractedInvoice | None:
    """LLMs often wrap JSON in prose or ```json fences. Extract the substring from
    the first "{" to the last "}" and validate it as ExtractedInvoice.
    Return None if there are no braces or validation fails.
    """
    raise NotImplementedError("TODO: implement me")
