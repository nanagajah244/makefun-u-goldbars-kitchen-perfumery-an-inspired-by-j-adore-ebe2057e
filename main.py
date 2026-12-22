#!/usr/bin/env python3
"""Write the inspired-by J'adore kitchen perfumery entry text."""

import os
from pathlib import Path

ENTRY = (
    "Inspired by J'adore's public notes, an original home blend, not the proprietary formula. "
    "All amounts in grams; total 20.00. Perfumer's alcohol 16.00. "
    "Top: pear accord 0.20, melon accord 0.10, magnolia oil 0.30, peach accord 0.20, "
    "mandarin oil 0.20, bergamot oil 0.10. "
    "Heart: jasmine absolute 0.50, lily-of-the-valley accord 0.40, tuberose absolute 0.40, "
    "freesia accord 0.30, rose absolute 0.30, orchid accord 0.20, plum accord 0.10, "
    "violet accord 0.10. "
    "Base: musk accord 0.30, vanilla absolute 0.10, cedarwood oil 0.10, blackberry accord 0.10. "
    "On a scale, weigh base, then heart, then top into a glass: bright fruit over a "
    "white-floral heart on soft musk-vanilla. "
    "Add alcohol, swirl until clear, pour into a small spray bottle. "
    "Seal, macerate 2 weeks dark and cool, shake daily week 1, then rest 3 days. "
    "Patch test inner elbow 24 h; stop if red/itchy; keep from eyes/flame."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 900 or not ENTRY.strip():
        raise ValueError(f"entry must be 1-900 non-whitespace characters, got {len(ENTRY)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
