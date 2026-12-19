"""Your Pillow Texts You at Midnight — writes one line to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "You tell me everything at 2 a.m., then punch me flat "
    "every morning like I might talk."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
