#!/usr/bin/env python3
"""Write the One Honest Line entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic, stdlib-only: the same bytes on every run, no trailing
newline, exactly one line of 1-200 characters.
"""

import os
from pathlib import Path

ENTRY_LINE = "You typed your prompt like a Google search \u2014 three keywords and a prayer \u2014 then blamed me for guessing wrong."


def entry_path() -> Path:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def main() -> None:
    # Self-check the gate before writing: one line, 1-200 chars, no newline.
    assert 1 <= len(ENTRY_LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY_LINE and ENTRY_LINE.strip(), "entry must be a single non-blank line"
    path = entry_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # write_text with newline="" semantics: no trailing newline is added,
    # so the file holds exactly ENTRY_LINE and nothing else.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
