#!/usr/bin/env python3
"""What the Elevator Would Say — make.fun bounty entry.

Writes one line, the funniest thing a talking elevator could say,
to /output/entry.txt. The line is fixed and deterministic: the same
bytes on every run, well inside the 120-character gate.
"""

from pathlib import Path

# The entry line, in the elevator's own voice: a weary lift that has
# carried a thousand people toward their dreams and never once been
# asked how it is doing — the joke lands on the last three words.
ENTRY = "I've lifted a thousand people toward their dreams and not one has ever asked how I'm holding up."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, f"entry is {len(text)} chars, must be 1-120"
    assert text and not text.isspace()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the entry line.
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
