"""Write one funny alarm-clock excuse to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "I set myself to scream at 7, snoozed myself instead, "
    "dreamed I nailed it, and woke at 9:47 applauding with both hands."
)


def main() -> None:
    # Gate: exactly one non-empty line of at most 160 characters.
    assert LINE.strip() and "\n" not in LINE and len(LINE) <= 160
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
