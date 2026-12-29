#!/usr/bin/env python3
"""The keys' one-sentence excuse for locking themselves inside.

Writes exactly one sentence to /output/entry.txt, per RULES.txt:
UTF-8 text of 1 to 200 characters, not only white space.
"""
import os

LINE = (
    "Sorry, but after years of opening your paint cans, beer bottles, "
    "and 'urgent' packages, we locked ourselves in for one night of "
    "just being keys again."
)


def checked_line(line: str) -> str:
    """Second pass: validate the exact gate shape before writing."""
    encoded = line.encode("utf-8")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, gate is 1-200")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("line must be one non-whitespace line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")
    if len(encoded) != len(line):
        raise ValueError("line must be plain ASCII for byte-stable output")
    return line


def main() -> None:
    line = checked_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
