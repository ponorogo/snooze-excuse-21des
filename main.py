#!/usr/bin/env python3
"""Write one snooze excuse to entry.txt in the output directory."""

import os
import re
import sys

LINE = (
    "Five more minutes, please \u2014 I'm still a warm horizontal "
    "goblin, not yet a barely functioning taxpayer."
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    # One sentence: a single terminal period, no other sentence enders.
    if not line.endswith(".") or re.search(r"[.!?]", line[:-1]):
        raise ValueError("entry must be exactly one sentence ending in a period")
    if "  " in line:
        raise ValueError("entry must use single spacing")
    if "five more minutes" not in line.lower():
        raise ValueError("entry must ask for five more minutes")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
