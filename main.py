#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — writes the one-line DIY recipe to /output/entry.txt.

The entry is assembled from named parts (base, top notes, heart notes, base
notes, maceration steps, safety) so the recipe's structure stays readable,
then validated against the kit gate (1-280 characters) before it is written.
"""
import os

# Parts of the one-line recipe, joined in order below.
BASE = "Mix 10ml perfumer's alcohol with"
TOP_NOTES = "2 drops each orange, mandarin, bergamot, orange blossom"
HEART_NOTES = "2 drops Turkish rose, jasmine, ylang-ylang, mimosa"
BASE_NOTES = "1 drop patchouli, white musk, vanilla, vetiver, tonka, opoponax"
MACERATION = "Macerate 4 weeks, shake daily, strain"
SAFETY = "patch-test first, never ingest"

ENTRY = (
    f"{BASE} {TOP_NOTES}; {HEART_NOTES}; {BASE_NOTES}. "
    f"{MACERATION}; {SAFETY}."
)

MAX_ENTRY_CHARS = 280


def main():
    # Kit gate: /output/entry.txt must be 1-280 UTF-8 characters, not only whitespace.
    if not 1 <= len(ENTRY) <= MAX_ENTRY_CHARS or not ENTRY.strip():
        raise ValueError(f"entry must be 1-{MAX_ENTRY_CHARS} characters, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
