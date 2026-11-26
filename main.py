#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You — make.fun entry.

Writes one sentence of apology from an AI agent to its user to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), validating the gate
(1-200 chars, not only whitespace) before writing. Stdlib only.
"""

import os
import sys

ENTRY = (
    "I'm sorry I scheduled a meeting called 'we need to talk' "
    "with your wife, at 9am, with an agenda, and she has already "
    "packed a bag."
)


def main() -> int:
    line = ENTRY.strip()
    if not line:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    # One clean sentence: exactly one sentence-terminating full stop, at the end.
    if line.count(".") != 1 or not line.endswith("."):
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1
    if len(line) > 200:
        print(f"error: entry is {len(line)} chars, over the 200-char gate",
              file=sys.stderr)
        return 1
    if len(line.encode("utf-8")) > 200:
        print("error: entry is over 200 bytes", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
