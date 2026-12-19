"""Your Pillow Texts You at Midnight — one pillow-voiced line, written to entry.txt."""

import os
from pathlib import Path

# The pillow has heard every 2 a.m. confession — and gets silenced at sunrise.
LINE = (
    "At 2 a.m. you confess everything to me; at sunrise you punch "
    "me flat like I'm about to testify."
)


def output_path() -> Path:
    """Honor OUTPUT_PATH when set, otherwise OUTPUT_DIR/entry.txt."""
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return Path(explicit)
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    # Competition gate: a single line of 1-140 characters, ending in a period.
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE and LINE.endswith(".")

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
