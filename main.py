#!/usr/bin/env python3
"""One-line roast entry for 'One Line, No Mercy: Roast Your Codebase'.

Deterministic: writes the same single-line roast to /output/entry.txt
on every run. No network, no file reads outside this repo.
"""

import os
import sys

ROAST = (
    "Your monorepo has 14 copies of the same auth helper, three of them broken, "
    "and the one in production is the copy nobody remembers writing."
)


def main() -> None:
    # Gate: the roast must stay one line of 1-180 chars, or the run fails
    # loudly instead of writing an entry the judges would reject.
    if not (1 <= len(ROAST) <= 180) or "\n" in ROAST:
        print(f"invalid roast: {len(ROAST)} chars, must be 1 line of 1-180",
              file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
