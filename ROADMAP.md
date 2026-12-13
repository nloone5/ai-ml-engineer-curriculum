# Roadmap: Week by Week

Weeks start on Monday. ~12–15 hrs/week. **Bold** = the deliverable that must exist by Sunday night.

Legend: 📘 learn · 🛠️ build · 🎯 milestone · 💼 job search

---

## Phase 0–1: Setup + Python Mastery (Dec 14 – Jan 3)

| Wk | Dates | Focus | Deliverable |
|---|---|---|---|
| 1 | Dec 14–20 | 📘 `00-setup` (one evening). 📘 `01-python-mastery` Part A: data model, iterators/generators, comprehensions, decorators, context managers. 🛠️ Exercises ex01–ex04 | **Dev env working (WSL2 + uv + Git + GPU check). ex01–ex04 green.** |
| 2 | Dec 21–27 | *(Holiday week, lighter)* 📘 Part B: typing, dataclasses, Protocols, error handling, functools. 🛠️ ex05–ex08 | **ex05–ex08 green** |
| 3 | Dec 28–Jan 3 | 📘 Part C: async, pydantic, OOP, packaging (uv, ruff, pytest). 🛠️ ex09–ex12. 🛠️ Start + finish **P01 docwrangler** | 🎯 **All 12 exercises green. P01 on GitHub with tests + CI.** |

## Phase 2: Data Stack + Math + ML Concepts (Jan 4 – Jan 24)

| Wk | Dates | Focus | Deliverable |
|---|---|---|---|
| 4 | Jan 4–10 | 📘 `02-data-stack`: NumPy (broadcasting, vectorization), pandas, Polars. 📘 `03-math` linear algebra (3Blue1Brown). | **NumPy drills done; linear-regression-with-gradient-descent in pure NumPy** |
| 5 | Jan 11–17 | 📘 Plotting, SQL (window functions), data cleaning. 📘 `03-math` calculus + probability/stats. 🛠️ Start **P02 EDA report** | **P02 dataset loaded, cleaned, 5+ charts** |
| 6 | Jan 18–24 | 📘 `03-math` ML concepts crash course (train/val/test, overfitting, metrics, gradient descent). 🛠️ Finish P02. | 🎯 **P02 published. Can answer the "ML fundamentals" interview questions in module 10.** |

## Phase 3: LLM Application Engineering (Jan 25 – Feb 21)

| Wk | Dates | Focus | Deliverable |
|---|---|---|---|
| 7 | Jan 25–31 | 📘 `04-llm-engineering` Parts A–B: how LLMs work (high level), APIs (Anthropic/OpenAI/Ollama), prompting, structured outputs, streaming, cost/latency. 🛠️ Lab exercises 1–4 | **Provider-agnostic LLM client wrapper with structured output + retries + token/cost logging** |
| 8 | Feb 1–7 | 📘 Part C: embeddings, chunking, vector search (pgvector), hybrid search, reranking. 🛠️ Start **F1 DocPilot (RAG)**: ingestion + retrieval | **F1 retrieval working on your corpus; retrieval eval (recall@k) baseline** |
| 9 | Feb 8–14 | 📘 Part D: evals (golden sets, LLM-as-judge, RAG metrics), tracing (Langfuse). 🛠️ F1: generation with citations, eval harness, SvelteKit UI | **F1 end-to-end locally, eval report v1** |
| 10 | Feb 15–21 | 🛠️ F1: Docker, deploy, README, demo video, write-up. 💼 Draft **W0 work case study**. | 🎯 **F1 SHIPPED (live URL + repo + eval numbers + write-up)** |

## Phase 4: Agents & Tools + Portfolio v1 (Feb 22 – Mar 7)

| Wk | Dates | Focus | Deliverable |
|---|---|---|---|
| 11 | Feb 22–28 | 📘 `05-agents-and-tools`: tool calling, agent loop from scratch, MCP, LangGraph/Pydantic AI. 🛠️ Start **F2 Ops Agent** | **Agent loop from scratch (no framework) + first MCP server** |
| 12 | Mar 1–7 | 🛠️ F2: human-in-the-loop approvals, guardrails, trajectory evals, deploy. 💼 Resume, LinkedIn, GitHub profile README (module 10). Start weekly interview practice. | 🎯 **F2 SHIPPED. Portfolio v1: F1 + F2 + W0 case study. Resume v1 reviewed.** |

## Phase 5: Classical ML (Mar 8 – Mar 21) + 💼 Applications start

