# Exercise stub: replace each `raise NotImplementedError` with your implementation.
# Run: uv run pytest tests/test_ex06_protocols.py -v

"""Exercise 06: Protocols + a toy embedding search.

This is the shape of every RAG system: something that turns text into vectors
(an "embedder"), and a similarity search over those vectors. Here you build a
toy, dependency-free version. In module 04 you'll swap in a real embedding model
behind the same Protocol.
"""

import hashlib
import math
import re
from collections.abc import Sequence
from typing import Protocol, runtime_checkable


@runtime_checkable
class Embedder(Protocol):
    def embed(self, texts: list[str]) -> list[list[float]]:
        raise NotImplementedError("TODO: implement me")


class HashingEmbedder:
    """Bag-of-words "hashing trick" embedder.

    For each text:
    - tokens = lowercase runs of [a-z0-9]
    - for each token, bucket = int(hashlib.md5(token.encode()).hexdigest(), 16) % dim
      and add 1.0 to that bucket (use md5, NOT hash(): hash() is randomized per process)
    - L2-normalize the vector (leave all-zero vectors as zeros)
    """

    def __init__(self, dim: int = 256) -> None:
        raise NotImplementedError("TODO: implement me")

    def embed(self, texts: list[str]) -> list[list[float]]:
        raise NotImplementedError("TODO: implement me")


def cosine_similarity(a: Sequence[float], b: Sequence[float]) -> float:
    """Cosine similarity of two equal-length vectors. Return 0.0 if either has zero norm.
    Raise ValueError on length mismatch.
    """
    raise NotImplementedError("TODO: implement me")


def top_k(query: Sequence[float], vectors: Sequence[Sequence[float]], k: int) -> list[int]:
    """Return indices of the k most similar vectors to `query` (cosine), best first.
    Ties broken by lower index first.
    """
    raise NotImplementedError("TODO: implement me")


def search(embedder: Embedder, docs: list[str], query: str, k: int = 3) -> list[str]:
    """Embed docs and query with `embedder` and return the k best-matching docs."""
    raise NotImplementedError("TODO: implement me")
