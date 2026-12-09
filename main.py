#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry.

Writes one debugging rule (a single sentence) to /output/entry.txt.
Standard library only; deterministic: the same bytes on every run.
"""

import os

RULE = (
    # One sentence, 136 characters: inside the gate (1-200 chars).
    "When a call succeeds but nothing changes, print its inputs, "
    "return value, and side effects, then compare each against "
    "what you expected."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RULE)


if __name__ == "__main__":
    main()