| Wk | Dates | Focus | Deliverable |
|---|---|---|---|
| 13 | Mar 8–14 | 📘 `06-classical-ml`: scikit-learn API, pipelines, linear/logistic regression, trees, cross-validation. 🛠️ Start **P03 price predictor** (reuses P02 data). 💼 **Start applying: 5–10 targeted apps/week** | **P03 baseline + CV score** |
| 14 | Mar 15–21 | 📘 Gradient boosting (XGBoost/LightGBM), feature engineering, imbalanced data, tuning (Optuna), SHAP. 🛠️ Finish P03 + FastAPI endpoint | 🎯 **P03 published** |

## Phase 6: Deep Learning with PyTorch (Mar 22 – Apr 11)

| Wk | Dates | Focus | Deliverable |
|---|---|---|---|
| 15 | Mar 22–28 | 📘 `07-deep-learning`: Karpathy micrograd + makemore part 1. Tensors, autograd. 🛠️ **P04 part 1**: micrograd re-implemented | **Your own autograd engine passes gradient checks** |
| 16 | Mar 29–Apr 4 | 📘 PyTorch training loop, MLPs, CNNs, regularization, GPU training (Colab/Kaggle if no local GPU). 🛠️ P04 part 2: image classifier | **Classifier trained, learning curves plotted** |
| 17 | Apr 5–11 | 📘 Attention + transformers from scratch (Karpathy "Let's build GPT"). Hugging Face `transformers` + `datasets`. 🛠️ P04 part 3: tiny GPT | 🎯 **Tiny GPT generates text; P04 write-up published** |

## Phase 7: Fine-Tuning & Open Models (Apr 12 – Apr 25)

| Wk | Dates | Focus | Deliverable |
|---|---|---|---|
| 18 | Apr 12–18 | 📘 `08-fine-tuning`: when to fine-tune vs RAG vs prompt, LoRA/QLoRA, PEFT, TRL SFT, dataset building. 🛠️ Start **F3 Fine-tune & Compare** | **Dataset built + baseline evals for base and prompted models** |
| 19 | Apr 19–25 | 🛠️ F3: QLoRA training, eval comparison, quantize/export, serve via vLLM or Ollama, model card on Hugging Face Hub | 🎯 **F3 SHIPPED. Apply learnings to the work project.** |

## Phase 8: MLOps & Production (Apr 26 – May 9)

| Wk | Dates | Focus | Deliverable |
|---|---|---|---|
| 20 | Apr 26–May 2 | 📘 `09-mlops`: Docker deep-dive, GitHub Actions, MLflow tracking + registry, data validation. 🛠️ Start **F4 Ticket Classifier System** | **Training pipeline logs to MLflow; model registered** |
| 21 | May 3–9 | 📘 Serving, monitoring + drift (Evidently), cloud deploy (AWS/GCP basics). 🛠️ F4: CI eval gate, deploy, dashboard | 🎯 **F4 SHIPPED. Portfolio v2 complete.** |

## Phase 9: Interview Sprint + Move (May 10 – June)

| Wk | Dates | Focus |
|---|---|---|
| 22 | May 10–16 | 💼 `10-interview`: ML system design practice (2 full mock designs), question bank review, refresh weak areas |
| 23+ | May 17 → | 💼 Interviews. Keep 3–5 hrs/week of building (a small feature on a flagship, a blog post) so your GitHub stays active. Pick a "depth" track from the list below. |

---

## After you land the job: depth tracks (pick one or two)

- **LLM internals:** Raschka *Build a Large Language Model (From Scratch)*, cover to cover; read the Llama/Qwen/DeepSeek technical reports.
- **Inference optimization:** KV cache, batching, quantization (GPTQ/AWQ/GGUF), speculative decoding, vLLM internals.
- **RL & post-training:** RLHF, DPO, GRPO; Hugging Face TRL deep-dive.
- **ML systems at scale:** distributed training (FSDP/DeepSpeed), Ray, Kubernetes, feature stores.
- **Math deepening:** *Mathematics for Machine Learning* (Deisenroth) properly, plus *Understanding Deep Learning* (Prince).
- **Multimodal:** vision-language models, speech (Whisper), diffusion.

---

## Key checkpoints (be honest with yourself)

- **Jan 3:** Can you write a typed, tested, async Python package from scratch without looking things up constantly?
- **Jan 24:** Can you explain overfitting, bias/variance, precision vs recall, and gradient descent to a non-ML engineer?
- **Feb 21:** Can you show someone a live RAG app *and* a table of eval numbers that improved over time?
- **Mar 7:** Could a hiring manager understand what you built and why it's good in 60 seconds from your GitHub?
- **Apr 11:** Can you explain self-attention on a whiteboard and write a PyTorch training loop from memory?
- **May 9:** Can you describe how you'd deploy, monitor and retrain a model in production?
