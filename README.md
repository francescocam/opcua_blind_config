# opcua-blind-config

Interactive terminal app for controlling motorised window blinds via an OPC UA server.

## Requirements

- Python 3.12 for local development in this repository
- `pyenv`, `pyenv-virtualenv`, and `pipenv`
- Python 3.9+ if installing the package only

## Local Development Setup

```bash
pyenv install 3.12.11
pyenv virtualenv 3.12.11 opcua_blind_config
pyenv local opcua_blind_config
./project-pipenv sync --dev
```

The committed `.python-version` selects the `opcua_blind_config` virtualenv. Verify the project command boundary before installing or running tools:

```bash
pyenv version
pyenv which python
./project-pipenv --check
```

Expected Python version: `3.12.11`.

Run the app from the development environment:

```bash
./project-pipenv run blind-config
```

Run tests:

```bash
./project-pipenv run python -m pytest
```

At the moment the repository has no tests, so pytest runs but reports that it collected zero items.

## End-User Installation

For normal CLI use outside the development environment, install with [pipx](https://pipx.pypa.io/):

```bash
pipx install .
```

This installs the `blind-config` command in an isolated pipx environment.

## Configuration

On first run, a default config is created at:

```
~/.config/opcua_blind_config/blinds.yaml
```

Edit this file to set your server address and blind names:

```yaml
server: '192.168.x.x'
port: '4840'

first_floor:
  - b_FF_mstr_rm_right
  - b_FF_artemis_gst_rm_b2
  # ...

ground_floor:
  - b_GF_kitchen_fw
  # ...
```

To use a custom config file:

```bash
blind-config --config /path/to/blinds.yaml
```

## Usage

```bash
blind-config
```

1. Select one or more blinds with `space`, confirm with `enter`
2. Select an action from the menu
3. For `set_position`, enter an integer value when prompted
4. Results print immediately; the app loops back for another selection
5. Exit with `Ctrl-C` or submit an empty blind selection

## Available Actions

| Action | Description |
|--------|-------------|
| `block_status` | Print whether each blind is blocked or unblocked |
| `block` | Block the blind (disable movement) |
| `unblock` | Unblock the blind |
| `get_position` | Read and print the current position |
| `get_runtime` | Read and print the full-open travel time |
| `set_position` | Write a new position value (Int16) |

## License

MIT - Francesco Camisa
