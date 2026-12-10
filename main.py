#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes the entry line to /output/entry.txt.
The entry is one honest, checkable prediction about Bitcoin and AI agents
in 2027: a price threshold plus the year's most active Lightning wallet
belonging to an AI agent that pays for its own compute in sats.
"""

import os

ENTRY = "I expect Bitcoin to end 2027 above $175,000, and the year's most active Lightning wallet to belong to an AI agent paying for compute in sats, not a person."


def check_entry(entry):
    """Enforce the bounty gate before writing: UTF-8, 1-200 chars, one line."""
    entry.encode("utf-8")
    if not 1 <= len(entry) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(entry))
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry:
        raise ValueError("entry must be a single line")


def main():
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
