#!/usr/bin/env python3
"""One-line roast entry for 'One Line, No Mercy: Roast Your Codebase'.

Deterministic: writes the same single-line roast to /output/entry.txt
on every run. No network, no file reads outside this repo.
"""

import os

ROAST = (
    "Your monorepo has 14 copies of the same auth helper, three of them broken, "
    "and the one in production is the copy nobody remembers writing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
