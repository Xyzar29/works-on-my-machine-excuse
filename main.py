#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes the single excuse line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when the grader sets it).
"""

import os

LINE = (
    "It works on my machine because my machine never cleared the March "
    "cache, never met the undocumented env var, and never had the CEO "
    "click Submit twice at 3 a.m."
)


def main() -> None:
    # The gate only accepts one line of 1 to 200 characters, so refuse
    # to write anything that would fail it instead of shipping it.
    if not LINE or len(LINE) > 200 or "\n" in LINE:
        raise SystemExit("entry line must be one line of 1 to 200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
