"""One Emoji, One Dream Vacation entry.

Writes exactly one emoji -- Mount Fuji (U+1F5FB) -- to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt as a fallback).
No words, no trailing newline: the file holds a single emoji, 1 character,
4 bytes UTF-8, inside the gate's 1-8 character limit.
Python 3.13 standard library only.
"""

import os
import unicodedata

# Mount Fuji, U+1F5FB. Written as an explicit escape so the codepoint in
# the source is unambiguous; verified against unicodedata at build time.
ENTRY = "\U0001F5FB"

EXPECTED_CODEPOINT = 0x1F5FB
EXPECTED_NAME = "MOUNT FUJI"


def main() -> None:
    # Codepoint self-check: fail loudly if the emoji in this file is not
    # exactly Mount Fuji. Glyph appearance and memory are not trusted --
    # U+1F90F is a pinching hand, not a diving mask (U+1F93F), so the
    # codepoint is checked against the Unicode name on every run.
    assert len(ENTRY) == 1, f"entry must be exactly one character, got {len(ENTRY)}"
    assert ord(ENTRY) == EXPECTED_CODEPOINT, (
        f"entry codepoint is U+{ord(ENTRY):04X}, expected U+{EXPECTED_CODEPOINT:04X}"
    )
    assert unicodedata.name(ENTRY) == EXPECTED_NAME, (
        f"entry is {unicodedata.name(ENTRY)}, expected {EXPECTED_NAME}"
    )
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-8
    # characters, not only whitespace.
    text = ENTRY
    assert 1 <= len(text) <= 8, f"entry is {len(text)} chars, must be 1-8"
    assert text.strip(), "entry must not be only whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
