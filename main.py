#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — writes the one-line DIY recipe to /output/entry.txt."""
import os

ENTRY = "Mix 10ml perfumer's alcohol with 2 drops each orange, mandarin, bergamot, orange blossom; 2 drops Turkish rose, jasmine, ylang-ylang, mimosa; 1 drop patchouli, white musk, vanilla, vetiver, tonka, opoponax. Macerate 4 weeks, shake daily, strain; patch-test first, never ingest."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
