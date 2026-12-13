# W0 · Work LLM Integration: Case Study ⭐ (most valuable item in your portfolio)

**When:** draft by Week 10 (Feb 21); update monthly

At work you're leading the integration and fine-tuning of an open-source LLM into the company's web app. That is **professional AI engineering experience**, which most career-switchers don't have. Document it properly.

## Ground rules
- **Respect confidentiality.** No proprietary code, data, customer names, or internal numbers you're not allowed to share. Describe the problem generically ("a B2B manufacturer's internal web app"), use relative numbers ("cut handling time ~40%"), and if in doubt, ask your manager what you can say publicly.
- Keep a **private** detailed log (`journal/work-llm-log.md`, but don't push it to a public repo, or keep it outside this folder) and a **public** sanitized version.

## Keep a running log (private), starting now
For each week: what you tried, decisions made and *why*, problems hit, metrics, what you'd change. Future-you in interviews will be grateful.

## Case study structure (public version, 1–2 pages)
1. **Context:** the business problem; who the users are; why an LLM
2. **Constraints:** privacy (why open-source/self-hosted), hardware/budget, latency, accuracy needs, integration with the existing SvelteKit/Node/Prisma stack
3. **Approach:** model selection (and alternatives considered), prompting/RAG/fine-tuning decision, serving setup, how it plugs into the app
4. **Evaluation:** how you measured quality (eval set, metrics, human review), baseline vs final
5. **Results:** user impact, quality, latency, cost (relative numbers if needed)
6. **Lessons & next steps:** what went wrong, what you'd do differently, what's next

## Interview angles to prepare from it
- The prompt vs RAG vs fine-tune decision, and its evidence
- How you chose the model and how you served it
- How you got buy-in / handled stakeholders
- The hardest technical problem and how you debugged it
- What you'd do with 10× the users

## Resume bullet template
"Led integration of a self-hosted open-source LLM into the company's production web app (SvelteKit/Node/Postgres); fine-tuned it on domain data with QLoRA and built an evaluation set of N cases, improving [task] accuracy from X% to Y%."
