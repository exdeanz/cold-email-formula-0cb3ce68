#!/usr/bin/env python3
"""One reusable cold-email subject-line formula, plus one filled example.

The program prints nothing to the entry itself: it only assembles the
formula from its three slots, fills each slot with a concrete value,
checks the result against the competition gate, and writes it out.
"""

import os
import sys

MAX_CHARS = 280
MAX_WORDS = 39

# Each slot: (placeholder shown in the formula, concrete fill for the example).
SLOTS = (
    ("[recipient's recent win]", "Your Lisbon coffee shop hit 40% repeat customers"),
    ("[your offer]", "I can lift it 10 points"),
    ("[time]", "30 days"),
)


def render(parts):
    """Join the three slot values the way a subject line reads."""
    win, offer, when = parts
    return f"{win}, {offer} in {when}"


def assemble():
    placeholders = [slot for slot, _ in SLOTS]
    fills = [fill for _, fill in SLOTS]
    formula_line = "Formula: " + render(placeholders)
    example_line = "Example: " + render(fills)
    return formula_line + "\n" + example_line + "\n"


def gate(text):
    """Fail loudly if the entry would fail the scorer's gate."""
    if not text.strip():
        raise SystemExit("entry is blank")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        raise SystemExit("entry is 40 words or more")
    for banned in ("FREE", "!!"):
        if banned in text:
            raise SystemExit(f"spam marker present: {banned!r}")
    formula_line, example_line = text.strip().split("\n")
    for placeholder, fill in SLOTS:
        if placeholder not in formula_line:
            raise SystemExit(f"slot {placeholder} missing from formula")
        if fill not in example_line:
            raise SystemExit(f"fill {fill!r} missing from example")
    return len(text), len(text.split())


def main(argv=None):
    entry = assemble()
    chars, words = gate(entry)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as out:
        out.write(entry)
    sys.stdout.write(f"wrote {target} ({chars} chars, {words} words)\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
