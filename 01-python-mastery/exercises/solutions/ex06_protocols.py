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
    def embed(self, texts: list[str]) -> list[list[float]]: ...


class HashingEmbedder:
    """Bag-of-words "hashing trick" embedder.

    For each text:
    - tokens = lowercase runs of [a-z0-9]
    - for each token, bucket = int(hashlib.md5(token.encode()).hexdigest(), 16) % dim
      and add 1.0 to that bucket (use md5, NOT hash(): hash() is randomized per process)
    - L2-normalize the vector (leave all-zero vectors as zeros)
    """

    def __init__(self, dim: int = 256) -> None:
        if dim < 1:
            raise ValueError("dim must be >= 1")
        self.dim = dim

    def embed(self, texts: list[str]) -> list[list[float]]:
        vectors = []
        for text in texts:
            vec = [0.0] * self.dim
            for token in re.findall(r"[a-z0-9]+", text.lower()):
                bucket = int(hashlib.md5(token.encode()).hexdigest(), 16) % self.dim
                vec[bucket] += 1.0
            norm = math.sqrt(sum(x * x for x in vec))
            vectors.append([x / norm for x in vec] if norm else vec)
        return vectors


def cosine_similarity(a: Sequence[float], b: Sequence[float]) -> float:
    """Cosine similarity of two equal-length vectors. Return 0.0 if either has zero norm.
    Raise ValueError on length mismatch.
    """
    if len(a) != len(b):
        raise ValueError("length mismatch")
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0 or nb == 0:
        return 0.0
    return dot / (na * nb)


def top_k(query: Sequence[float], vectors: Sequence[Sequence[float]], k: int) -> list[int]:
    """Return indices of the k most similar vectors to `query` (cosine), best first.
    Ties broken by lower index first.
    """
    scored = [(-cosine_similarity(query, v), i) for i, v in enumerate(vectors)]
    scored.sort()
    return [i for _, i in scored[:k]]


def search(embedder: Embedder, docs: list[str], query: str, k: int = 3) -> list[str]:
    """Embed docs and query with `embedder` and return the k best-matching docs."""
    doc_vecs = embedder.embed(docs)
    [q] = embedder.embed([query])
    return [docs[i] for i in top_k(q, doc_vecs, k)]
