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

## Week 1 — Day 2 (2026-12-30)

Watched: Karpathy, "Deep Dive into LLMs like ChatGPT" (up to 2:07)

### What I learned

- **Post-training**: the base model is trained further on example conversations written to follow labeling guidelines, so ChatGPT imitates what a good human labeler would answer
- **Hallucinations**: the model imitates confident answers even when it doesn't know. Fixes: train it on examples where the right answer is "I don't know", or let it use tools like web search
- **Knowledge vs. working memory**: parameters are a vague recollection, the context window is working memory. Pasting the text into the prompt works better than relying on the model's memory
- **Knowledge of self**: a model has no real sense of who it is; it says what its training data or system prompt tells it
- **Tokens to think**: each token gets only a limited amount of computation, so the model needs to work step by step. For math and counting, letting it use code is safer
- **Spelling**: the model sees tokens, not letters, so it struggles with tasks like counting the letters in a word
- **Jagged intelligence**: it can solve hard problems and still fail at simple ones (like comparing 9.11 and 9.9), so always check the output

Next (ONE thing): Deep Dive part 3 (2:07–3:31), reinforcement learning
