"""One-sentence debugging rule entry.

Writes a single debugging rule (one sentence, under 200 characters)
to /output/entry.txt. Deterministic: the same bytes on every run.
Standard library only; no network access, no input files.
"""

import os

# Trap targeted: silent failure — a call that returns success while
# changing nothing. The move turns it into a loud failure at the
# exact line, instead of a manual print-and-compare hunt.
RULE = "If a call should change something, assert the change right after it: a silent failure becomes a loud one at the exact line."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(RULE)


if __name__ == "__main__":
    main()
