# 09 · MLOps & Production (Weeks 20–21 · Apr 26 – May 9)

The "engineer" in ML engineer. Companies hire people who can make models **reliable, reproducible, observable and cheap** in production. Your web background (deployments, CI, databases) gives you a head start; this module adds the ML-specific parts.

## Objectives
- Package and deploy ML services with Docker and CI/CD
- Track experiments and version models
- Monitor models in production and detect drift
- Deploy to at least one major cloud

## Topics

### Week 20: Reproducibility & pipelines
- [ ] Docker for ML: multi-stage builds, slim images, CUDA base images, `docker compose` for app + db + tracing
- [ ] Config management (pydantic-settings, Hydra) and seeding for reproducibility
- [ ] **Experiment tracking:** MLflow (runs, params, metrics, artifacts) or Weights & Biases
- [ ] **Model registry:** versioning, stages/aliases (staging → production), lineage
- [ ] Data validation (pandera or Great Expectations) and data versioning (DVC, or just immutable Parquet snapshots + hashes)
- [ ] Pipelines/orchestration: know Prefect / Dagster / Airflow conceptually; a Makefile or simple Prefect flow is fine for portfolio work
- [ ] **CI/CD for ML:** GitHub Actions running lint, unit tests, **eval gate** (block the merge if quality drops below threshold), image build + deploy

### Week 21: Serving & monitoring
- [ ] Serving patterns: online (FastAPI), batch, streaming; sync vs async endpoints; request batching
- [ ] Latency/throughput, autoscaling, cold starts, GPU vs CPU serving cost
- [ ] **Monitoring:** service metrics (latency, errors), model metrics (prediction distribution, confidence), data drift and concept drift (Evidently), feedback loops and delayed labels
- [ ] LLM-specific: token usage/cost dashboards, tracing (Langfuse), online evals sampled from production traffic
- [ ] Retraining triggers and shadow/canary deployments, A/B tests
- [ ] **Cloud basics** (pick one, ideally the one most common in your target DFW job postings; check them): AWS (S3, ECR, ECS/Fargate or Lambda, SageMaker, Bedrock) · GCP (Cloud Run, Vertex AI) · Azure (Container Apps, Azure ML, Azure OpenAI)
- [ ] Simple GPU hosting: Modal, Replicate, RunPod serverless, Hugging Face Inference Endpoints
- [ ] Know what Kubernetes and Ray are for; don't go deep yet

## Resources
- **Primary:** Made With ML (madewithml.com): MLOps lessons; DataTalks.Club *MLOps Zoomcamp* modules 2 (experiment tracking), 4 (deployment), 5 (monitoring)
- *Designing Machine Learning Systems* (Huyen): ch. 7–9 (deployment, distribution shift, monitoring)
- MLflow docs: tracking quickstart + model registry; Evidently docs: data drift quickstart
- FastAPI docs: "Deployment", "Bigger applications"
- One cloud's free-tier tutorials for container deploys

## Exercises
1. Take P03's model: log 5 training runs to MLflow, register the best, load it by alias in FastAPI.
2. Write a GitHub Actions workflow that runs tests and an eval script; make it fail the build if a metric drops below a threshold.
3. Simulate drift: score last month's vs this month's data with Evidently; produce the HTML report.
4. Deploy one container to a cloud provider with a public HTTPS endpoint; tear it down after (watch costs).

## Project
**F4 · Ticket Classifier System** (`../projects/F4-ticket-classifier-mlops.md`).

## Checkpoint
- [ ] You can describe your full path from commit → CI → eval gate → registry → deploy → monitor
- [ ] You can explain data drift vs concept drift with an example
- [ ] You've deployed to a major cloud at least once and can talk about the cost
