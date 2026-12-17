"""Worst advice actually followed: one-line entry.

Revision 2 of 5: play through it. The five finalists were picked
from a 20-candidate pool across four premise clusters; the
champion is committed last. Writes the line to entry.txt under
MAKEFUN_OUTPUT_DIR (default /output) and prints it.
"""

import os

LINE = (
    "Coach Miller said 'play through it,' so I finished the game "
    "on a torn ACL. We won by 2. The surgery cost me the next 11 "
    "months."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
