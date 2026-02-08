#!/usr/bin/env python3
# /// script
# dependencies = [
#     "ftl2 @ git+https://github.com/benthomasson/ftl2",
# ]
# requires-python = ">=3.13"
# ///
"""Example FTL2 script.

Usage:
    uv run example.py
    uv run example.py --check   # dry run
"""

import asyncio
import argparse
from ftl2 import automation


async def main(check_mode: bool = False):
    async with automation(
        inventory="inventory.yml",
        state_file=".ftl2-state.json",
        check_mode=check_mode,
        fail_fast=True,
    ) as ftl:

        # Local tasks (run on this machine)
        await ftl.local.file(path="/tmp/ftl2-test", state="directory")
        await ftl.local.copy(
            dest="/tmp/ftl2-test/hello.txt",
            content="Hello from FTL2!\n",
        )

        print("Done!")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Example FTL2 script")
    parser.add_argument("--check", action="store_true", help="Dry run")
    args = parser.parse_args()
    asyncio.run(main(check_mode=args.check))
