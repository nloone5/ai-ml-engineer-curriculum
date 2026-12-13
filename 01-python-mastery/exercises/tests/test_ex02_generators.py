import types

from pykata._loader import load_exercise

m = load_exercise("ex02_generators")


def test_read_jsonl_skips_bad_lines_and_reports():
    lines = ['{"a": 1}\n', "\n", "not json\n", "[1, 2]\n", '{"b": 2}\n']
    errors: list[str] = []
    out = list(m.read_jsonl(lines, errors))
    assert out == [{"a": 1}, {"b": 2}]
    assert len(errors) == 2
    assert errors[0].startswith("line 3")
    assert errors[1].startswith("line 4")


def test_read_jsonl_without_error_list():
    assert list(m.read_jsonl(["oops", '{"x": 1}'])) == [{"x": 1}]


def test_read_jsonl_is_a_generator():
    assert isinstance(m.read_jsonl([]), types.GeneratorType)


def test_sliding_window():
    assert list(m.sliding_window([1, 2, 3, 4], 3)) == [(1, 2, 3), (2, 3, 4)]
    assert list(m.sliding_window([1, 2], 3)) == []


def test_running_mean():
    assert list(m.running_mean([2, 4, 6])) == [2.0, 3.0, 4.0]
    assert list(m.running_mean([])) == []


def test_pipeline_lazy_and_correct():
    consumed = []

    def source():
        for line in ['{"t": "  hello  "}', '{"t": "hi"}', '{"x": 1}', "bad", '{"t": "world"}']:
            consumed.append(line)
            yield line

    result = m.pipeline(source(), "t", 3)
    assert consumed == []  # nothing read until we iterate
    assert next(result) == "hello"
    assert len(consumed) == 1
    assert list(result) == ["world"]
