# Exercise stub: replace each `raise NotImplementedError` with your implementation.
# Run: uv run pytest tests/test_ex05_dataclasses.py -v

"""Exercise 05: dataclasses and data modeling."""

import re
from dataclasses import dataclass, field
from decimal import Decimal
from typing import Any


@dataclass(frozen=True)
class Money:
    """Immutable money value.

    - __post_init__: currency must be exactly 3 uppercase letters (else ValueError);
      amount must be a Decimal (else TypeError).
    - __add__: adding Money of a different currency raises ValueError;
      otherwise returns a new Money.
    """

    amount: Decimal
    currency: str

    def __post_init__(self) -> None:
        raise NotImplementedError("TODO: implement me")

    def __add__(self, other: "Money") -> "Money":
        raise NotImplementedError("TODO: implement me")


@dataclass
class Document:
    """A document in a RAG corpus.

    `metadata` must default to a NEW empty dict per instance (field(default_factory=dict)).
    """

    id: str
    text: str
    metadata: dict[str, Any] = field(default_factory=dict)

    def token_count(self) -> int:
        """Approximate token count = number of whitespace-separated words."""
        raise NotImplementedError("TODO: implement me")

    def chunk(self, max_words: int, overlap: int = 0) -> list["Document"]:
        """Split into chunks of at most `max_words` words, with `overlap` words
        repeated between consecutive chunks.

        Chunk ids are f"{self.id}#{i}" (i from 0). Each chunk's metadata is a copy
        of the parent's plus {"parent_id": self.id, "chunk_index": i}.
        Raise ValueError if overlap >= max_words or max_words < 1.
        A document with no words yields an empty list.
        """
        raise NotImplementedError("TODO: implement me")
