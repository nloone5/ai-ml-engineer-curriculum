# 10 · Interviews & Job Search (runs from Week 12 · Mar 1 onward)

Files in this module:
- `README.md`: positioning, resume, portfolio, application plan (this file)
- `question-bank.md`: concept questions to practice answering aloud
- `system-design.md`: LLM and ML system design practice prompts + a framework

---

## 1. Your positioning

> **"Full-stack engineer who ships production AI features end to end."**

Your story: B.S. Software Engineering → full-stack developer shipping a production SvelteKit/TypeScript/Prisma app → **led the integration and fine-tuning of an open-source LLM into the company's web app** → built a portfolio of evaluated, deployed AI systems (RAG, agents, fine-tuning, MLOps).

That story makes you a strong fit for **AI Engineer** and **AI Full-Stack/Product Engineer** roles, because you can own the whole feature: UI, API, retrieval, model, evals, deployment.

## 2. The work project = your most valuable asset
Write the **W0 case study** (`../projects/W0-work-llm-case-study.md`) by Week 10. Keep notes *now*, while it's happening: decisions, numbers, trade-offs. In interviews, "here's what I shipped at work and how I measured it" beats any side project.

## 3. Resume (AI-focused version)
- **One page.** Header → 2-line summary → Experience → Projects (3–4 flagships) → Skills → Education.
- Every bullet = **action + what + measurable result**. Examples:
  - "Led integration of an open-source LLM into the company web app (SvelteKit/Node); built evaluation set of N cases; improved task accuracy from X% to Y% via fine-tuning."
  - "Built DocPilot, a hybrid-search RAG system (pgvector + BM25 + reranker) with citation-grounded answers; raised retrieval recall@5 from 0.62 to 0.88 through chunking and reranking experiments."
- Skills line grouped: *Languages:* Python, TypeScript, SQL · *AI/ML:* PyTorch, Hugging Face, scikit-learn, RAG, agents, MCP, LoRA/QLoRA, evals · *Infra:* FastAPI, Docker, Postgres/pgvector, GitHub Actions, MLflow, [cloud].
- Mirror the language of each posting (ATS keyword matching), but only claim what you can defend in an interview.

## 4. Portfolio checklist (by Mar 7)
- [ ] GitHub profile README: one-line positioning, pinned repos (F1, F2, P01 → later F3, F4)
- [ ] Each flagship README starts with: **one-sentence pitch, demo GIF/video, live link, architecture diagram, eval results table, "what I learned / what I'd do next"**
- [ ] Each flagship has a short write-up (blog post on dev.to/Hashnode/your own site, or a LinkedIn article). Writing proves understanding
- [ ] LinkedIn: headline like "Software Engineer · AI/LLM Applications · Python & TypeScript"; feature F1/F2
- [ ] A 2–3 minute Loom walkthrough per flagship (recruiters watch these)

## 5. Where to look (DFW + remote)
- Your move lands you in a big enterprise market. Large DFW-area employers (airlines, telecom, banking/fintech, insurance, healthcare, retail, semiconductors, automotive) increasingly have AI/ML teams. Search their career sites directly, and check what each one actually lists before investing time.
- Also target: AI startups and scale-ups (remote or hybrid), consulting firms building AI solutions for clients, and companies hiring "AI Engineer" in their product teams.
- Search titles: *AI Engineer, Applied AI Engineer, LLM Engineer, GenAI Engineer, AI Software Engineer, Full Stack Engineer (AI), ML Engineer, AI Solutions Engineer, Forward Deployed Engineer*.
- Channels in order of effectiveness: **referrals** > recruiter outreach > direct applications. Join DFW meetups (search Meetup for Dallas AI / Python / ML groups) starting in March; go in person after the move.
- Note your location status in applications ("relocating to DFW in May 2027").

## 6. Application plan
| Period | Target |
|---|---|
| Mar 1–14 | Polish resume/portfolio; make a tracker (sheet: company, role, date, status, contact, notes); line up 3 referrals |
| Mar 15 → | **5–10 tailored applications/week**, 2–3 networking messages/week |
| Ongoing | Every rejection after an interview → write down the questions you struggled with → add them to `question-bank.md` |

## 7. Interview loop prep
Typical AI Engineer loop: recruiter screen → technical screen (coding or AI concepts) → take-home or live build → system design (LLM system) → behavioral → hiring manager.

**Weekly practice from Week 12 (~3 hrs/week):**
- 3 coding problems (NeetCode 150, Python, 25-min timer). Priority: arrays/hashing, two pointers, sliding window, stacks, binary search, trees/graphs BFS/DFS, heaps. Aim for 60+ by May.
- 10 concept questions from `question-bank.md`, answered **aloud** (record yourself occasionally)
- From Week 14: one system design prompt from `system-design.md` every week (45 min, on paper/whiteboard)
- From Week 19: 2+ mock interviews with a person (Pramp, interviewing.io, or a friend in tech)

**Take-homes:** treat them like a mini flagship: tests, README, eval, clear trade-offs section. Your `llmkit` package will save you hours.

## 8. Behavioral: prepare 6 STAR stories
Write each in `journal/` (Situation, Task, Action, Result, what you learned):
1. Leading the LLM integration at work (ambiguity, initiative)
2. A technical decision you made with trade-offs (e.g. fine-tune vs RAG)
3. A hard bug you tracked down
4. A time you shipped under a deadline
5. A disagreement and how you resolved it
6. Why the move into AI, and how you taught yourself (this curriculum *is* the answer)

## Checkpoint
- [ ] Resume reviewed by at least one engineer and one recruiter-type person
- [ ] You can give your 60-second "tell me about yourself" smoothly
- [ ] You can walk through F1 for 10 minutes, including trade-offs and eval results, without notes
