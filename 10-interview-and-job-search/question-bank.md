# Question Bank

Answer **aloud**, in 1–3 minutes each. Mark ✅ when you can answer confidently, ⚠️ when shaky. Add every question you get in real interviews.

## Python & software engineering
1. What's the difference between a list and a generator? When does it matter?
2. How do decorators work? Write one that retries a function.
3. Explain the GIL. When would you use threads, processes, or asyncio?
4. How does `asyncio` achieve concurrency on one thread?
5. Mutable default arguments: what's the bug and the fix?
6. What are dataclasses vs pydantic models for?
7. How do you structure and test a Python service? How do you mock an external API?
8. How would you make an API endpoint that calls an LLM resilient (timeouts, retries, rate limits)?

## ML fundamentals
9. Supervised vs unsupervised vs self-supervised learning, with examples.
10. Explain the bias–variance trade-off.
11. What is overfitting? How do you detect and reduce it?
12. Why do we need train/validation/test splits? What is data leakage? Give 3 examples.
13. Explain gradient descent. SGD vs mini-batch vs full batch. What does the learning rate do?
14. L1 vs L2 regularization: effects and when to use each.
15. Precision, recall, F1. When do you prefer each? What does ROC-AUC measure? When is PR-AUC better?
16. Your classes are 99:1. How do you train and evaluate?
17. How does a decision tree choose splits? Random forest vs gradient boosting?
18. Why do gradient-boosted trees often beat neural nets on tabular data?
19. What is cross-validation and when is k-fold wrong (time series)?
20. How do you choose an evaluation metric for a business problem?
21. What's a confusion matrix? Walk through one.
22. Explain PCA intuitively. What's it used for?
23. How does k-means work? How do you choose k?
24. What is calibration and why does it matter?

## Deep learning
25. Explain backpropagation using the chain rule.
26. Why do we need nonlinear activation functions? ReLU vs sigmoid vs GELU.
27. What causes vanishing/exploding gradients? Fixes?
28. What do batch norm and layer norm do? Why do transformers use layer norm?
29. Dropout: what is it and why does it work?
30. Adam vs SGD. What's AdamW?
31. Your training loss isn't decreasing. Walk through your debugging steps.
32. What is transfer learning and why does it work?
33. What's cross-entropy loss and how does it relate to softmax?

## Transformers & LLMs
34. Explain self-attention: Q, K, V, scaling, masking. What are the tensor shapes?
35. Why multi-head attention?
36. Encoder-only vs decoder-only vs encoder-decoder: examples and uses.
37. What is tokenization (BPE)? Why does it matter for cost and for weird model behavior?
38. How is an LLM trained: pretraining, SFT, RLHF/DPO?
39. What do temperature and top-p do?
40. What is the KV cache? Why is inference memory-bound?
41. What limits context length? What's "lost in the middle"?
42. Why do LLMs hallucinate? How do you reduce it?
43. What are embeddings and how are embedding models trained (contrastive learning)?
44. Closed API vs self-hosted open model: how do you decide?

## RAG, agents & LLM engineering
45. Walk me through a RAG pipeline. Where can it fail?
46. How do you choose chunk size and an embedding model?
47. What is hybrid search? What does a reranker add?
48. How do you evaluate a RAG system? Retrieval vs generation metrics.
49. What is LLM-as-a-judge? How do you make sure the judge is reliable?
50. Long-context models vs RAG: trade-offs?
51. How do you get reliable structured output (JSON) from an LLM?
52. What is prompt injection? How do you defend against it, especially in agents with tools?
53. Agent vs workflow: when would you use an autonomous agent?
54. How does tool/function calling work at the API level?
55. What is MCP and what problem does it solve?
56. How would you evaluate an agent?
57. How do you cut LLM costs and latency (caching, smaller models, batching, routing)?
58. How do you monitor an LLM app in production?
59. Prompting vs RAG vs fine-tuning: how do you decide?

## Fine-tuning & serving
60. Explain LoRA. Why is it cheaper than full fine-tuning? What do rank and alpha do?
61. What is QLoRA?
62. How do you build a fine-tuning dataset? How many examples?
63. How do you know fine-tuning helped and didn't break other abilities?
64. What is quantization? INT8/INT4 trade-offs?
65. What does vLLM do (continuous batching, PagedAttention)?
66. Time-to-first-token vs tokens/sec: what affects each?

## MLOps
67. How do you version data, code and models together?
68. What is data drift vs concept drift? How do you detect them?
69. Describe a CI/CD pipeline for an ML model, including an eval gate.
70. Online vs batch inference: trade-offs.
71. How would you A/B test a new model?
72. How do you handle a model that degrades silently in production?

## Behavioral
73. Tell me about yourself (60 seconds).
74. Why AI engineering? Why now?
75. Walk me through the LLM project at your current job.
76. Tell me about a technical decision you'd make differently now.
77. Tell me about a time you had to learn something fast.
78. How do you stay current in AI?
