#!/usr/bin/env python3
"""Write one short DIY perfume recipe to /output/entry.txt (stdlib only)."""
import os

ENTRY = """Citrus-Veil Mademoiselle: original inspired-by blend (not Chanel's formula). Makes 10 ml.
Need: 10 ml spray bottle, funnel, 8.5 ml perfumer's alcohol (or 190-proof vodka), dropper oils.
Twist: build upside-down, base first and citrus last, and split the lychee to bridge flowers to musk.
1) Base in bottle: white musk fragrance oil 3 drops, vanilla 2, patchouli 1, vetiver 1. Swirl 10 sec.
2) Heart: May rose 4 drops, jasmine 3, lychee fragrance oil 1. Swirl; wait 5 min.
3) Top: Sicilian (sweet) orange 6 drops, bergamot FCF 5, lychee 1 more. Add alcohol, cap, shake 30 sec.
4) Rest dark overnight, shake, spray. Ready next day; smoother in a week.
Patch-test first; FCF bergamot is sun-safe. Sparkling citrus over rose-jasmine-lychee, drying to patchouli-vetiver-vanilla white musk.
"""

REQUIRED = [
    "Sicilian", "orange", "bergamot", "May rose", "jasmine", "lychee",
    "patchouli", "vetiver", "vanilla", "white musk",
]


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 800, f"entry must be 1-800 chars, got {len(text)}"
    assert text.strip(), "entry must not be only white space"
    for note in REQUIRED:
        assert note.lower() in text.lower(), f"missing public note: {note}"
    assert "not Chanel's formula" in text, "must not claim the commercial formula"
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
