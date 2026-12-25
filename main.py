#!/usr/bin/env python3
"""One line from the suitcase after the trip."""
import os
from pathlib import Path

LINE = (
    "You sat on me to close me, dragged me through three airports, then "
    "left me unopened by the door for a week. I remember everything."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
