#!/usr/bin/env python3
"""Write the one-liner entry to /output/entry.txt."""

import os

LINE = "Tests pass on my machine, the diff is tiny, and if it breaks I'll fix it Monday — it's Friday, what's the worst that could happen?"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
