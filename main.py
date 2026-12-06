#!/usr/bin/env python3
"""One Line, 2027 — deterministic entry writer.

Writes a single bold, specific 2027 prediction to /output/entry.txt.
No randomness, no network, no clock reads. The entry is a fixed string.
"""

ENTRY = "By Christmas 2027, Bitcoin at $350,000 turns gold into the pet rock of portfolios \u2014 shiny, heavy, and going nowhere."

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> None:
    assert ENTRY, "entry must not be empty"
    assert ENTRY.strip(), "entry must not be only whitespace"
    length = len(ENTRY)
    assert MIN_CHARS <= length <= MAX_CHARS, (
        f"entry length {length} outside {MIN_CHARS}..{MAX_CHARS}"
    )
    assert "\n" not in ENTRY, "entry must be a single line"

    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        round_tripped = f.read()
    assert round_tripped == ENTRY, "round-trip mismatch"
    assert round_tripped.encode("utf-8"), "entry must be valid UTF-8"

    print(f"wrote /output/entry.txt ({length} characters)")
    print(ENTRY)


if __name__ == "__main__":
    main()
