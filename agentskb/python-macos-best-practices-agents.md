# Python on macOS

Use this section for Python projects on macOS where `pyenv`, `pyenv-virtualenv`, `pipx`, and `pipenv` are already installed.

## Environment

- Use `pyenv` for Python interpreter versions and `pyenv-virtualenv` for one named virtualenv per project.
- Keep `.python-version` committed. It should point to the project virtualenv, not a global Python version.
- Prefer the repository name as the virtualenv name unless the project already documents another convention.
- Verify the active interpreter before installing or running tools:

```bash
python --version
which python
pyenv version
```

- `which python` should resolve under `~/.pyenv/versions/<project-env>/bin/python` when working in the project.

## Dependencies

- Use `pipenv` inside the active `pyenv-virtualenv` for dependencies and locking.
- Do not create or commit ad hoc `venv/`, `.venv/`, or system-Python environments unless the project explicitly uses that pattern.
- Do not use `pipenv shell` as the default workflow; the environment should auto-activate from `.python-version`.
- Use `pipenv install <package>` for runtime dependencies.
- Use `pipenv install --dev <package>` for development tools such as tests, linters, formatters, notebooks, and type checkers.
- Keep both `Pipfile` and `Pipfile.lock` committed.
- Use `pipenv sync --dev` to reproduce a development environment from the lockfile.
- Use `pipenv run <command>` when the command needs `.env` loading through pipenv.

## Daily Commands

```bash
pipenv sync --dev
python -m pytest
pipenv graph
pipenv lock
```

Adjust test, lint, format, and typecheck commands to the project if they are documented elsewhere in `AGENTS.md`, `README.md`, `pyproject.toml`, `Pipfile`, or `Makefile`.

## Git Hygiene

- Commit `.python-version`, `Pipfile`, and `Pipfile.lock`.
- Do not commit secrets or machine-local editor state.
- Ensure `.gitignore` excludes common Python and local-only files:

```gitignore
__pycache__/
*.pyc
.env
.venv/
venv/
.vscode/
```

## Agent Rules

- Read existing project docs and configuration before changing Python versions, dependencies, or tool commands.
- Prefer the project's existing package manager and command wrappers if they differ from this guide.
- Never install packages into system Python.
- Never run `sudo pip`.
- Avoid replacing the project's dependency workflow with `requirements.txt`, Poetry, uv, or plain pip unless explicitly requested.
- If the environment is missing, recreate it with `pyenv virtualenv <python-version> <project-env>` and bind it with `pyenv local <project-env>`, then run `pipenv sync --dev`.
