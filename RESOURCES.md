# Resources

**Free** unless marked 💲. ⭐ = core resource used in the roadmap; everything else is optional/reference.
Don't try to consume all of this. Each module README tells you exactly which pieces to use.

## Suggested spend (optional, ~$150–250 total)
- 💲 *AI Engineering*, Chip Huyen (the single most relevant book for your target role)
- 💲 *Hands-On Machine Learning with Scikit-Learn and PyTorch*, Aurélien Géron (Oct 2025 edition)
- 💲 *Fluent Python* (2nd ed), Luciano Ramalho
- 💲 LLM API credits: $10–20/month with a hard spending cap
- 💲 GPU rental for fine-tuning (RunPod / Lambda / Modal): ~$20–40 total
- An O'Reilly subscription covers most books here; many public libraries give free O'Reilly access, so check yours.

---

## Python
- ⭐ 💲 *Fluent Python*, 2nd ed (Ramalho): the deep "how Python really works" book
- 💲 *Effective Python* (Slatkin, latest edition): short, high-yield items
- 💲 *Robust Python* (Viafore): typing and maintainable code
- *Architecture Patterns with Python* (Percival & Gregory): free at cosmicpython.com
- ⭐ Real Python (realpython.com): tutorials on async, decorators, packaging
- ⭐ Official docs: the Python Tutorial, `typing` module docs, `asyncio` docs
- ⭐ uv docs (docs.astral.sh/uv) · Ruff docs · pytest docs (docs.pytest.org)
- mypy / Pyright docs for type checking

## Data stack
- ⭐ *Python for Data Analysis*, 3rd ed (Wes McKinney): free online at wesmckinney.com/book
- ⭐ "100 NumPy exercises" (rougier/numpy-100 on GitHub)
- *From Python to NumPy* (Nicolas Rougier): free online, great on vectorization
- ⭐ Polars user guide (docs.pola.rs)
- ⭐ Kaggle Learn: Pandas, Data Visualization, Intro to SQL, Advanced SQL
- SQLBolt, Select Star SQL (interactive SQL)
- DuckDB docs (great for SQL on local files)

## Math
- ⭐ 3Blue1Brown: *Essence of Linear Algebra*, *Essence of Calculus*, *Neural Networks* (YouTube)
- ⭐ StatQuest with Josh Starmer (YouTube): stats + ML concepts, very clear
- *Mathematics for Machine Learning* (Deisenroth, Faisal, Ong): free PDF at mml-book.github.io
- Khan Academy: Statistics & Probability
- Seeing Theory (Brown University): visual probability

## Classical ML
- ⭐ 💲 *Hands-On ML with Scikit-Learn and PyTorch* (Géron), Part I
- ⭐ scikit-learn User Guide (scikit-learn.org)
- ⭐ Google Machine Learning Crash Course (developers.google.com/machine-learning/crash-course)
- *An Introduction to Statistical Learning with Applications in Python* (ISLP): free at statlearning.com
- Andrew Ng's *Machine Learning Specialization* (Coursera; audit is free)
- Kaggle Learn: Intro to ML, Intermediate ML, Feature Engineering

## Deep learning
- ⭐ Andrej Karpathy, *Neural Networks: Zero to Hero* (YouTube): micrograd, makemore, Let's build GPT
- ⭐ PyTorch tutorials: "Learn the Basics" (pytorch.org/tutorials)
- ⭐ fast.ai *Practical Deep Learning for Coders* (course.fast.ai)
- *Dive into Deep Learning* (d2l.ai): free, code-first
- *Understanding Deep Learning* (Simon Prince): free PDF at udlbook.github.io
- ⭐ *The Illustrated Transformer* (Jay Alammar, jalammar.github.io)
- ⭐ Hugging Face LLM Course (huggingface.co/learn)
- 💲 *Build a Large Language Model (From Scratch)* (Sebastian Raschka): deep dive, great for later

## LLM engineering, RAG and evals
- ⭐ 💲 *AI Engineering* (Chip Huyen): the reference book for this career
- 💲 *Hands-On Large Language Models* (Alammar & Grootendorst): very visual
- ⭐ Anthropic docs: prompt engineering guide, tool use, structured outputs (docs.claude.com) + Anthropic's cookbook repos on GitHub
- ⭐ OpenAI docs + OpenAI Cookbook (cookbook.openai.com)
- ⭐ Ollama docs (run open models locally)
- ⭐ pgvector (github.com/pgvector/pgvector): vector search in Postgres, which you already know
- Sentence Transformers docs (sbert.net) · MTEB leaderboard (picking embedding models)
- ⭐ Hamel Husain's writing on evals (hamel.dev): especially "Your AI Product Needs Evals"
- ⭐ Eugene Yan (eugeneyan.com): patterns for building LLM systems
- Simon Willison's blog (simonwillison.net): practical, current LLM engineering
- DeepLearning.AI short courses (many free; 1–2 hrs each on RAG, agents, evals, etc.)
- Observability/evals tools: Langfuse (open source, self-hostable), Arize Phoenix, Ragas, DeepEval, promptfoo, Inspect

## Agents
- ⭐ Anthropic, "Building effective agents" (anthropic.com engineering blog)
- ⭐ Model Context Protocol docs (modelcontextprotocol.io) + official Python SDK
- ⭐ LangGraph docs · Pydantic AI docs
- LlamaIndex docs (strong on RAG + agents over documents)
- OpenAI Agents SDK docs (compare patterns)

## Fine-tuning and open models
- ⭐ Hugging Face PEFT docs + TRL docs (SFTTrainer)
- ⭐ Unsloth docs + free Colab notebooks (fast, low-VRAM fine-tuning)
- LoRA paper (Hu et al., 2021) · QLoRA paper (Dettmers et al., 2023): read abstracts + method sections
- ⭐ vLLM docs · llama.cpp / GGUF · Ollama Modelfile docs
- Sebastian Raschka's *Ahead of AI* newsletter (fine-tuning deep dives)

## MLOps and production
- ⭐ 💲 *Designing Machine Learning Systems* (Chip Huyen)
- ⭐ Made With ML (madewithml.com): free, production-first ML course
- ⭐ DataTalks.Club *MLOps Zoomcamp* (free, on GitHub)
- ⭐ FastAPI docs · Docker docs · GitHub Actions docs
- ⭐ MLflow docs · Evidently docs (drift monitoring)
- Full Stack Deep Learning (2022 lectures, free)

## Interviews
- ⭐ *Introduction to Machine Learning Interviews* (Chip Huyen): free at huyenchip.com/ml-interviews-book
- ⭐ NeetCode 150 (neetcode.io): coding practice, do it in Python
- 💲 *Machine Learning System Design Interview* (Aminian & Xu, ByteByteGo)
- 💲 *Generative AI System Design Interview* (Aminian & Sheng, ByteByteGo)
- Pramp / interviewing.io: mock interviews

## Staying current (pick 2, skim weekly)
- Latent Space (podcast + newsletter): the "AI Engineer" community
- The Batch (DeepLearning.AI): weekly news
- Simon Willison's blog
- Hugging Face blog
- Interconnects (Nathan Lambert): post-training/open models
- Ahead of AI (Raschka)
