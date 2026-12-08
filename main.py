"""Why Every Variable Is Now data2: The One-Liner entry.

Writes one short English line to entry.txt in the output directory
named by MAKEFUN_OUTPUT_DIR (default /output). The line is the flat,
unbothered explanation an AI agent would give for renaming every
variable in a codebase to data2: the obvious name was taken, the
next one implied a system that never existed, and total consistency
won out over honesty.
"""

import os

ENTRY = (
    "Everything is data2 because data was taken, data1 implied I had "
    "a system, and when review asks 'which data2?' the honest answer "
    "is 'yes.'"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="ascii") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
