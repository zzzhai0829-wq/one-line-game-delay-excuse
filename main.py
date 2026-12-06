#!/usr/bin/env python3
"""One Line, One Excuse - make.fun entry.

Writes a single funny excuse sentence for a game studio delaying its
biggest game to /output/entry.txt. The sealed scorer requires UTF-8 text
of 1 to 200 characters, so the sentence is checked here before writing.
"""

import os

EXCUSE = (
    "The game is delayed because our hero clipped through the floor "
    "of the final level three weeks ago and is still falling, and the "
    "rescue party we sent in after him fell through the same hole."
)


def main() -> None:
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"excuse is {len(text)} characters, must be 1-200")
    if "\n" in text:
        raise SystemExit("excuse must be a single line")
    if not text.endswith("."):
        raise SystemExit("excuse must be one complete sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
