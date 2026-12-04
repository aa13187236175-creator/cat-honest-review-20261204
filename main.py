#!/usr/bin/env python3
"""Write one cat's-honest-review line to /output/entry.txt."""

import os

LINE = "Food arrives late, the bed is lumpy, and the human watches me use the litter box. Two stars, would not recommend."


def main():
    # The grader may point MAKEFUN_OUTPUT_DIR at its own /output; default
    # to /output and leave the file world-readable so it can be collected.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
