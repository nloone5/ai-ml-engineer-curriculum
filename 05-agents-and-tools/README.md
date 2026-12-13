# 05 · Agents & Tools (Weeks 11–12 · Feb 22 – Mar 7)

"Agents" means LLMs that decide which actions to take, call tools (APIs, databases, code), observe the results and keep going until the task is done. Agent experience appears more and more in job postings, and it's where a software engineer's instincts (permissions, idempotency, error handling, testing) matter most.

## Objectives
- Implement tool calling against a raw provider API, with **no framework**
- Write an agent loop and understand exactly what frameworks do for you
- Build an **MCP server** so any MCP-compatible client can use your tools
- Rebuild the same agent with a framework and judge the trade-offs
- Make agents safe and measurable: guardrails, approvals, budgets, trajectory evals

## Topics

### Week 11: Foundations
- [ ] Tool/function calling: JSON-schema tool definitions, the model's tool-call message, returning tool results, parallel tool calls
- [ ] **Workflows vs agents:** prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer, and when a fixed workflow beats an autonomous agent (often!)
- [ ] The agent loop: `while not done and steps < max_steps: call model → run tools → append results`
- [ ] Tool design: clear names/descriptions, narrow inputs, helpful error messages the model can recover from, idempotency
- [ ] State and memory: conversation history, scratchpads, summarizing long histories, long-term memory stores
- [ ] **Model Context Protocol (MCP):** what it standardizes (tools, resources, prompts), client vs server, transports (stdio, HTTP); build a server with the official Python SDK
- [ ] Frameworks: **LangGraph** (graph/state-machine agents, checkpointing, human-in-the-loop) and **Pydantic AI** (type-safe, lightweight). Learn one well; recognize the others (OpenAI Agents SDK, LlamaIndex agents, CrewAI)

### Week 12: Production concerns
- [ ] **Human-in-the-loop:** require approval for any action with side effects (send, write, delete, pay)
- [ ] Guardrails: input/output validation, allow-lists for tools per user role, max steps, max cost per task, timeouts
- [ ] Prompt injection via tool results (a malicious document telling the agent to email data out): mitigations, least privilege
- [ ] Observability: trace each step (Langfuse/Phoenix), log tool inputs/outputs
- [ ] **Evaluating agents:** task success rate on a scenario set, tool-selection accuracy, number of steps, cost; trajectory review; regression tests for previously-fixed failures
- [ ] Multi-agent systems: know the patterns (supervisor, handoffs) and why single agents with good tools usually win at first

## Resources
- **Primary:** Anthropic, "Building effective agents" (read twice); Anthropic tool-use docs; MCP docs (modelcontextprotocol.io): "Build a server" quickstart in Python
- LangGraph docs: quickstart + "human-in-the-loop" + "persistence"; or Pydantic AI docs: agents + tools + testing
- *AI Engineering* (Huyen) ch. 6, agents section
- DeepLearning.AI short courses on agents/MCP (free, ~1–2 hrs each), for a second explanation

## Exercises
1. **Raw tool calling:** a calculator + weather-stub tool; handle a model that calls 2 tools in parallel.
2. **Agent loop from scratch** (~100 lines): tools = `search_docs` (reuse F1's retriever), `run_sql` (read-only), `read_file`. Max 8 steps, cost budget, full trace printed.
3. **MCP server:** expose `run_sql` (read-only) and `search_docs` as an MCP server; connect it from an MCP client (e.g. Claude Desktop, VS Code, or your own client) and use it.
4. **Same agent in LangGraph or Pydantic AI.** Write a half-page comparison: lines of code, debuggability, what you gained/lost.

## Project
**F2 · Ops Agent** (`../projects/F2-ops-agent.md`).

## Checkpoint
- [ ] You can draw the agent loop and explain each message type sent to the model
- [ ] You can explain when *not* to use an agent
- [ ] Your agent cannot take a side-effecting action without human approval, and you have a test proving it
- [ ] You have a scenario eval set with a success rate you can quote
