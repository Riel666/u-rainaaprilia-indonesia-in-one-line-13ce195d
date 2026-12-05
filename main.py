#!/usr/bin/env python3
"""Write one line promoting Indonesia to the world, to /output/entry.txt.

The line is "The Warung Already Knows Your Order": come for the sunrise
over Bromo's sea of sand, stay because the warung owner already knows your
order -- and the nasi goreng at 2 a.m. tastes like somewhere you never want
to leave. 180 characters, inside the competition gate of 1-280 characters,
plain UTF-8 text, single line, no trailing newline. Python 3, standard
library only, no network.
"""

import os

ENTRY = """Come for the sunrise over Bromo's sea of sand, stay because the warung owner already knows your order — and the nasi goreng at 2 a.m. tastes like somewhere you never want to leave."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
