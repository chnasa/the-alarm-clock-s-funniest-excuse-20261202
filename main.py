#!/usr/bin/env python3
"""Write the frozen one-line entry to /output/entry.txt.

The entry is a single line spoken by the alarm clock itself, 87
characters, no trailing newline.
"""

import os
from pathlib import Path

ENTRY = "My batteries are fine. I just got tired of being the only one in this house with a job."

def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
