#!/usr/bin/env python3
"""Toddler's One-Line Negotiation — make.fun one-liner entry."""
import os
from pathlib import Path

TEXT = "I'm not tired, my eyes are just practicing blinking — one more story and I'll prove it by falling asleep mid-page."

assert len(TEXT) <= 120, len(TEXT)
assert "\n" not in TEXT


def main() -> None:
    out_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
