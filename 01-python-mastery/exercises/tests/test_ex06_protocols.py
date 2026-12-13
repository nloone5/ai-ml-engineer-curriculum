import math

import pytest

from pykata._loader import load_exercise

m = load_exercise("ex06_protocols")


def test_hashing_embedder_shape_norm_determinism():
    emb = m.HashingEmbedder(dim=64)
    v1, v2, empty = emb.embed(["Hello world", "hello WORLD!", "!!!"])
    assert len(v1) == 64
    assert math.isclose(math.sqrt(sum(x * x for x in v1)), 1.0)
    assert v1 == v2
    assert empty == [0.0] * 64


def test_embedder_satisfies_protocol():
    assert isinstance(m.HashingEmbedder(), m.Embedder)


def test_cosine_similarity():
    assert math.isclose(m.cosine_similarity([1, 0], [1, 0]), 1.0)
    assert math.isclose(m.cosine_similarity([1, 0], [0, 1]), 0.0)
    assert math.isclose(m.cosine_similarity([1, 0], [-1, 0]), -1.0)
    assert m.cosine_similarity([0, 0], [1, 1]) == 0.0
    with pytest.raises(ValueError):
        m.cosine_similarity([1], [1, 2])


def test_top_k_order_and_ties():
    vecs = [[0, 1], [1, 0], [1, 0], [1, 1]]
    assert m.top_k([1, 0], vecs, 3) == [1, 2, 3]


def test_search_finds_relevant_doc():
    docs = [
        "pandas dataframe groupby aggregation",
        "pytorch tensor autograd backward",
        "trailer axle maintenance schedule",
    ]
    results = m.search(m.HashingEmbedder(512), docs, "how does autograd work in pytorch", k=1)
    assert results == ["pytorch tensor autograd backward"]
