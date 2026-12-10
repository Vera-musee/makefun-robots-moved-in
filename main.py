"""The Robots Moved In: One-Line Joke Contest.

Writes a single line (max 240 characters) to <output_dir>/entry.txt.
Standard library only, no network, no randomness, fully deterministic.
"""

import os
from pathlib import Path

JOKE = (
    "My robot vacuum sighs at the crumbs I drop, and yesterday it stuck "
    "a chore list to the fridge — I now take orders from an appliance "
    "that eats dust for a living."
)


def build_joke() -> str:
    """Assemble the joke and reject accidental double spaces."""
    text = JOKE.strip()
    if "  " in text:
        raise ValueError("joke contains a double space")
    return text


def main() -> None:
    # The sealed gate accepts 1-240 characters of non-whitespace text.
    text = build_joke()
    if not text or len(text) > 240 or "\n" in text:
        raise ValueError("joke must be a single line of 1-240 characters")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
