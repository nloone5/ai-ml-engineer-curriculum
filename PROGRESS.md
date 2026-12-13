# Progress Tracker

Tick boxes as you go (`- [x]`). VS Code's Markdown preview renders these as checkboxes.

## 00 · Setup
- [x] WSL2 + Ubuntu installed, VS Code connected to WSL
- [x] `uv` installed, Python 3.12+ via `uv python install`
- [x] Git configured, SSH key on GitHub
- [x] GPU check done (`nvidia-smi` in WSL, or noted "no CUDA GPU: use Colab/Kaggle")
- [x] PyTorch installed and `torch.cuda.is_available()` checked
- [x] Ollama reachable from Python, one small model pulled
- [x] API key for at least one hosted LLM provider, with a spending cap set
- [x] Docker Desktop (WSL backend) running `hello-world`
- [ ] This curriculum folder is a Git repo pushed to GitHub (public learning log)

## 01 · Python Mastery
- [ ] Part A: data model, iterators, generators, decorators, context managers
- [ ] Part B: typing, dataclasses, Protocols, exceptions, functools/itertools
- [ ] Part C: asyncio, pydantic, OOP/dunders, packaging + tooling
- [ ] ex01 iterators · [ ] ex02 generators · [ ] ex03 decorators · [ ] ex04 context managers
- [ ] ex05 dataclasses · [ ] ex06 protocols · [ ] ex07 functional · [ ] ex08 errors
- [ ] ex09 async · [ ] ex10 pydantic · [ ] ex11 dunders · [ ] ex12 algorithms
- [ ] **P01 docwrangler** shipped (tests + CI + README)

## 02 · Data Stack
- [ ] NumPy: broadcasting, vectorization, linear algebra ops
- [ ] Linear regression via gradient descent in pure NumPy
- [ ] pandas: groupby, merge, pivot, time series, method chaining
- [ ] Polars: lazy queries, expressions
- [ ] Plotting: matplotlib + seaborn (+ plotly optional)
- [ ] SQL: joins, CTEs, window functions (DuckDB or Postgres)
- [ ] **P02 EDA report** published

## 03 · Math & ML Concepts
- [ ] Linear algebra: vectors, dot products, matrices, matmul, (eigen) intuition
- [ ] Calculus: derivatives, chain rule, gradients, partial derivatives
- [ ] Probability & stats: distributions, Bayes, expectation/variance, hypothesis tests, MLE intuition
- [ ] ML concepts: supervised/unsupervised, loss, gradient descent, overfitting, bias/variance, regularization, train/val/test, metrics
- [ ] Can answer the ML fundamentals questions in `10-interview-and-job-search`

## 04 · LLM Engineering
- [ ] Part A: tokens, context windows, sampling, how a transformer generates text (high level)
- [ ] Part B: APIs, prompting, structured outputs, streaming, tool-free patterns, cost/latency
- [ ] Part C: embeddings, chunking, vector DBs, hybrid search, reranking
- [ ] Part D: evals, LLM-as-judge, RAG metrics, tracing/observability
- [ ] Lab 1–4 done (LLM client wrapper)
- [ ] **F1 DocPilot** shipped (live + repo + eval report + write-up)

## 05 · Agents & Tools
- [ ] Tool calling with raw API (no framework)
- [ ] Agent loop from scratch
- [ ] Built an MCP server + connected it to a client
- [ ] Built the same agent in one framework (LangGraph or Pydantic AI)
- [ ] Guardrails, human-in-the-loop, trajectory evals
- [ ] **F2 Ops Agent** shipped

## 💼 Portfolio v1 (by Mar 7)
- [ ] **W0 work case study** written (NDA-safe)
- [ ] GitHub profile README with pinned F1, F2, P01
- [ ] Resume v1 (AI-focused) reviewed by someone
- [ ] LinkedIn headline + about updated
- [ ] Applications started (target 5–10/week)

## 06 · Classical ML
- [ ] scikit-learn estimator API, pipelines, ColumnTransformer
- [ ] Linear/logistic regression, trees, random forests, kNN, k-means, PCA
- [ ] Cross-validation, leakage, metrics for regression + classification
- [ ] XGBoost/LightGBM, Optuna tuning, SHAP explanations
- [ ] **P03 price predictor** shipped

## 07 · Deep Learning (PyTorch)
- [ ] Karpathy: micrograd, makemore (parts 1–2), Let's build GPT
- [ ] PyTorch tensors, autograd, nn.Module, DataLoader, training loop from memory
- [ ] CNN image classifier trained on GPU
- [ ] Attention + transformer block implemented from scratch
- [ ] Hugging Face transformers + datasets basics
- [ ] **P04 from-scratch neural nets** shipped

## 08 · Fine-Tuning & Open Models
- [ ] Can explain when to prompt vs RAG vs fine-tune
- [ ] LoRA/QLoRA concepts (rank, alpha, target modules, quantization)
- [ ] SFT with TRL (or Unsloth) on a custom dataset
- [ ] Quantize/export and serve with vLLM or Ollama
- [ ] **F3 Fine-tune & Compare** shipped (model card on HF Hub)

## 09 · MLOps & Production
- [ ] Multi-stage Dockerfiles, docker compose
- [ ] GitHub Actions CI: lint, test, eval gate
- [ ] MLflow tracking + model registry
- [ ] Monitoring + drift detection
- [ ] One cloud deploy (AWS, GCP or Azure) of a model endpoint
- [ ] **F4 Ticket Classifier System** shipped

## 10 · Interview Readiness
- [ ] 60+ coding problems in Python (NeetCode-style), timed
- [ ] ML fundamentals question bank: can answer all aloud
- [ ] LLM/RAG/agents question bank: can answer all aloud
- [ ] 4 system design mocks done (2 LLM systems, 2 classic ML systems)
- [ ] 6 STAR stories written
- [ ] 2 mock interviews with another person
