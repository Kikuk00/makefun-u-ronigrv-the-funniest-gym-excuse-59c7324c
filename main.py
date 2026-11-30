#!/usr/bin/env python3
"""The Funniest Gym Excuse — one-line entry writer.

Writes a single excuse for skipping the gym today to
``<output>/entry.txt`` (``/output`` by default, or ``$MAKEFUN_OUTPUT_DIR``
when set). Python 3.13, standard library only. Deterministic: the same
line is written on every run.
"""

import os
import sys

# One line: a gym excuse with a specific, vivid detail and the payoff
# landing on the last few words. The couch-cushion deadlift is the whole
# workout — the back's verdict is the punchline.
ENTRY = (
    "Skipping the gym today \u2014 I already deadlifted the couch cushions "
    "twice hunting for the remote, and my back insists that counts as a workout."
)


def main() -> int:
    text = ENTRY.strip()
    if not text or len(text) > 200:
        print(f"entry must be 1-200 characters, got {len(text)}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {path}: {len(text)} characters, gate OK (1-200)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
