# ftl2-starter

Starter template for [FTL2](https://github.com/benthomasson/ftl2) automation scripts. Fork this repo to start a new project.

## Prerequisites

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) (`curl -LsSf https://astral.sh/uv/install.sh | sh`)

## Usage

```bash
# Run the example (installs ftl2 automatically)
uv run example.py

# Dry run
uv run example.py --check
```

No manual install needed. Scripts declare their dependencies inline using [PEP 723](https://peps.python.org/pep-0723/), and `uv run` handles the rest.

## What is FTL2?

FTL2 runs Ansible modules directly from Python — same module names, same parameters, 3-17x faster. Instead of YAML playbooks, you write Python scripts:

```python
async with automation(fail_fast=True) as ftl:
    await ftl.local.file(path="/tmp/test", state="directory")
    await ftl.webservers.dnf(name="nginx", state="present")
    await ftl.webservers.service(name="nginx", state="started")
```

See the [ftl2 README](https://github.com/benthomasson/ftl2) for full documentation.
