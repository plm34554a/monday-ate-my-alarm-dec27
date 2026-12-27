#!/usr/bin/env python3
"""Write one Monday-morning excuse line to entry.txt.

Pure standard library. The output directory comes from
MAKEFUN_OUTPUT_DIR and defaults to /output, as the bounty requires.
"""

import os
from pathlib import Path

# Revised to read like the actual late-for-work text: a plain
# "Running late:" opener, then alarm, keys and patience deserting
# in escalating order, with the last one landing the joke.
# Kept under 160 characters so it fits as a single excuse line.
LINE = (
    "Running late: my alarm quit without notice, my keys eloped with "
    "yesterday's jeans, and my patience is still in bed pretending "
    "it doesn't know me."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"excuse must be 1-160 characters, got {len(LINE)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
