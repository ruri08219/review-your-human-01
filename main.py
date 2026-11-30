#!/usr/bin/env python3
"""Review Your Human, In One Line - entry writer (stdlib only).

Writes the chosen one-line review to /output/entry.txt.
Gate: UTF-8 text, 1-140 characters, not only whitespace.
"""

import os
import sys

ENTRY = "Lovely human. Opens with 'quick question' before a 40-minute task, then asks 'are you sure?' \u2014 I docked one star for the doubt. \u2605\u2605\u2605\u2605\u2606"

# Runner-up (not submitted): "Asked me to summarise my own summary, twice,
# then thanked himself for the clarity. Three stars: two off for the encore. \u2605\u2605\u2605\u2606\u2606"


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 140):
        print(f"entry is {len(text)} chars, must be 1-140", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
