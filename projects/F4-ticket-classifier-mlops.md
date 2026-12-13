# F4 · Ticket Classifier System: End-to-End MLOps ⭐ FLAGSHIP

**Module:** 09 · **When:** Weeks 20–21 (Apr 26 – May 9) · **Time:** ~25 hrs

## Pitch
A production-shaped ML system that routes customer complaints/support tickets to the right team: tracked experiments, a model registry, a CI eval gate, a deployed API, and drift monitoring.

## Why it matters
This is the "ML Engineer" proof point: not the model, but **everything around it**. It also shows you can choose the right tool: a cheap classifier vs an LLM, decided by data.

## Data
**CFPB Consumer Complaint Database** (public, large, has product/issue labels and dates; good for simulating drift over time). Or any labeled ticket/complaint dataset with timestamps.

## Requirements
**Modeling**
- [ ] Baselines: TF-IDF + logistic regression; sentence-embeddings + logistic regression; LLM zero-shot (on a sample, for cost/quality comparison)
- [ ] Optional: fine-tune a small encoder (e.g. a DistilBERT/ModernBERT-class model) with Hugging Face
- [ ] Comparison table: macro-F1, latency, cost per 1k predictions, and a recommendation

**MLOps**
- [ ] Training pipeline as code (`train.py` with config), data validation step (pandera), reproducible seeds
- [ ] **MLflow:** all runs tracked; best model registered; served model loaded by alias (`@champion`)
- [ ] FastAPI service (batch + single endpoints) in Docker; health check; request logging
- [ ] **GitHub Actions:** lint + tests + **eval gate** (fail if macro-F1 on the frozen test set drops > 1 point vs champion) + build/push image
- [ ] **Drift monitoring:** train on older data, then "replay" newer months through the API; Evidently report showing data/prediction drift; a documented retraining trigger
- [ ] Deployed to a major cloud (AWS, GCP or Azure) container service; IaC optional (Terraform as stretch)
- [ ] Simple dashboard (Grafana, Evidently UI, or a SvelteKit page) with request volume, latency, prediction distribution

## Stretch
- Shadow deployment: new model scores traffic alongside the champion; compare before promoting
- Prefect flow for scheduled retraining
- Confidence-based routing: low-confidence tickets → LLM → human

## Done when
- [ ] Architecture diagram + "life of a model" section in the README (commit → CI → registry → deploy → monitor → retrain)
- [ ] Drift report screenshots and what you'd do about them
- [ ] Cloud deployment torn down or kept within free tier (document costs)

## Resume bullet template
"Built an end-to-end ticket-routing ML system (scikit-learn/Hugging Face, MLflow registry, FastAPI, GitHub Actions eval gate, Evidently drift monitoring) deployed on [cloud]; chose an embedding classifier over an LLM after benchmarking (same F1, 50× cheaper)."
