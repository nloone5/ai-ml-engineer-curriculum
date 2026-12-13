# Projects

Two kinds:
- **Practice projects (P01–P04):** cement a module's skills. Public on GitHub, but smaller in scope.
- **Flagships (F1–F4) + W0:** portfolio pieces aimed at hiring managers. Deployed, evaluated, documented, written up.

| ID | Project | Module | Weeks | What it proves |
|---|---|---|---|---|
| P01 | [docwrangler](P01-docwrangler.md): document ingestion CLI | 01 | 3 | Professional Python: typed, tested, packaged, CI |
| P02 | [EDA report](P02-eda-report.md) | 02–03 | 5–6 | Data wrangling, visualization, analytical thinking |
| **F1** | [DocPilot](F1-docpilot-rag.md): production RAG with evals | 04 | 8–10 | Core AI Engineer skill set: retrieval, generation, evals, observability, full-stack delivery |
| **F2** | [Ops Agent](F2-ops-agent.md): tool-using agent + MCP | 05 | 11–12 | Agents done safely: tools, MCP, approvals, trajectory evals |
| **W0** | [Work LLM case study](W0-work-llm-case-study.md) | 10 | 10 → ongoing | Real professional AI experience |
| P03 | [Price predictor](P03-price-predictor.md) | 06 | 13–14 | Classical ML rigor: pipelines, CV, boosting, SHAP |
| P04 | [Neural nets from scratch](P04-neural-nets-from-scratch.md) | 07 | 15–17 | You understand what's inside the models |
| **F3** | [Fine-tune & Compare](F3-finetune-and-compare.md) | 08 | 18–19 | Open models: datasets, QLoRA, evals, serving |
| **F4** | [Ticket Classifier System](F4-ticket-classifier-mlops.md) | 09 | 20–21 | MLOps: tracking, registry, CI eval gate, monitoring, cloud |

## Rules for every project
1. **Own repo**, created next to this curriculum folder (e.g. `Projects/docpilot-rag/`). Use `templates/project-README.md`.
2. `uv` + `ruff` + `pytest` + GitHub Actions from the first commit.
3. **Write the eval before the feature** where possible (flagships).
4. Small commits with real messages; a public history is part of the portfolio.
5. Finish with a write-up: what you built, the decisions, the numbers, what you'd do next.
6. Timebox. "Shipped and documented" beats "perfect and unfinished." Put leftover ideas in a "Future work" section.

## Using AI coding assistants
Use them; that's how the job works now. But for the **learning** projects (P01, P04, exercises), write the core logic yourself first. For flagships, use assistants freely for boilerplate (UI, Docker, CI), but make sure you could explain and rewrite every line of the AI core in an interview.
