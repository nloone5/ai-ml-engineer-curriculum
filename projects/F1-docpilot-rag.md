# F1 · DocPilot: Production-Style RAG with Evals ⭐ FLAGSHIP

**Module:** 04 · **When:** Weeks 8–10 (Feb 1 – Feb 21) · **Time:** ~35–40 hrs

## Pitch
"Ask questions across a document collection and get accurate, **cited** answers, with an eval suite proving how accurate."

## Why it matters
RAG is the most commonly requested AI Engineer skill after Python and LLMs. Most candidates' RAG demos are a notebook calling a framework. Yours will have hybrid retrieval, reranking, citations, an eval harness with numbers that moved, tracing, a real frontend, and a live deployment.

## Corpus: pick something with real questions and real stakes
- **Suggested:** public trucking/trailer regulations & guides (e.g. FMCSA regulations, Texas DMV trailer registration/inspection guides). Domain you know, plenty of tricky lookups, and a story for interviews.
- Alternatives: a big open-source project's docs (e.g. FastAPI + Pydantic + SQLAlchemy docs); your city/county's ordinances; public company 10-K filings.
- Size: 200–2,000 pages. Big enough that naive retrieval fails sometimes.

## Architecture
```
docwrangler (P01) ──► chunks.jsonl ──► embed ──► Postgres + pgvector (+ full-text index)
                                                          │
SvelteKit UI ◄── SSE stream ◄── FastAPI /ask ◄── hybrid retrieve → rerank → generate w/ citations
                                     │
                               Langfuse traces · eval harness (CLI + CI)
```

## Requirements
**Ingestion & retrieval**
- [ ] Ingest with P01; embed with an open-source embedding model (`sentence-transformers`) *or* an API model; store vectors in **pgvector** with metadata
- [ ] Keyword search via Postgres full-text (`tsvector`) or BM25; **hybrid** merge with Reciprocal Rank Fusion
- [ ] **Reranker** (cross-encoder) on top-20 → top-5
- [ ] Metadata filters (e.g. by document/source)

**Generation**
- [ ] Prompt that numbers the chunks and requires inline citations `[1]`; post-check that every cited id exists
- [ ] Says "I don't know" when retrieval confidence is low (threshold you tune with evals)
- [ ] Streaming to the UI; model provider swappable via your `llmkit` (hosted model *and* a local Ollama model)

**Evals: the heart of the project**
- [ ] Golden set: **50+ questions** (mix of easy lookups, multi-hop, unanswerable), each with expected answer + source chunk ids. Write ~25 by hand; generate more with an LLM and *review every one*
- [ ] Retrieval metrics: recall@5, MRR
- [ ] Answer metrics: correctness (LLM-judge vs reference, judge validated on 20 hand-labeled cases), faithfulness, citation validity, abstention accuracy on unanswerables
- [ ] `make eval` prints a table and writes `evals/results/<date>.json`
- [ ] **Experiment log** in the README: at least 4 experiments (e.g. chunk 300 vs 800 tokens; vector-only vs hybrid; ± reranker; small vs large generator model) with the metric deltas, latency and cost

**Product & ops**
- [ ] SvelteKit frontend: chat UI, citations clickable to the source passage, thumbs up/down feedback stored in Postgres
- [ ] Langfuse tracing on every request
- [ ] `docker compose up` runs everything locally
- [ ] Deployed (Fly.io/Render/Railway/a small VM, or a cloud provider) with basic rate limiting so your API bill is safe
- [ ] Unit tests for chunking/retrieval/citation parsing; CI runs tests + a small "smoke eval" (10 questions)

## Stretch
- Contextual chunk headers (prepend document/section context to each chunk before embedding) and measure the effect
- Query rewriting for follow-up questions in a conversation
- Semantic caching for repeated questions
- Access control: users only retrieve documents they're allowed to see

## Done when
- [ ] Live URL works; README has demo GIF, architecture diagram, and the experiment table
- [ ] Blog post: "What moved the needle in my RAG system (and what didn't)"
- [ ] You can do a 10-minute walkthrough without notes

## Resume bullet template
"Built DocPilot, a hybrid-search RAG system (FastAPI, pgvector, cross-encoder reranking, SvelteKit) with a 60-question eval suite; improved recall@5 from X to Y and answer correctness from A% to B% through measured experiments; p95 latency Z s at $W/query."
