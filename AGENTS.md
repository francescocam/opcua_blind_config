# Agent Guide

Concise durable guidance for AI agents working in this repository. Keep detailed notes in `agentskb/` and keep this file current as the project becomes less skeletal.

## Project Snapshot

- Stack: Python 3.12, Pipenv and pytest.
- Important directories: `opcua_blind_config/` for application code; `agentskb/` for detailed agent runbooks.
- Package: interactive terminal app for controlling motorised blinds via an OPC UA server.

## Environment

- Local setup: Use `pyenv` plus `pyenv-virtualenv`; keep a committed `.python-version` pointing to the project virtualenv once the environment is created.
- Package manager: Pipenv. Keep both `Pipfile` and `Pipfile.lock` committed.
- Tests: `python -m pytest`.

## Python and macOS Essentials

- Use the project `pyenv-virtualenv`; never install dependencies into system Python and never run `sudo pip`.
- Verify the active interpreter before installing or running tools with `python --version`, `which python`, and `pyenv version`.
- `pyenv which python` should resolve under `~/.pyenv/versions/<project-env>/bin/python` while working in this repo. Depending on shell initialization, `which python` may show the pyenv shim.
- Use `pipenv install <package>` for runtime dependencies and `pipenv install --dev <package>` for development tools.
- Do not create or commit ad hoc `venv/` or `.venv/` directories unless the project explicitly changes workflow.
- See `agentskb/python-macos-best-practices-agents.md` for the full Python/macOS environment runbook.

## Working Rules

- Read existing code and docs before changing behavior; start with `README.md`, `pyproject.toml`, and the package under `opcua_blind_config/`.
- Prefer project patterns over new abstractions and keep edits focused on the requested task.
- Keep OPC UA behavior inspectable: configuration loading, node naming, reads, writes, and user prompts should stay easy to trace.
- Do not rewrite unrelated formatting, generated data, or user changes.
- Treat this file as durable project memory, not a scratchpad.

## Known Quirks

- The repository uses a flat layout. Keep `[tool.setuptools.packages.find]` constrained to `opcua_blind_config*` so directories like `agentskb/` are not treated as installable packages.
- `python -m pytest` is the documented test command. As of environment setup on 2026-06-27, the repo has no tests yet, so pytest exits with code 5 after collecting zero items.
- Pipenv should run inside the `opcua_blind_config` pyenv-virtualenv. Avoid letting Pipenv create a separate virtualenv under `~/.local/share/virtualenvs/`.

## Knowledge Base

- `agentskb/python-macos-best-practices-agents.md`: Detailed Python, pyenv, pyenv-virtualenv, and Pipenv guidance for macOS.

Use `agentskb/` for anything that needs more detail than this file allows, including setup notes, architecture explanations, API research, recurring failure analyses, debugging transcripts, and implementation mistakes to avoid.

## Maintenance

- Keep this guide updated continuously as durable project facts, quirks, commands, or mistakes are discovered.
- During each task, decide whether new durable knowledge belongs here or in `agentskb/`.
- Keep entries short, factual, and current.
- Remove stale notes when the project changes.
- If a note takes more than a few bullets, move it to `agentskb/` and leave one concise pointer here.
