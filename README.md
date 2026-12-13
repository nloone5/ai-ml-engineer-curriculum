# AI/ML Engineer Curriculum

A self-paced path from "web developer who knows some Python" to **hireable AI Engineer / Applied ML Engineer**, built around your timeline:

| Date | Milestone |
|---|---|
| **Dec 14, 2026** | Start (Week 1) |
| **Jan 3, 2027** | Python is solid: typed, tested, packaged, async |
| **Feb 21, 2027** | Flagship #1 shipped: production-style RAG app |
| **Mar 7, 2027** | Flagship #2 shipped (agent), portfolio v1 + resume ready |
| **Mid-March 2027** | **Start applying** |
| **Apr 25, 2027** | Flagship #3 shipped: fine-tuned open model |
| **May 9, 2027** | Flagship #4 shipped: end-to-end ML system with MLOps |
| **May–June 2027** | Interviews, offers, DFW move |

Assumed pace: **~12–15 hours/week** around a full-time job (about 1.5 hrs on 4 weeknights + 6 hrs on the weekend). If you get more time, go deeper, not faster.

---

## The strategy (read this first)

1. **Aim at the "AI Engineer" title first, "ML Engineer" second.** Most AI Engineer roles today are about taking an existing model and wrapping it in retrieval, tools, evaluation, monitoring and an API, then shipping it. That's a software-engineering job with an AI core, which is exactly where a full-stack dev has an edge. Classical "ML Engineer" roles (training models, feature pipelines, distributed training) want deeper ML; this curriculum covers that too, but in the second half.
2. **Shipped projects beat certificates.** Entry-level AI postings are scarce, and most employers expect to see an applied LLM or ML project that actually shipped. So every phase ends in something deployed, evaluated and written up.
3. **Your unfair advantages:** (a) you already ship production TypeScript/SvelteKit/Prisma apps, so your AI projects can have real frontends, auth and databases, which most candidates' projects don't; (b) you're leading an LLM integration + fine-tuning effort at work. That is professional AI experience; module 10 shows you how to document it.
4. **Evaluation is the differentiator.** Anyone can call an LLM API. Being able to show "here's my eval set, here's how quality moved when I changed X" is what separates engineers from tinkerers. Every flagship project has an eval harness.
5. **Fundamentals still matter in interviews.** You'll be asked about overfitting, precision/recall, embeddings, attention, and how a transformer works. Module 03 gets you interview-ready on concepts early (by late January), and modules 06–07 make it hands-on.

---

## Folder map

```
AI-ML-Engineer-Curriculum/
├── README.md                     ← you are here
├── ROADMAP.md                    ← week-by-week schedule with dates
├── PROGRESS.md                   ← checkbox tracker for everything
├── RESOURCES.md                  ← every book/course/doc in one place
│
├── 00-setup/                     ← WSL2, uv, CUDA/GPU, Ollama, API keys, repos
├── 01-python-mastery/            ← advanced Python + 12 tested exercises (exercises/)
├── 02-data-stack/                ← NumPy, pandas, Polars, plotting, SQL
├── 03-math-and-ml-concepts/      ← the math you actually need + ML vocabulary
├── 04-llm-engineering/           ← APIs, prompting, structured output, embeddings, RAG, evals
├── 05-agents-and-tools/          ← tool calling, MCP, agent frameworks, guardrails
├── 06-classical-ml/              ← scikit-learn, gradient boosting, validation, metrics
├── 07-deep-learning-pytorch/     ← PyTorch, backprop from scratch, transformers from scratch
├── 08-fine-tuning-open-models/   ← LoRA/QLoRA, TRL, Unsloth, serving with vLLM/Ollama
├── 09-mlops-production/          ← Docker, CI, MLflow, monitoring, cloud deploys
├── 10-interview-and-job-search/  ← question bank, system design, resume, DFW job search
│
├── projects/                     ← specs for every project (practice + flagships)
├── templates/                    ← project README + weekly log templates
└── journal/                      ← your weekly learning log (one file per week)
```

**Where to build the projects:** create each project as its own repo next to this folder, e.g. `Projects/docpilot-rag/`, `Projects/ops-agent/`. Flagship projects should be public on GitHub.

---

## How to use this

1. Do `00-setup` first (one evening).
2. Open `ROADMAP.md` every Monday. It tells you the module, the reading, and the deliverable for the week.
3. For each module, read its `README.md`: **Objectives → Topics → Resources → Exercises → Checkpoint**. Don't move on until you can pass the checkpoint honestly.
4. Tick boxes in `PROGRESS.md` as you go.
5. Every Sunday, copy `templates/weekly-log.md` into `journal/2027-W03.md` (etc.) and fill it in. 15 minutes. These logs become blog posts and interview stories later.
6. **Learn by building, not by watching.** Rule of thumb: for every hour of video/reading, spend at least an hour writing code. If a course has notebooks, retype the code instead of running it as-is.

### Weekly rhythm (suggested)

| Day | Time | What |
|---|---|---|
| Mon | 1.5 h | Read/watch the week's core material |
| Tue | 1.5 h | Exercises |
| Wed | 1.5 h | Exercises / project work |
| Thu | 1.5 h | Project work |
| Fri | off | Rest |
| Sat | 4 h | Deep project session |
| Sun | 2 h | Finish deliverable, push to GitHub, weekly log, plan next week |

From Week 12 onward, swap one weeknight for interview practice (1 coding problem + 5 concept questions).

### When you fall behind

You will, and that's fine. Priority order if you have to cut:
1. **Never cut:** the flagship projects (F1, F2) and the work case study. They get you interviews.
2. **Trim second:** optional resources, stretch goals.
3. **Defer:** modules 08 and 09 can slide past the application date; you can be learning them while interviewing.

If the work LLM project needs fine-tuning knowledge sooner, pull module 08 forward. Modules 06–09 are designed to be reorderable.

---

## Target roles (in order of fit for you, spring 2027)

1. **AI Engineer / Applied AI Engineer / LLM Engineer**: build RAG, agents, evals, LLM features. Best fit.
2. **AI Full-Stack Engineer / AI Product Engineer**: your web stack + AI. Strongest wedge.
3. **AI Solutions / Forward-Deployed Engineer**: build AI solutions with customers. Good if you like client work.
4. **ML Engineer**: training/serving models, pipelines. Reachable, but expect more ML-depth interview rounds; modules 06–09 prepare you.
5. **MLOps / ML Platform Engineer**: infrastructure-heavy; a later pivot if you like module 09.
