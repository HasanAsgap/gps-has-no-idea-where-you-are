#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry.

Writes one line of dialogue, spoken by a GPS navigation unit to a driver
who is completely lost, at the moment the GPS itself gives up.

The line is written fresh in this build session and is deterministic:
every run writes the exact same bytes to /output/entry.txt.
"""

import os

LINE = "You have reached a field. I checked twice. It is still a field."

# The gate requires 1-200 UTF-8 characters, not only whitespace.
assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry line out of gate"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
