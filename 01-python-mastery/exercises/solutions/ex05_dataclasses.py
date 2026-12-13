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
        if not isinstance(self.amount, Decimal):
            raise TypeError("amount must be a Decimal")
        if not re.fullmatch(r"[A-Z]{3}", self.currency):
            raise ValueError(f"invalid currency code: {self.currency!r}")

    def __add__(self, other: "Money") -> "Money":
        if not isinstance(other, Money):
            return NotImplemented
        if other.currency != self.currency:
            raise ValueError("currency mismatch")
        return Money(self.amount + other.amount, self.currency)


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
        return len(self.text.split())

    def chunk(self, max_words: int, overlap: int = 0) -> list["Document"]:
        """Split into chunks of at most `max_words` words, with `overlap` words
        repeated between consecutive chunks.

        Chunk ids are f"{self.id}#{i}" (i from 0). Each chunk's metadata is a copy
        of the parent's plus {"parent_id": self.id, "chunk_index": i}.
        Raise ValueError if overlap >= max_words or max_words < 1.
        A document with no words yields an empty list.
        """
        if max_words < 1 or overlap >= max_words or overlap < 0:
            raise ValueError("require max_words >= 1 and 0 <= overlap < max_words")
        words = self.text.split()
        step = max_words - overlap
        chunks: list[Document] = []
        for i, start in enumerate(range(0, len(words), step)):
            piece = words[start : start + max_words]
            meta = {**self.metadata, "parent_id": self.id, "chunk_index": i}
            chunks.append(Document(f"{self.id}#{i}", " ".join(piece), meta))
            if start + max_words >= len(words):
                break
        return chunks
