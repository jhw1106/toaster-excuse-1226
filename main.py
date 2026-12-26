"""The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast.

Writes the toaster's own first-person excuse, one line of at most 160
characters, to /output/entry.txt.
"""

import os
from pathlib import Path

EXCUSE = (
    "You have emptied my crumb tray twice since 2019, so yes, I held "
    "your toast down until it matched the darkness living in my tray."
)


def output_path() -> Path:
    override = os.environ.get("OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    line = " ".join(EXCUSE.split())
    assert 1 <= len(line) <= 160, f"line is {len(line)} characters"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
