"""Exercise 10: pydantic v2.

pydantic is how Python AI apps validate everything: API requests (FastAPI),
configs, and especially *structured LLM output* (you ask a model for JSON and
validate it into a model class).
"""

from typing import Literal

from pydantic import BaseModel, Field, ValidationError, field_validator, model_validator


class ChatMessage(BaseModel):
    """role: one of "system" | "user" | "assistant"
    content: str, must be non-empty after stripping whitespace (strip it, too)
    """

    role: Literal["system", "user", "assistant"]
    content: str

    @field_validator("content")
    @classmethod
    def _strip_nonempty(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("content must not be empty")
        return v


class ChatRequest(BaseModel):
    """model: non-empty str
    messages: at least one ChatMessage
    temperature: float, 0 <= t <= 2, default 0.7
    max_tokens: int, 1..32000, default 1024

    Model-level rules (model_validator, mode="after"):
    - a "system" message may only appear as the FIRST message
    - the LAST message must have role "user"
    """

    model: str = Field(min_length=1)
    messages: list[ChatMessage] = Field(min_length=1)
    temperature: float = Field(default=0.7, ge=0, le=2)
    max_tokens: int = Field(default=1024, ge=1, le=32000)

    @model_validator(mode="after")
    def _check_roles(self) -> "ChatRequest":
        for i, m in enumerate(self.messages):
            if m.role == "system" and i != 0:
                raise ValueError("system message must be first")
        if self.messages[-1].role != "user":
            raise ValueError("last message must be from the user")
        return self


class ExtractedInvoice(BaseModel):
    """Target schema for an LLM "extract structured data" call.

    vendor: str
    total: float, >= 0
    currency: 3-letter code, normalize to uppercase
    line_items: list of {"description": str, "amount": float}, default empty
    """

    class LineItem(BaseModel):
        description: str
        amount: float

    vendor: str
    total: float = Field(ge=0)
    currency: str
    line_items: list[LineItem] = Field(default_factory=list)

    @field_validator("currency")
    @classmethod
    def _currency(cls, v: str) -> str:
        v = v.strip().upper()
        if len(v) != 3 or not v.isalpha():
            raise ValueError("currency must be a 3-letter code")
        return v


def parse_request(json_text: str) -> ChatRequest:
    """Parse and validate a JSON string into a ChatRequest (model_validate_json)."""
    return ChatRequest.model_validate_json(json_text)


def parse_llm_output(text: str) -> ExtractedInvoice | None:
    """LLMs often wrap JSON in prose or ```json fences. Extract the substring from
    the first "{" to the last "}" and validate it as ExtractedInvoice.
    Return None if there's no braces or validation fails.
    """
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end <= start:
        return None
    try:
        return ExtractedInvoice.model_validate_json(text[start : end + 1])
    except ValidationError:
        return None
