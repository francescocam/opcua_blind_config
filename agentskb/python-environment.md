# Project Python Environment

This repository uses the pyenv-virtualenv named `opcua_blind_config` and Pipenv for dependency resolution. `project-pipenv` is the required command boundary for development commands in interactive and noninteractive shells.

## Required Files

- `.python-version` selects the `opcua_blind_config` environment.
- `Pipfile` and `Pipfile.lock` define and lock the editable package and pytest development dependency.
- `project-pipenv` forces Pipenv to reuse the selected pyenv virtualenv.

Keep these files committed. Do not create `.venv/`, `venv/`, or a separate Pipenv-owned environment for this repository.

## Wrapper Contract

Use the wrapper for every Pipenv command:

```bash
./project-pipenv --check
./project-pipenv sync --dev
./project-pipenv install <package>
./project-pipenv install --dev <package>
./project-pipenv run blind-config
./project-pipenv run python -m pytest
./project-pipenv graph
./project-pipenv lock
```

The wrapper:

- Reads exactly one environment name from `.python-version`.
- Resolves it through `pyenv prefix` and verifies that it is a virtualenv.
- Overrides stale shell activation by exporting `PYENV_VERSION`, `PYENV_VIRTUAL_ENV`, and `VIRTUAL_ENV`.
- Sets `PIPENV_PIPFILE` to this repository's `Pipfile`.
- Compares the physical pyenv and Pipenv directories before delegating.
- Rejects Pipenv removal commands because pyenv owns the environment lifecycle.

Do not use bare Pipenv in noninteractive shells. Without an exported `VIRTUAL_ENV`, Pipenv can create a second hashed environment even though `.python-version` selects the intended interpreter through pyenv shims.

## Verification

`which python` may resolve to the pyenv shim. Compare these commands when diagnosing the environment:

```bash
pyenv version
pyenv which python
./project-pipenv --check
./project-pipenv run python -c 'import sys; print(sys.executable); print(sys.prefix)'
```

The short pyenv path and `<python-version>/envs/opcua_blind_config` may be symlinked names for the same physical directory.

## Recovery

If the environment is missing, recreate it with the repository's development Python and sync from the committed lockfile:

```bash
pyenv install 3.12.11
pyenv virtualenv 3.12.11 opcua_blind_config
pyenv local opcua_blind_config
./project-pipenv sync --dev
./project-pipenv --check
```

End-user installation remains separate: `pipx install .` creates an isolated application environment and does not replace the repository development environment.
