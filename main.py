#!/usr/bin/env python3
"""Write one deadpan status line for a five-minute task on day three."""
import os
from pathlib import Path

LINE = (
    "Day three: I gave the five-minute task a subagent task force, whose "
    "first deliverable is a meeting about forming a smaller task force."
)


def validate(line: str) -> str:
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    # One sentence: exactly one terminal full stop, at the end.
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence ending in a full stop")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(validate(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
