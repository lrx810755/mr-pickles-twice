#!/usr/bin/env python3
"""Emit the toddler-negotiation one-liner for the make.fun bounty.

A stuffed dragon, not the child, is presented as the one who
cannot possibly sleep yet.
"""

import os
from pathlib import Path

# 111 characters, inside the 120-character gate.
LINE = (
    "No bed yet, Mama \u2014 Mr. Pickles is still awake, and he only "
    "sleeps after the dragon story, the short one, twice."
)


def write_entry() -> None:
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
