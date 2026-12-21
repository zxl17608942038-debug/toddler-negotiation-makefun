#!/usr/bin/env python3
"""Toddler negotiation one-liner for the make.fun bounty.

Voice notes: a toddler bargaining at bedtime, bargaining chips named
out loud, joke landing on the first read inside 120 characters.
"""
import os
from pathlib import Path

# Final wording: blinking practice first, story as the closing offer.
LINE = (
    "I'm not tired, my eyes are just practicing blinking — "
    "one more story and I'll prove it by falling asleep mid-page."
)


def emit() -> str:
    assert len(LINE) <= 120
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
