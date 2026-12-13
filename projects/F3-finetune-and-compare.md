# F3 · Fine-Tune & Compare: Small Open Model vs. Prompting ⭐ FLAGSHIP

**Module:** 08 · **When:** Weeks 18–19 (Apr 12 – Apr 25) · **Time:** ~25 hrs (+ ~$10–40 GPU rental if needed)

## Pitch
"Can a small fine-tuned open model match a large hosted model on a specific task, at a fraction of the cost?" Answered with data.

## Why it matters
It mirrors your work project with public data, so you can show the full method openly. It proves you can build datasets, fine-tune, evaluate rigorously, and serve open models, which ML Engineer and AI Engineer roles both value.

## Task: pick one narrow, measurable task
- **Suggested: structured extraction.** Messy text → strict JSON (e.g. equipment/vehicle listings → `{make, model, year, axle_count, gvwr, price, condition}`, or support emails → `{intent, urgency, product, entities}`). Easy to score exactly.
- Alternatives: domain classification with explanations; converting natural-language questions to SQL over a fixed schema (score by executing the SQL).

## Requirements
**Dataset**
- [ ] 1,000–3,000 training examples + **200 held-out test examples** (never used in training or prompt design)
- [ ] Source: real public text where possible; labels from a strong model + **your manual review of a sample** (document error rate)
- [ ] Dedup train vs test; dataset card on the Hugging Face Hub

**Baselines (same test set, same scoring script)**
- [ ] Small base/instruct model, zero-shot
- [ ] Small model, few-shot prompt
- [ ] Large hosted model, few-shot prompt (the "ceiling")

**Fine-tuning**
- [ ] QLoRA SFT with TRL or Unsloth on a small open-weight instruct model (~1–8B; check license)
- [ ] Track runs (W&B or MLflow): loss curves, hyperparameters (r, alpha, lr, epochs)
- [ ] At least 3 runs varying one thing (e.g. dataset size 250/1000/all, or rank) and plot the effect

**Evaluation**
- [ ] Field-level exact match / F1, JSON validity rate, latency, cost per 1k requests
- [ ] Regression check: does the fine-tuned model still answer a few general questions sensibly?
- [ ] Error analysis of the fine-tuned model's 20 worst failures

**Serving**
- [ ] Merge adapter, quantize to GGUF → run in **Ollama**, *and/or* serve with **vLLM** (OpenAI-compatible endpoint)
- [ ] Benchmark: tokens/sec, p50/p95 latency at 1 and 10 concurrent requests
- [ ] Model card on the Hugging Face Hub (intended use, data, eval results, limitations)

## Done when
- [ ] README headline table: model × (accuracy, JSON validity, latency, $ per 1k)
- [ ] Blog post: "A fine-tuned Xb model vs a frontier model on [task]: results and costs"

## Resume bullet template
"Fine-tuned a Xb open model with QLoRA on 2k curated examples for structured extraction, reaching Y% field-level F1 (vs Z% for a frontier model few-shot) at ~N× lower cost; served via vLLM; published model + dataset cards on Hugging Face."
