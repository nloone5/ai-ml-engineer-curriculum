# 07 · Deep Learning with PyTorch (Weeks 15–17 · Mar 22 – Apr 11)

This is where "AI engineer who calls APIs" becomes "engineer who understands what's inside the model." Building backprop and a tiny GPT yourself is the single best way to make transformers, fine-tuning and inference optimization make sense, and it gives you confident answers in interviews.

## Objectives
- Implement automatic differentiation from scratch (micrograd)
- Write a PyTorch training loop from memory, train on a GPU, and debug training problems
- Implement self-attention and a transformer block from scratch
- Use Hugging Face `transformers`, `datasets` and `tokenizers` fluently

## Topics

### Week 15: Neural nets from first principles
- [ ] Neurons, layers, activation functions (ReLU, GELU, sigmoid, tanh), why nonlinearity matters
- [ ] Computational graphs and **backpropagation** (the chain rule from module 03, automated)
- [ ] PyTorch tensors: creation, dtype, device, broadcasting (same rules as NumPy), `view`/`reshape`, `permute`
- [ ] `autograd`: `requires_grad`, `.backward()`, `.grad`, `torch.no_grad()`
- [ ] Bigram language model; character-level MLP language model (makemore 1–2)

### Week 16: Training real models
- [ ] `nn.Module`, `nn.Linear`, `nn.Sequential`, parameters, `state_dict`
- [ ] `Dataset` / `DataLoader`, batching, shuffling
- [ ] **The training loop:** forward → loss → `zero_grad` → `backward` → `step`; eval mode vs train mode
- [ ] Losses (MSE, cross-entropy), optimizers (SGD, **AdamW**), learning-rate schedules (warmup + cosine)
- [ ] Initialization, batch norm / layer norm, dropout, weight decay
- [ ] Diagnosing training: loss curves, overfitting a single batch as a sanity check, exploding/vanishing gradients, gradient clipping
- [ ] GPU training: `.to(device)`, mixed precision (`torch.autocast`, bf16), memory (batch size vs VRAM)
- [ ] CNNs (convolutions, pooling) and **transfer learning** from a pretrained model

### Week 17: Transformers
- [ ] Embeddings + positional information (learned, sinusoidal, RoPE at a conceptual level)
- [ ] **Self-attention:** queries, keys, values; scaled dot-product; causal masking
- [ ] Multi-head attention, residual connections, layer norm, MLP block
- [ ] Decoder-only (GPT) vs encoder-only (BERT) vs encoder-decoder (T5)
- [ ] KV cache and why inference is memory-bandwidth bound (preview of module 08)
- [ ] Hugging Face: `AutoTokenizer`, `AutoModelForCausalLM`, `pipeline`, `generate()`, `datasets.load_dataset`, `map`, the Hub

## Resources
- **Primary:** Karpathy, *Neural Networks: Zero to Hero*: "micrograd" (Wk 15), "makemore" parts 1–2 (Wk 15–16), "Let's build GPT" (Wk 17). Code along, pausing constantly.
- PyTorch tutorials: "Learn the Basics" (all sections)
- Géron, *Hands-On ML with Scikit-Learn and PyTorch*, chapters 10–12 (PyTorch, training deep nets, CNNs) + the transformer chapters
- Hugging Face LLM Course, chapters 1–3
- Optional: fast.ai lessons 1–4 (top-down perspective); *Understanding Deep Learning* (Prince) for theory; Raschka's *Build a LLM From Scratch* as a longer follow-up

**No local GPU?** Use Colab or Kaggle notebooks for Weeks 16–17. Everything in Week 15 runs on CPU.

## Exercises
1. micrograd re-implemented (without looking), with gradient checks against PyTorch.
2. Training-loop kata: write an MLP training loop on FashionMNIST from a blank file in under 20 minutes. Repeat until you can.
3. Overfit a single batch to ~0 loss (sanity check habit), then show learning-rate-too-high divergence.
4. Fine-tune a pretrained image model (transfer learning) on a small custom dataset of ~200 images.
5. Implement `CausalSelfAttention` from scratch and verify its output shape and masking; compare to `torch.nn.functional.scaled_dot_product_attention`.

## Project
**P04 · Neural Nets From Scratch** (`../projects/P04-neural-nets-from-scratch.md`).

## Checkpoint
- [ ] You can write a PyTorch training loop from memory
- [ ] You can explain self-attention on a whiteboard, including shapes at every step
- [ ] You can explain why LLM inference is slow and what a KV cache does
- [ ] You know what to check first when loss doesn't go down
