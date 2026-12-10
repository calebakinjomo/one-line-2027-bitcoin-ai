#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes the entry line to /output/entry.txt.
The entry is one honest, checkable prediction about Bitcoin and AI agents
in 2027: a price threshold plus AI agents becoming the dominant users of
Lightning micropayments as they pay each other for compute and data.
"""

import os

ENTRY = "I expect Bitcoin to end 2027 above $150,000, with AI agents making most Lightning payments as they pay each other in sats for compute and data."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
