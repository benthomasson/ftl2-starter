# CLAUDE.md

This project uses [FTL2](https://github.com/benthomasson/ftl2) for automation. FTL2 runs Ansible modules in-process from Python — same module names, same parameters, 3-17x faster.

## Quick Start

```bash
uv run example.py           # run the example script
uv run example.py --check   # dry run
```

No install needed. Scripts use PEP 723 inline metadata so `uv run` handles dependencies automatically.

## How It Works

Scripts follow this pattern:

```python
#!/usr/bin/env python3
# /// script
# dependencies = [
#     "ftl2 @ git+https://github.com/benthomasson/ftl2",
# ]
# requires-python = ">=3.13"
# ///

import asyncio
from ftl2 import automation

async def main():
    async with automation(
        inventory="inventory.yml",
        state_file=".ftl2-state.json",
        fail_fast=True,
    ) as ftl:
        # Local tasks
        await ftl.local.file(path="/tmp/test", state="directory")

        # Remote tasks (requires hosts in inventory or state)
        # await ftl.webservers.dnf(name="nginx", state="present")

if __name__ == "__main__":
    asyncio.run(main())
```

## Adding Dependencies

If your script needs extra Python packages (e.g., `linode_api4` for cloud provisioning), add them to the PEP 723 header:

```python
# /// script
# dependencies = [
#     "ftl2 @ git+https://github.com/benthomasson/ftl2",
#     "linode_api4",
# ]
# requires-python = ">=3.13"
# ///
```

## Key Files

```
example.py         # Working example script
inventory.yml      # Host inventory (static or empty for dynamic)
.ftl2-state.json   # Runtime state (gitignored, created automatically)
```

## FTL2 Documentation

Full usage reference (module names, secret bindings, state tracking, gotchas) is in the [ftl2 CLAUDE.md](https://github.com/benthomasson/ftl2/blob/main/CLAUDE.md). It is automatically available to Claude Code when ftl2 is installed as a dependency.
