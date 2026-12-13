# 01 · Python Mastery (Weeks 1–3 · Dec 14 – Jan 3)

You have "decent" Python. The goal here is **professional** Python: the idioms, typing, testing and tooling that AI codebases (FastAPI services, data pipelines, LangChain/LlamaIndex/PyTorch source code) are full of. Reading library source code fluently is a superpower in this field.

## Objectives
By the end you can:
- Write generators, decorators and context managers without looking up the syntax
- Type-annotate everything (generics, `Protocol`, `TypedDict`, `Literal`) and pass `mypy --strict` on small projects
- Model data with `dataclasses` and **pydantic v2** (pydantic is everywhere in AI tooling: FastAPI, structured LLM output, configs)
- Write concurrent I/O code with `asyncio` (LLM apps are I/O-bound: many API calls in parallel)
- Structure, test, lint and package a project with `uv`, `pytest`, `ruff`

## Topics

### Part A: Python's core model (Week 1)
- [ ] Everything is an object; names vs values; mutability; `is` vs `==`; shallow vs deep copy
- [ ] The data model: `__repr__`, `__eq__`, `__hash__`, `__len__`, `__iter__`, `__getitem__`, `__contains__`, `__call__`
- [ ] Iterables vs iterators; the iterator protocol; `iter()` / `next()`
- [ ] Comprehensions (list/dict/set) and generator expressions; when each is right
- [ ] Generators, `yield from`, lazy pipelines (processing a 10 GB file line by line)
- [ ] `itertools`: `islice`, `chain`, `groupby`, `batched` (3.12+), `accumulate`, `product`
- [ ] Closures, first-class functions, `*args/**kwargs`, keyword-only/positional-only params
- [ ] Decorators (with and without arguments), `functools.wraps`
- [ ] Context managers: `__enter__/__exit__` and `contextlib.contextmanager`

### Part B: Types and data modeling (Week 2)
- [ ] Type hints: `list[int]`, `dict[str, Any]`, `X | None`, `Literal`, `TypedDict`, `Callable`, `TypeVar`/generics (3.12 `def f[T](x: T) -> T` syntax)
- [ ] `typing.Protocol` (structural typing) vs `abc.ABC`
- [ ] `dataclasses`: `field(default_factory=...)`, `frozen`, `slots`, `__post_init__`
- [ ] `enum.Enum` / `StrEnum`
- [ ] Exceptions: custom hierarchies, `raise ... from ...`, `try/except/else/finally`, exception groups (3.11+)
- [ ] `functools`: `cache`, `lru_cache`, `partial`, `reduce`, `singledispatch`
- [ ] `collections`: `Counter`, `defaultdict`, `deque`, `OrderedDict`
- [ ] `pathlib`, `json`, `csv`, `logging` (use `logging`, not `print`)

### Part C: Concurrency, validation, tooling (Week 3)
- [ ] `asyncio`: event loop, `async/await`, `gather`, `TaskGroup` (3.11+), `Semaphore` for rate limits, `wait_for` timeouts
- [ ] `httpx` (sync + async clients); retries with backoff (`tenacity`)
- [ ] Threads vs processes vs async: the GIL, `concurrent.futures`, when each wins (CPU vs I/O bound)
- [ ] **pydantic v2**: `BaseModel`, `Field`, validators (`field_validator`, `model_validator`), `model_dump`/`model_validate_json`, `pydantic-settings` for config
- [ ] OOP: composition over inheritance, properties, `__slots__`, operator overloading
- [ ] Project layout (`src/` layout), `pyproject.toml`, `uv` workflows, entry points/CLIs (`typer`)
- [ ] Testing: `pytest` fixtures, parametrize, `tmp_path`, `monkeypatch`, mocking HTTP
- [ ] Quality: `ruff` (lint + format), `mypy` or `pyright`, pre-commit, GitHub Actions CI

## Resources
- **Primary:** *Fluent Python* 2nd ed. Chapters to prioritize: 1 (data model), 7 (functions), 9 (decorators/closures), 13 (protocols/ABCs), 17 (iterators/generators), 18 (context managers), 19–21 (concurrency, async). Skim the rest.
- **If you'd rather go free:** Real Python articles on each topic + the official docs.
- pydantic docs: "Concepts → Models, Fields, Validators".
- uv docs: "Guides → Working on projects".
- Optional: *Architecture Patterns with Python* (free online), chapters 1–2, for how to structure larger services.

## Exercises (`exercises/`)
12 test-driven exercises. Each file in `exercises/src/pykata/` has stubs that raise `NotImplementedError` and a docstring describing the task. Make the tests pass.

```bash
cd exercises
uv sync
uv run pytest tests/test_ex01_iterators.py -v     # one exercise
uv run pytest                                      # everything
```
Reference solutions are in `exercises/solutions/`. **Only look after the tests pass or after 30 honest minutes stuck.** To check that the solutions pass the tests:
```bash
PYKATA_SOLUTIONS=1 uv run pytest          # bash
$env:PYKATA_SOLUTIONS=1; uv run pytest    # PowerShell
```

| # | Topic | Why it matters for AI work |
|---|---|---|
| 01 | Iterators & comprehensions | Batching data for embeddings/training |
| 02 | Generator pipelines | Streaming huge datasets / JSONL files |
| 03 | Decorators | Retries on flaky LLM APIs, timing, caching |
| 04 | Context managers | Timers, temporary config, resource cleanup |
| 05 | Dataclasses | Clean domain models (Documents, Chunks) |
| 06 | Protocols | Swappable embedders/LLM providers; you'll build a toy embedder + cosine search |
| 07 | Functional tools | Data transforms, config merging |
| 08 | Exceptions & validation | Robust config loading |
| 09 | asyncio | Concurrent LLM calls with rate limits and timeouts |
| 10 | pydantic | Validating LLM requests/structured outputs |
| 11 | Dunder methods | Builds intuition for NumPy/PyTorch tensor semantics |
| 12 | Algorithms | Interview warm-up (hash maps, heaps, LRU cache) |

## Project
**P01 · docwrangler** (`../projects/P01-docwrangler.md`): a typed, tested CLI that ingests a folder of documents and emits clean, chunked JSONL. You'll reuse it as the ingestion layer for F1 (RAG).

## Checkpoint (you're done when…)
- [ ] All 12 exercises pass without peeking at solutions for at least 9 of them
- [ ] You can explain the difference between an iterable and an iterator, and why generators save memory
- [ ] You can write a decorator that takes arguments from memory
- [ ] You can explain when `asyncio` helps and when it doesn't (CPU-bound work)
- [ ] P01 has CI running ruff + mypy + pytest on every push
