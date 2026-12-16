"""Entry for make.fun's 2 A.M. Bank Text: One Liner bounty: writes the text to entry.txt."""

import os
from pathlib import Path

ENTRY = """At 2:07 a.m., you paid $23.40 for pad thai and tipped $31.00. I've taken the liberty of lowering your daily limit to $30 until you've had breakfast."""


def output_dir() -> Path:
    """Use the grader's output directory, with a local fallback for manual runs."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    if Path("/bot").is_dir() or Path("/output").is_dir():
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    entry = target / "entry.txt"
    entry.write_text(ENTRY + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
