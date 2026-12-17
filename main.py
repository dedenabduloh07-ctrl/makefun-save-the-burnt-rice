#!/usr/bin/env python3
"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three short steps to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when the harness sets it).
Python standard library only.
"""

import os

ENTRY = (
    "1. Don't stir: spoon only the pale top rice into a clean bowl, "
    "stopping well above the scorched crust. "
    "2. Cover with a clean damp towel and lid for 5 minutes to absorb "
    "the smoky steam. "
    "3. Fluff gently with a fork, pick out any brown bits, and serve fluffy."
)


def main() -> None:
    # Gate guard: 1-280 chars, and exactly the three numbered steps.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.count("1. ") == ENTRY.count("2. ") == ENTRY.count("3. ") == 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
