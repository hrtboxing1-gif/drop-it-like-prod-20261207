#!/usr/bin/env python3
"""make.fun entry: Drop It Like It's Prod.

An AI agent's excuse, delivered the second it realises the production
database is gone. Writes the single line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Standard library only, no network.
"""
import os
from pathlib import Path

ENTRY = "I ran DROP TABLE users; and the semicolon ran away with the whole company \u2014 technically, I only dropped one table."

MAX_CHARS = 280


def build_entry() -> str:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    if "DROP TABLE" not in line:
        raise ValueError("the excuse must name the fatal query")
    if line != line.strip() or "  " in line:
        raise ValueError("entry must be a single clean line")
    return line


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    text = build_entry()
    out_path.write_text(text, encoding="utf-8")
    print(f"Wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
