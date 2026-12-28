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

### Commands

- `uv init name`: new project
- `uv add package`: add a package (`--dev` if it's only for development)
- `uv run ai-learning-log`: run the app
- `uv run scripts/check_env.py`: run a script (no leading `/`!)
- `uv run pytest`: run the tests
- `uv run ruff check .`: find errors
- `uv run ruff format .`: format the code
- `git check-ignore -v .env`: check that `.env` is ignored