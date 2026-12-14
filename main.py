"""Write the one-line excuse for being late to entry.txt."""

import os
from pathlib import Path

# The joke is the trap everyone recognises: being ready early feels like
# spare time, and "one minute" on the sofa quietly spends all of it.
EXCUSE = (
    "Sorry I'm late — I was ready early, which gave me exactly enough "
    "confidence to sit down for 'one minute.'"
)


def output_path() -> Path:
    """Return entry.txt inside MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
