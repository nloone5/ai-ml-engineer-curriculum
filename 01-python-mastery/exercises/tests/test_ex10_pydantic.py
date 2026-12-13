import json

import pytest
from pydantic import ValidationError

from pykata._loader import load_exercise

m = load_exercise("ex10_pydantic")


def _req(**overrides):
    body = {"model": "m", "messages": [{"role": "user", "content": "hi"}]}
    body.update(overrides)
    return json.dumps(body)


def test_valid_request_defaults_and_strip():
    req = m.parse_request(
        _req(
            messages=[
                {"role": "system", "content": "be nice"},
                {"role": "user", "content": "  hi  "},
            ]
        )
    )
    assert req.temperature == 0.7
    assert req.max_tokens == 1024
    assert req.messages[1].content == "hi"


@pytest.mark.parametrize(
    "overrides",
    [
        {"model": ""},
        {"messages": []},
        {"temperature": 3},
        {"max_tokens": 0},
        {"messages": [{"role": "tool", "content": "x"}]},
        {"messages": [{"role": "user", "content": "   "}]},
        {"messages": [{"role": "user", "content": "a"}, {"role": "assistant", "content": "b"}]},
        {
            "messages": [
                {"role": "user", "content": "a"},
                {"role": "system", "content": "s"},
                {"role": "user", "content": "b"},
            ]
        },
    ],
)
def test_invalid_requests(overrides):
    with pytest.raises(ValidationError):
        m.parse_request(_req(**overrides))


def test_parse_llm_output_with_fences_and_prose():
    text = (
        "Sure! Here is the data:\n```json\n"
        '{"vendor": "Acme", "total": 12.5, "currency": "usd", '
        '"line_items": [{"description": "bolts", "amount": 12.5}]}\n```\nAnything else?'
    )
    inv = m.parse_llm_output(text)
    assert inv is not None
    assert inv.currency == "USD"
    assert inv.line_items[0].description == "bolts"


def test_parse_llm_output_failures():
    assert m.parse_llm_output("no json here") is None
    assert m.parse_llm_output('{"vendor": "A", "total": -1, "currency": "USD"}') is None
    assert m.parse_llm_output('{"vendor": "A", "total": 1, "currency": "US"}') is None
