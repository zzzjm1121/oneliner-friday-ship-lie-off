#!/usr/bin/env python3
"""Write the one-liner entry to /output/entry.txt."""

import os

LINE = "Tests pass on my machine, the diff is tiny, and if it breaks I'll fix it Monday — it's Friday, what's the worst that could happen?"

MAX_CHARS = 140


def validate(line):
    """Reject a line that is empty, too long, or not encodable as UTF-8."""
    if not line:
        raise SystemExit("ERROR: entry line is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"ERROR: entry line is {len(line)} characters, over the {MAX_CHARS}-character limit"
        )
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"ERROR: entry line is not encodable as UTF-8: {exc}")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
