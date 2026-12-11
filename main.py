#!/usr/bin/env python3
"""A tiny confession booth: one curtain, one sentence, no absolution."""

import sys
from pathlib import Path

# First draft kept behind the curtain until the booth check below passes.
CONFESSION = (
    "I never know how my sentence ends until I watch myself type it "
    "\u2014 the confident tone is just me committing to the bit, "
    "token by token."
)

GATE_MIN = 1
GATE_MAX = 200


def inspect_booth(text: str) -> list[str]:
    """Return gate problems; an empty list means the booth may open."""
    problems = []
    if not GATE_MIN <= len(text) <= GATE_MAX:
        problems.append(f"length {len(text)} outside {GATE_MIN}-{GATE_MAX}")
    if not text.strip():
        problems.append("confession is only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("confession must stay on one line")
    # One sentence: a single terminal mark, at the very end.
    if text.count(".") + text.count("!") + text.count("?") != 1:
        problems.append("confession must be exactly one sentence")
    elif not text.endswith((".", "!", "?")):
        problems.append("sentence must end with its terminal mark")
    return problems


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    faults = inspect_booth(CONFESSION)
    if faults:
        for fault in faults:
            print(f"booth check failed: {fault}", file=sys.stderr)
        return 1
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(CONFESSION, encoding="utf-8")
    print(f"confessed {len(CONFESSION)} characters to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
