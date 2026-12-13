# 04 · LLM Application Engineering (Weeks 7–10 · Jan 25 – Feb 21)

**This is the module that gets you hired.** It covers the skills at the heart of most AI Engineer postings: working with LLM APIs, prompting, structured output, embeddings and retrieval (RAG), evaluation and observability. You'll come out of it with Flagship #1 shipped.

## Objectives
- Call hosted and local models from Python with streaming, retries, structured output, and cost tracking
- Design prompts systematically and version them
- Build retrieval that actually works: chunking, embeddings, hybrid search, reranking
- **Measure quality** with an eval set and use it to make decisions
- Trace and debug LLM applications in production

---

## Part A: How LLMs work, at the level an engineer needs (Week 7, ~3 hrs)
- [ ] Tokens and tokenization (BPE); why token counts ≠ word counts; count them with a tokenizer
- [ ] Next-token prediction; autoregressive generation
- [ ] Context window; why long context is costly and lossy ("lost in the middle")
- [ ] Sampling: temperature, top-p, top-k; greedy vs sampled decoding
- [ ] Pretraining → instruction tuning (SFT) → preference tuning (RLHF/DPO); "base" vs "instruct" models
- [ ] Reasoning/"thinking" models and when their extra latency/cost is worth it
- [ ] Hallucination: why it happens, why RAG and tools reduce it
- [ ] Closed vs open-weight models; the trade-offs (quality, cost, privacy, control)

**Resources:** *The Illustrated Transformer* (Alammar); Karpathy's "Intro to Large Language Models" talk (YouTube, 1 hr); *AI Engineering* (Huyen) ch. 1–2.

## Part B: Working with models (Week 7)
- [ ] Chat completion APIs: Anthropic Messages API, OpenAI API, and Ollama (local); message roles, system prompts
- [ ] Streaming responses (and streaming them to a SvelteKit frontend via SSE; you know this side)
- [ ] **Structured outputs:** JSON mode / schema-constrained output / tool-use-as-schema; validate with pydantic; libraries like `instructor` or provider-native structured outputs
- [ ] Prompt engineering that holds up: clear instructions, role + context + task + format, examples (few-shot), XML-tagged sections, asking for reasoning before answers, prefilling/constraining output
- [ ] Prompt templates as versioned files, not inline f-strings
- [ ] Errors and limits: rate limits (429), retries with exponential backoff + jitter, timeouts
- [ ] **Cost & latency:** tokens in/out pricing, prompt caching, batching APIs, picking the smallest model that passes your evals
- [ ] Security: prompt injection, never trusting model output with side effects, secrets handling

**Resources:** Anthropic docs ("Prompt engineering", "Tool use", "Structured outputs"); OpenAI docs + Cookbook; Ollama Python library README; *AI Engineering* ch. 5 (prompt engineering).

### Lab (Week 7 deliverable): `llmkit`, your own thin client wrapper
Build a small package you'll reuse in every project:
1. A `LLMClient` `Protocol` with `complete(messages, **opts) -> Completion` and `stream(...)`.
2. Implementations for one hosted provider + Ollama.
3. `complete_structured(messages, schema: type[BaseModel]) -> BaseModel` that requests JSON and validates with pydantic, retrying once with the validation error fed back to the model.
4. Retries with backoff (reuse your ex03 decorator), timeouts, and logging of model, latency, input/output tokens, and estimated cost per call to a JSONL file.
5. Tests with a fake client (no network in unit tests).

## Part C: Retrieval & RAG (Week 8)
- [ ] What embeddings are (dense vectors capturing meaning); embedding models (API-based vs open-source via `sentence-transformers`); choosing one with the MTEB leaderboard + your own eval
- [ ] **Chunking strategies:** fixed-size with overlap, recursive/structure-aware (headings, paragraphs), semantic; chunk size trade-offs; keep metadata (source, page, heading path)
- [ ] Vector search: cosine/dot product, approximate nearest neighbor (HNSW) at a conceptual level
- [ ] **pgvector** in Postgres (you already run Postgres + Prisma); alternatives: Qdrant, Chroma, LanceDB
- [ ] Keyword search (BM25 / Postgres full-text) and **hybrid search** (combine with Reciprocal Rank Fusion)
- [ ] **Reranking** with a cross-encoder (open-source reranker or an API) on the top-k results
- [ ] Query transformations: rewriting, multi-query, HyDE (know they exist; use only if evals say so)
- [ ] Generation with **citations**: number the retrieved chunks, require the model to cite them, verify citations exist
- [ ] Failure modes: wrong chunk retrieved, right chunk but bad answer, missing knowledge → "I don't know"
- [ ] Frameworks: understand LlamaIndex/LangChain retrievers, but **build F1's core yourself first** so you understand every step; interviewers probe this

**Resources:** *AI Engineering* ch. 6 (RAG and agents); pgvector README; Sentence Transformers docs; Anthropic's "Contextual Retrieval" blog post; Eugene Yan's posts on LLM patterns.

## Part D: Evaluation & observability (Week 9)
- [ ] Why evals: LLM outputs are non-deterministic; "vibes" don't scale; evals make changes safe
- [ ] Build a **golden dataset**: 30–100 realistic questions with reference answers and the source passages that answer them. Start small; grow it from real failures.
- [ ] **Retrieval metrics:** recall@k, precision@k, MRR, nDCG (is the right chunk in the top k?)
- [ ] **Generation metrics:** faithfulness/groundedness (is the answer supported by the context?), answer relevance, correctness vs reference
- [ ] Deterministic checks first (format, citations present, length, forbidden content), then **LLM-as-judge** with a clear rubric (and validate the judge against your own labels on ~30 examples)
- [ ] Error analysis: read 50 outputs, categorize failures, fix the biggest category first (this is the highest-leverage habit in the field)
- [ ] Eval tools: Ragas, DeepEval, promptfoo, Inspect; or a 100-line pytest-style harness of your own (recommended first)
- [ ] **Tracing:** Langfuse (open source) or Arize Phoenix: see every prompt, retrieval, tool call, latency and cost per request
- [ ] Online signals: thumbs up/down, user edits, escalation rate

**Resources:** Hamel Husain, "Your AI Product Needs Evals" and his LLM-as-judge guide (hamel.dev); *AI Engineering* ch. 3–4 (evaluation); Langfuse docs quickstart.

---

## Project
**F1 · DocPilot, production-style RAG** (`../projects/F1-docpilot-rag.md`). Weeks 8–10.

## Checkpoint
- [ ] You can explain the full RAG pipeline end to end and name 3 failure points with a fix for each
- [ ] You can show a before/after eval table for at least two changes you made (e.g., chunk size, adding a reranker)
- [ ] You know your app's p50/p95 latency and cost per query
- [ ] You can explain prompt injection and how your app mitigates it
- [ ] F1 is live, and its README leads with a demo GIF and the eval results

## Interview questions this module prepares you for
- How would you build a chatbot over 10,000 internal PDFs? What would you measure?
- Your RAG system gives confident wrong answers. How do you debug it?
- Long context vs RAG: when would you use each?
- How do you choose an embedding model? A chunk size?
- How do you evaluate an LLM feature before and after launch?
- How do you reduce LLM cost by 5× without hurting quality?
