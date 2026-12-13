# System Design Practice

Do one prompt per week from Week 14. 45 minutes, on paper or a whiteboard tool, talking out loud. Then compare against the resources and write down what you missed.

## Framework (use every time)
1. **Clarify requirements** (5 min): users, scale (QPS, docs, data size), latency budget, quality bar, cost budget, privacy/compliance, online vs batch.
2. **Define success metrics** (3 min): offline (e.g. recall@k, F1, faithfulness) *and* online/business (resolution rate, CTR, cost per request).
3. **Data** (5 min): sources, labeling, freshness, PII, how you'd build the eval set.
4. **High-level architecture** (10 min): boxes and arrows. Ingestion → storage → model(s) → serving → feedback.
5. **Deep dive** (10 min): the hardest component (retrieval quality, model choice, latency).
6. **Evaluation & iteration** (5 min): offline evals, LLM-as-judge validation, A/B tests, error analysis loop.
7. **Production concerns** (5 min): monitoring, drift, cost, failure modes, fallbacks, security (prompt injection), rollout.
8. **Trade-offs & what you'd do next** (2 min).

## LLM / AI Engineer prompts
1. **Internal knowledge assistant** over 50k documents (PDFs, wiki, tickets) for 5,000 employees, with access control (users only see docs they're allowed to see).
2. **Customer support agent** that can look up orders, issue refunds (≤ $50 without approval), and escalate to humans. Must be safe and auditable.
3. **Document extraction pipeline:** 10k invoices/day (scanned + digital) → structured JSON into an ERP; 99% field accuracy target.
4. **Code review assistant** that comments on pull requests for a 200-engineer company.
5. **Semantic search** for an e-commerce catalog of 2M products, with typo tolerance and filters.
6. **LLM gateway** for a company: routing between providers, caching, rate limits, cost tracking, PII redaction, fallbacks.
7. **Meeting summarizer** that produces action items and syncs them to a task tracker.
8. **Text-to-SQL analytics assistant** for business users over a data warehouse.

## Classic ML system prompts
9. **Price prediction** for used trailers/vehicles on a marketplace.
10. **Fraud detection** for card transactions in real time (< 100 ms).
11. **Recommendation system** for a content platform (candidate generation + ranking).
12. **Demand forecasting** for inventory across 500 stores.
13. **Support-ticket routing** classifier with 40 categories and shifting topics.
14. **Search ranking** for a job board.

## Resources
- *Generative AI System Design Interview* (Aminian & Sheng)
- *Machine Learning System Design Interview* (Aminian & Xu)
- *Designing Machine Learning Systems* and *AI Engineering* (Huyen)
- Chip Huyen's free *Introduction to ML Interviews* book
- Eugene Yan's "Patterns for Building LLM-based Systems & Products"
