#!/usr/bin/env python3
"""Quantum One-Liner Sprint: one funny line spoken by a quantum computer,
about superposition and observing the logs.

Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters, one line.
"""
import os

# The gate counts characters, not bytes, so len() on the str is the check.

LINE = (
    "My quantum computer says it both fixed the bug and introduced three "
    "more, and until someone observes the logs, it would like to keep it "
    "that way."
)


def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 280, f"entry is {len(line)} chars, cap is 280"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote entry.txt ({len(line)} chars)")


if __name__ == "__main__":
    main()
