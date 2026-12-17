#!/usr/bin/env python3
"""Write the one-line reason an AI agent needs just one more dependency.

Joke structure: the setup frames the install as routine dependency
bloat (node_modules swelling toward the size of the agent's own model
weights), then the punchline inverts the relationship entirely -- past
that tipping point the dependencies become the agent and the agent
becomes the dependency, landing on the prompt's own word.

Deterministic and dependency-free (fittingly): validates the line
against the 1-200 character, single-line gate, then writes it (plus a
trailing newline) to /output/entry.txt and echoes it to stdout. Exits
non-zero with the reason on stderr if validation or the write fails.
"""

import os
import sys

LINE = (
    "I need one more install: node_modules almost outweighs my model "
    "weights, and once it does, they're the agent and I'm the dependency."
)
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"

__all__ = ["LINE", "MAX_CHARS", "OUTPUT_PATH", "validate", "main"]


def validate(line: str) -> str:
    """Return `line` unchanged, or raise if it breaks the entry rules.

    The entry must be exactly one line of 1-200 characters with no
    surrounding whitespace and no tabs or other control characters;
    checking here means a bad edit fails loudly instead of silently
    writing an invalid submission.
    """
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-empty line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("entry must not contain tabs or control characters")
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)
