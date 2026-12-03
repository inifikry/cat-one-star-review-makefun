#!/usr/bin/env python3
"""One-star review, written by the cat.

Writes a single-line, one-star review of the owner's work-from-home
setup, in the voice of the house cat, to entry.txt.
"""

import os

REVIEW = (
    "One star: he works from home now but still ignores me, "
    "so I have filed a formal complaint by sitting on his keyboard."
)

# The gate requires 1-130 characters; fail loudly instead of shipping
# an entry that would be listed invalid.
assert 1 <= len(REVIEW) <= 130, f"review is {len(REVIEW)} chars, must be 1-130"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
