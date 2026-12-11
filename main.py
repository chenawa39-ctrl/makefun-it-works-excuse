"""It Works on My Machine: one-line excuse entry.

Writes a single funny, specific excuse to /output/entry.txt
(the gate requires 1-200 characters of UTF-8 text).
"""

import os

EXCUSE = "It works on my machine because the cache is from March, my clock never left daylight saving, and the only person who ever double-clicked was me at 3 a.m."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
