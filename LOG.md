## Week 1 — Phase 0 (2026-12-28)

Goal of the week: a working environment

### Structure

```text
ai-learning-log/
├── src/ai_learning_log/   // app code (package)
├── scripts/               // small scripts
├── tests/                 // tests
├── .venv/                 // installed packages, like node_modules (not in Git)
├── .env                   // secret keys (not in Git)
├── .env.example           // template for .env, no values
├── .gitignore             // what Git skips
├── .python-version        // Python version
├── pyproject.toml         // package.json for Python lol
├── uv.lock                // exact package versions, like package-lock.json
├── LOG.md                 // this log
└── README.md              // project description
```

### Tools

- **uv**: creates projects and installs packages (like npm)
- **ruff**: formats code and catches errors (like Prettier + ESLint)
- **pytest**: runs `test_*.py` and `*_test.py` files, and the `test*` functions in them
- **python-dotenv**: loads `.env`
- **Ollama**: runs LLMs locally (installed globally, not in the project)

### Commands

- `uv init name`: new project
- `uv add package`: add a package (`--dev` if it's only for development)
- `uv run ai-learning-log`: run the app
- `uv run scripts/check_env.py`: run a script (no leading `/`!)
- `uv run pytest`: run the tests
- `uv run ruff check .`: find errors
- `uv run ruff format .`: format the code
- `ollama run qwen3.5:2b`: chat with a local model (`/clear` resets the chat, `/bye` exits)
- `git check-ignore -v .env`: check that `.env` is ignored

### What I learned

Watched: Karpathy, "Deep Dive into LLMs like ChatGPT" (first hour)

- A model predicts the next token, one at a time, until it outputs an end token or fills the context
- A token is a number that stands for a word or part of a word
- A base model only continues text ("super expensive sentence generator"); ChatGPT is a base model trained further on conversations, so it acts like an assistant

Tried `qwen3.5:2b` on my laptop:

- It didn't know who I am and said so instead of making something up
- It stopped mid-sentence: it filled the whole 4096-token context, most likely with thinking
- Serbian was understandable, but with a few misspelled words

### Problems solved

- Ollama crashed with `CUDA error: shared object initialization failed`; worked after setting `CUDA_MODULE_LOADING=EAGER`

Next (ONE thing): Deep Dive part 2 (1:01–2:07)
