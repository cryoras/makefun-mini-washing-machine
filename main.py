"""Produce a washing machine's one-line entry for the make.fun competition.

The machine treats a forgotten tissue as evidence to circulate through the
wash. Keep the entry within 280 characters and write its exact UTF-8 bytes,
without appending a line ending.
A washing-machine keyword keeps the voice specific to the laundry.
"""

import os
from pathlib import Path


ENTRY_TEXT = "I found one tissue in your pocket and issued every garment in the drum its own copy of your mistake."


def validate_entry(text: str) -> bytes:
    """Check the entry's length and sentence shape, then encode it strictly."""
    if not 1 <= len(text) <= 280:
        raise ValueError("Expected between 1 and 280 characters.")
    if not text.strip():
        raise ValueError("The entry needs visible text.")
    if any(character in text for character in "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"):
        raise ValueError("The entry must stay on a single line.")
    if text.count(".") != 1 or not text.endswith(".") or any(
        character in text for character in "!?"
    ):
        raise ValueError("Use one sentence ending in exactly one period.")
    if not any(word in text.casefold() for word in ("drum", "spin", "rinse", "lint", "detergent")):
        raise ValueError("The entry must include a washing-machine word: drum, spin, rinse, lint, or detergent.")
    return text.encode("utf-8", errors="strict")


def main() -> None:
    """Write the validated entry to the configured output directory."""
    entry_bytes = validate_entry(ENTRY_TEXT)
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(entry_bytes)


if __name__ == "__main__":
    main()
