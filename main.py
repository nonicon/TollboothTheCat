#!/usr/bin/env python3
"""Tollbooth the Cat — one line: a cat's name and why it is called that.

Entry for the make.fun competition
"Your Cat's Name and Why It's Called That: One Line".

The program produces one plain-text line in ``entry.txt`` inside the
output directory. That line states the cat's name, Tollbooth, and the
true story behind it: she posts herself in the hallway like a tollbooth
and demands a single pet from each passer-by before allowing them through.

Standard library only; no network access, no third-party packages.
"""

import os
from pathlib import Path

# One line, plain text. The name first, then the reason behind it.
ENTRY = (
    "Tollbooth, because she parks in the hallway and won't let anyone "
    "pass without a pet \u2014 exact change only."
)


def main() -> None:
    line = ENTRY.strip()

    # The gate: UTF-8 text of 1 to 280 characters, a single line,
    # and more than whitespace.
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")

    # The grader mounts the output directory at /output and publishes
    # its path as MAKEFUN_OUTPUT_DIR; fall back to /output when unset.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)

    # No trailing newline: the file is exactly one line of text.
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")

    print(f"Wrote {len(line)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
