# 00 · Setup (one evening)

Goal: a dev environment that won't fight you for the next six months.

## 1. WSL2 + Ubuntu (recommended for ML on Windows)

Most ML tooling (vLLM, bitsandbytes, many CUDA wheels, Docker images) assumes Linux. Do your ML work inside WSL2; keep using Windows for everything else.

```powershell
# PowerShell (Admin)
wsl --install -d Ubuntu
```
Reboot, create your Linux user, then in VS Code install the **WSL** extension and open folders with `code .` from the Ubuntu terminal.

> Keep project code **inside the Linux filesystem** (`~/projects/...`), not under `/mnt/c/...`. File I/O across the boundary is much slower. This curriculum folder can stay in OneDrive; your project repos should live in WSL. (Or keep them here in `Projects/` if you prefer Windows-native Python; just expect a few CUDA libraries to be harder.)

## 2. Python tooling: uv

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
uv python install 3.12        # 3.12 has the widest ML library support; 3.13 is fine for non-ML work
uv tool install ruff
uv tool install ipython
```

Everyday workflow:
```bash
uv init my-project && cd my-project
uv add httpx pydantic          # runtime deps
uv add --dev pytest ruff mypy  # dev deps
uv run pytest
uv run python -m my_project
```

VS Code extensions: Python, Pylance, Ruff, Jupyter, Even Better TOML, GitLens, Docker.

## 3. Git + GitHub
```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
ssh-keygen -t ed25519 -C "you@example.com"   # add ~/.ssh/id_ed25519.pub to GitHub
```
Turn this curriculum folder into a repo and push it as a **public learning log**. Recruiters do look at consistent commit history.

## 4. GPU check

In the Ubuntu terminal:
```bash
nvidia-smi
```
- **Shows a GPU:** CUDA works in WSL through your Windows NVIDIA driver. **Do not** install a Linux NVIDIA driver inside WSL. Note the GPU model and VRAM in your journal: 8 GB+ VRAM lets you run small models locally and QLoRA-train models in the ~1–8B range (with Unsloth).
- **No NVIDIA GPU / command not found:** no problem. Use free cloud GPUs for modules 07–08: Google Colab, Kaggle Notebooks (weekly free GPU quota), and rent a GPU by the hour (RunPod, Lambda, Modal) for fine-tuning.

Install PyTorch (check pytorch.org "Get Started" for the current CUDA wheel command):
```bash
uv add torch torchvision
uv run python -c "import torch; print(torch.__version__, torch.cuda.is_available())"
```

## 5. Ollama (local LLMs)
You already have Ollama on Windows. From WSL you can reach it at the Windows host, or install the Linux version inside WSL. Test:
```bash
ollama pull <a small current instruct model, ~3–8B params>
ollama run <model> "Explain embeddings in one sentence."
```
Then from Python:
```bash
uv add ollama
uv run python -c "import ollama; print(ollama.chat(model='<model>', messages=[{'role':'user','content':'hi'}])['message']['content'])"
```

## 6. Hosted LLM API keys
Get a key from at least one provider (Anthropic and/or OpenAI). **Set a monthly spending limit in the console.** Store keys in a `.env` file (never commit it) and load with `python-dotenv` or `pydantic-settings`. Add `.env` to a global gitignore:
```bash
echo ".env" >> ~/.gitignore_global && git config --global core.excludesfile ~/.gitignore_global
```

## 7. Docker Desktop
Install Docker Desktop for Windows with the **WSL 2 backend**, enable integration for your Ubuntu distro, then:
```bash
docker run hello-world
```

## 8. Accounts to create
- GitHub (you have one): set up a profile README later (module 10)
- Hugging Face: you'll publish models/datasets here in module 08
- Kaggle: datasets + free GPU notebooks
- Google Colab
- Langfuse Cloud (free tier) or self-host later

## Done when
All `00 · Setup` boxes in `PROGRESS.md` are ticked.
