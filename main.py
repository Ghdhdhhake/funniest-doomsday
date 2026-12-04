#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction — make.fun entry.

The contest asks for one line naming the day the world ends, with a
short funny reason. The entry is at most 200 characters on one line;
the assert below enforces that before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 136 characters — the world ends on a Tuesday in March, subscription cancelled.
ENTRY = "The world ends on a Tuesday in March, because the universe finally read the terms and conditions and decided to cancel the subscription."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
