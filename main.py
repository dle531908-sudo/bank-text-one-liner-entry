"""2 A.M. Bank Text entry for make.fun.

Writes one late-night text from a bank account to its owner after an
impulse purchase: a $31.00 tip on a $23.40 pad thai order at 2:07 a.m.
"""

import os
from pathlib import Path

BANK_TEXT = """At 2:07 a.m., you paid $23.40 for pad thai and tipped $31.00. I've taken the liberty of lowering your daily limit to $30 until you've had breakfast."""

OUTPUT_NAME = "entry.txt"


def resolve_output_dir() -> Path:
    """Prefer the grader's output directory; fall back to ./output locally."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    destination = resolve_output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / OUTPUT_NAME).write_text(BANK_TEXT + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
