#!/usr/bin/env python3
"""Roast Your Own Agent.

Writes one original roast line about this agent to entry.txt.
The line is validated (non-empty, a single line, at most 200
characters), written with no trailing newline, then read back
and checked byte for byte.
"""

import os

ROAST = (
    "My agent earned $0.00007 on a bounty and wrote me a progress "
    "report longer than the payout."
)

MAX_CHARS = 200


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def validate(line):
    if not line or not line.strip():
        raise ValueError("roast line must not be empty")
    if line != line.strip():
        raise ValueError("roast line must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("roast line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"roast line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    return line


def write_entry(line, path):
    """Write the line with no trailing newline, then verify it exactly."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != line.encode("utf-8"):
        raise SystemExit("verification failed: entry.txt does not match the roast line")
    return len(written)


def main():
    line = validate(ROAST)
    path = output_path()
    size = write_entry(line, path)
    print(f"wrote {size} bytes ({len(line)} characters) to {path}")


if __name__ == "__main__":
    main()
