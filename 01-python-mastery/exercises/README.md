# pykata: Python mastery exercises

12 test-driven exercises. Each `src/pykata/exNN_*.py` file has stubs that raise
`NotImplementedError`; the docstrings describe exactly what to build.

```bash
uv sync                                        # creates .venv, installs pydantic + pytest + ruff + mypy
uv run pytest tests/test_ex01_iterators.py -v  # one exercise at a time
uv run pytest                                  # all of them
uv run ruff check src && uv run mypy src       # lint + type-check your code
```

Rules for yourself:
1. Read the docstring, write the code, run the tests. Repeat.
2. Stuck for 30+ minutes? Read the relevant *Fluent Python* chapter or docs first, then peek at `solutions/`.
3. After the tests pass, compare with `solutions/` anyway; there's often a more idiomatic way.
4. Make your code pass `mypy src` too (add type hints everywhere).

Check the reference solutions against the tests:
```bash
PYKATA_SOLUTIONS=1 uv run pytest          # bash / WSL
$env:PYKATA_SOLUTIONS=1; uv run pytest    # PowerShell (then: Remove-Item Env:PYKATA_SOLUTIONS)
```
