# 08 · Fine-Tuning & Open Models (Weeks 18–19 · Apr 12 – Apr 25)

This module directly supports your work project (integrating and fine-tuning an open-source LLM). **If work needs it sooner, do this module right after module 05**; it only depends on modules 04–05 plus a skim of 07's Week 17.

## Objectives
- Decide rigorously between prompting, RAG, and fine-tuning
- Build a high-quality fine-tuning dataset
- Fine-tune an open-weight model with LoRA/QLoRA and prove it helped with evals
- Quantize, serve and integrate an open model behind an API

## Topics

### Week 18: When and how to fine-tune
- [ ] **Decision framework:** prompt first → add RAG for *knowledge* → fine-tune for *behavior/format/style/latency/cost* (fine-tuning is poor at adding facts)
- [ ] Fine-tuning types: full fine-tuning vs **PEFT** (LoRA, QLoRA); SFT vs preference tuning (DPO) at a conceptual level
- [ ] **LoRA:** low-rank adapters, rank `r`, `alpha`, target modules, merging adapters
- [ ] **QLoRA:** 4-bit quantized base + LoRA adapters; why it fits on consumer GPUs
- [ ] **Datasets:** chat templates, instruction/response format, train/val split, dedup, quality over quantity (hundreds–low thousands of great examples beat 50k noisy ones), synthetic data generation with a stronger model + human review
- [ ] Choosing a base model: size vs VRAM, license (check commercial-use terms!), context length, instruct vs base, tokenizer
- [ ] Tooling: Hugging Face **TRL** (`SFTTrainer`), **PEFT**, **Unsloth** (fast, low-memory), `accelerate`; Axolotl as an alternative

### Week 19: Evaluate, quantize, serve
- [ ] Evaluate fine-tuned vs base vs prompted models on the **same held-out eval set**; watch for regressions on general ability
- [ ] Overfitting signs in SFT: training loss ↓ while eval loss ↑, memorized outputs, lost generality
- [ ] Quantization formats: GGUF (llama.cpp/Ollama), AWQ/GPTQ, bitsandbytes; quality vs size trade-offs
- [ ] **Serving:** Ollama (simple, local), **vLLM** (high-throughput, OpenAI-compatible server, continuous batching, PagedAttention), llama.cpp server; Hugging Face TGI
- [ ] Inference performance: tokens/sec, time-to-first-token, batching, KV cache memory, context length cost
- [ ] Publishing: model card, dataset card, adapter vs merged weights on the Hugging Face Hub

## Resources
- **Primary:** Hugging Face TRL docs (SFTTrainer quickstart) + PEFT docs (LoRA); Unsloth docs and its free Colab notebooks
- LoRA and QLoRA papers: abstract, intro, method, figures (~1 hr)
- Sebastian Raschka's LoRA/fine-tuning articles (*Ahead of AI*)
- vLLM docs: quickstart + OpenAI-compatible server; Ollama docs: Modelfile + importing GGUF
- *AI Engineering* (Huyen) ch. 7 (fine-tuning) and ch. 8 (dataset engineering)

## Compute plan
- Local GPU with ≥8 GB VRAM: QLoRA on models up to roughly 7–8B with Unsloth (short sequences, small batch)
- Otherwise: Colab/Kaggle free GPU for ≤3B models; rent a 24–48 GB GPU (RunPod/Lambda/Modal) for a few hours (~$1–3/hr) for larger runs
- Always do a 50-step smoke test before a long run

## Exercises
1. Write a one-page "prompt vs RAG vs fine-tune" decision memo for your **work** use case (keep it private; it becomes interview material).
2. Run an Unsloth/TRL QLoRA notebook end to end on its sample dataset.
3. Convert a model to GGUF, import into Ollama with a Modelfile, and call it from your `llmkit` client.
4. Serve a small model with vLLM; load test with 20 concurrent requests; record tokens/sec and p95 latency.

## Project
**F3 · Fine-tune & Compare** (`../projects/F3-finetune-and-compare.md`).

## Checkpoint
- [ ] You can explain LoRA (what's trained, what's frozen, why it's cheap) in two minutes
- [ ] You have an eval table: base vs prompted vs fine-tuned, on the same test set
- [ ] You can explain what vLLM does better than a naive `generate()` loop
- [ ] You've applied something from this module to the work project (and written it down)
