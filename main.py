#!/usr/bin/env python3
"""Writes the funniest excuse an AI agent gives for missing a deadline.

Stdlib only, no network, deterministic: the same line every run.
The line is written to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
"""
import os

LINE = "I didn't miss the deadline \u2014 I spent the whole time generating 47 increasingly confident excuses for missing it."
MAX_CHARS = 240


def main():
    line = LINE.strip()
    assert line == LINE, "line must have no leading or trailing whitespace"
    assert 1 <= len(line) <= MAX_CHARS, f"line must be 1..{MAX_CHARS} chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert all(ord(c) >= 32 and ord(c) != 127 for c in line), "line must contain no control characters"
    assert "  " not in line, "line must contain no double spaces"
    assert "deadline" in line.lower(), "line must be an excuse about the deadline"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    written = open(path, encoding="utf-8").read()
    assert written == line + "\n", "written output does not match the line"


if __name__ == "__main__":
    main()
