# P01 · docwrangler: Document Ingestion CLI

**Module:** 01 · **When:** Week 3 (Dec 28 – Jan 3) · **Time:** ~8–10 hrs

## Pitch
A command-line tool that turns a messy folder of documents (PDF, Markdown, HTML, TXT, DOCX) into clean, chunked, metadata-rich JSONL, ready for embedding. It becomes the ingestion layer of F1.

## Why it matters
Real RAG quality is mostly decided at ingestion. And this project exercises every Part A–C skill: generators, dataclasses/pydantic, Protocols, async, CLI, tests, packaging.

## Requirements
- `docwrangler ingest ./docs --out chunks.jsonl --chunk-size 400 --overlap 50`
- `docwrangler stats chunks.jsonl` → counts per file type, token-length histogram (text), duplicates found
- **Loaders behind a `Protocol`** (`Loader.load(path) -> Iterator[Document]`), one per file type; register via a dict or entry points. Libraries: `pypdf` or `pymupdf`, `markdown-it-py`/`beautifulsoup4`, `python-docx`.
- **Cleaning:** normalize whitespace, strip boilerplate (headers/footers repeated on every PDF page), fix hyphenated line breaks
- **Chunking:** structure-aware (split on headings/paragraphs first, then by size) with overlap; each chunk keeps `source`, `page`, `heading_path`, `chunk_index`, `sha256`
- **Dedup:** skip exact-duplicate chunks by hash
- **Streaming:** process files lazily (generators); never load the whole corpus into memory
- **Concurrency:** parse files concurrently (`concurrent.futures.ProcessPoolExecutor` for CPU-bound PDF parsing; explain why not asyncio in the README)
- Models: `Document`, `Chunk` as pydantic models; JSONL output via `model_dump_json()`
- CLI with **Typer**; logging with `logging` (`--verbose` flag)
- Tests: ≥ 80% coverage of chunking/cleaning logic; fixture docs in `tests/fixtures/`
- Tooling: `uv`, `ruff`, `mypy --strict` passing, GitHub Actions CI, `pyproject.toml` with a `[project.scripts]` entry point

## Stretch
- Token-based chunk sizing using a real tokenizer (`tiktoken` or a Hugging Face tokenizer)
- Incremental mode: only re-process files whose hash changed (store a manifest)
- Publish to TestPyPI

## Done when
- [ ] `uv tool install .` gives you a working `docwrangler` command
- [ ] CI is green (ruff, mypy, pytest)
- [ ] README with usage, design decisions, and a sample of output
- [ ] You've run it on the corpus you'll use for F1

## Resume bullet template
"Built a typed, tested Python CLI that ingests multi-format documents into deduplicated, structure-aware chunks for RAG (Typer, pydantic, multiprocessing, 80%+ coverage, CI)."
