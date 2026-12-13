import dataclasses
from decimal import Decimal

import pytest

from pykata._loader import load_exercise

m = load_exercise("ex05_dataclasses")


def test_money_validation():
    with pytest.raises(ValueError):
        m.Money(Decimal("1"), "usd")
    with pytest.raises(TypeError):
        m.Money(1.5, "USD")


def test_money_add_and_immutability():
    total = m.Money(Decimal("1.10"), "USD") + m.Money(Decimal("2.20"), "USD")
    assert total == m.Money(Decimal("3.30"), "USD")
    with pytest.raises(ValueError):
        m.Money(Decimal("1"), "USD") + m.Money(Decimal("1"), "EUR")
    with pytest.raises(dataclasses.FrozenInstanceError):
        total.amount = Decimal("0")


def test_document_metadata_not_shared():
    a = m.Document("a", "x")
    b = m.Document("b", "y")
    a.metadata["k"] = 1
    assert b.metadata == {}


def test_token_count():
    assert m.Document("d", "one two  three\nfour").token_count() == 4


def test_chunk_with_overlap():
    doc = m.Document("doc", "a b c d e f g", {"src": "x"})
    chunks = doc.chunk(max_words=3, overlap=1)
    assert [c.text for c in chunks] == ["a b c", "c d e", "e f g"]
    assert [c.id for c in chunks] == ["doc#0", "doc#1", "doc#2"]
    assert chunks[1].metadata == {"src": "x", "parent_id": "doc", "chunk_index": 1}
    assert doc.metadata == {"src": "x"}


def test_chunk_edge_cases():
    assert m.Document("d", "").chunk(5) == []
    assert [c.text for c in m.Document("d", "a b").chunk(5)] == ["a b"]
    with pytest.raises(ValueError):
        m.Document("d", "a").chunk(2, overlap=2)
