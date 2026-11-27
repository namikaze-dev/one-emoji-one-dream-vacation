#!/usr/bin/env python3
"""make.fun entry: One Emoji, One Dream Vacation.

Writes one emoji to /output/entry.txt: the dream vacation.
"""

TEXT = "🐧"


def main() -> None:
    import os

    assert 1 <= len(TEXT) <= 8, "entry must be 1-8 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
