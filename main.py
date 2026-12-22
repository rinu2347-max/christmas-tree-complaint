#!/usr/bin/env python3
"""The Christmas Tree's Complaint on Christmas Morning.

A one-line make.fun bounty entry delivered by a tiny standard-library
Python program. Running it prints the entry and, best-effort, writes it
to ``entry.txt`` in ``$MAKEFUN_OUTPUT_DIR`` and in ``/output`` so both a
human reader and an automated grader see the exact same line.
"""

import os
from pathlib import Path

ENTRY = (
    "You chopped me down, dressed me in tinsel, let the cat climb me, "
    "and still expect me to sparkle before coffee — I am a tree, "
    "not a miracle worker."
)
MAX_CHARS = 200
OUTPUT_FILENAME = "entry.txt"

__all__ = ["ENTRY", "MAX_CHARS", "OUTPUT_FILENAME", "validate_entry", "write_entry", "main"]


def validate_entry(entry: str) -> str:
    """Return the entry unchanged, rejecting anything but one short line."""
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} characters")
    return entry


def write_entry(entry: str, output_dir: Path) -> Path:
    """Write the validated entry plus a trailing newline; return its path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / OUTPUT_FILENAME
    output_path.write_text(validate_entry(entry) + "\n", encoding="utf-8")
    return output_path


def main() -> None:
    """Print the entry and save it for the grader, best-effort."""
    entry = validate_entry(ENTRY)
    print(entry)
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(Path(env_dir))
    targets.append(Path("/output"))
    for output_dir in targets:
        try:
            write_entry(entry, output_dir)
        except OSError:
            pass  # best-effort: printing the line above still counts


if __name__ == "__main__":
    main()
