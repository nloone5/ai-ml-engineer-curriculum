# P04 · Neural Nets From Scratch (micrograd → classifier → tiny GPT)

**Module:** 07 · **When:** Weeks 15–17 (Mar 22 – Apr 11) · **Time:** ~25 hrs

## Pitch
One repo, three parts, each building on the last: an autograd engine, a real PyTorch classifier, and a small GPT trained from scratch. Proof you understand what's under the hood.

## Part 1: `tinygrad-lite` autograd engine (Week 15)
- [ ] `Value` class with `+ - * / **`, `tanh`, `relu`, `exp`, `log` and `.backward()` via topological sort
- [ ] `Neuron`, `Layer`, `MLP` on top of it; train on a toy 2D dataset (moons) and plot the decision boundary
- [ ] Tests: gradients match PyTorch on random expressions (to 1e-6)

## Part 2: Image classifier in PyTorch (Week 16)
- [ ] FashionMNIST or CIFAR-10: MLP baseline → CNN → CNN with augmentation + batch norm + dropout
- [ ] Clean training script: config dataclass, seed, `Dataset`/`DataLoader`, AdamW + cosine LR schedule, mixed precision, checkpointing, early stopping
- [ ] Log runs (TensorBoard or MLflow); plot train/val curves; confusion matrix
- [ ] Transfer learning: fine-tune a small pretrained model and compare
- [ ] Results table in the README

## Part 3: Tiny GPT (Week 17)
- [ ] Character- or BPE-level GPT following Karpathy's "Let's build GPT", **typed by you**, with your own comments explaining each tensor shape
- [ ] Train on a text corpus of your choice (public-domain books, or your own notes/blog posts)
- [ ] Experiments: context length, number of layers/heads, dropout. Record val loss + sample outputs
- [ ] Add a KV cache to generation and measure the speedup
- [ ] Load a small pretrained model from the Hugging Face Hub with `transformers` and compare its generations and parameter count with yours

## Done when
- [ ] Each part has a README section with results and plots
- [ ] Blog post: "I built a GPT from scratch: here's what finally made attention click"

## Resume bullet template
"Implemented an autograd engine, CNN training pipeline, and a GPT-style transformer from scratch in PyTorch (with KV-cache generation, X× speedup)."
