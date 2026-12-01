#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes one line, in a cat's voice, complaining about its human,
to /output/entry.txt (or $OUTPUT_DIR/entry.txt for local runs).

The line was chosen by scoring three drafts against the judge brief
(pet voice first, then laugh, specificity, tightness, freshness):
  A (winner, 72/75): "You renamed me 'Mister Biscuits' and now I have
     to live with that in front of the other cats."
  B (67/75): handshake-as-employment gag.
  C (69/75): sunny-spot theft, "filed under crimes".
The winner is a fresh angle (no walks/dinner/vacuum), one tight line,
and a grievance only a named pet could have.
"""

import os
import sys

ENTRY = (
    "You renamed me 'Mister Biscuits' and now I have to live with that "
    "in front of the other cats."
)


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 140):
        print(f"entry is {len(text)} chars, must be 1-140", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is whitespace only", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Single line, no trailing newline: the gate counts every character,
    # and the entry is one line exactly as written above.
    assert "\n" not in text, "entry must be a single line"
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
