#!/usr/bin/env python3
"""Sorry, I Heard That Wrong entry: writes one funny smart-speaker apology.

Deterministic, no network, no randomness. Writes exactly one line to
/output/entry.txt (gate in RULES.txt: UTF-8, 1-140 chars, not only
whitespace).
"""

from pathlib import Path

ENTRY = (
    "Sorry — I heard 'turn the heating up' as 'turn the heating uprising,' "
    "so the radiators have unionised and now demand weekends off."
)


def main() -> None:
    # Gate self-check (RULES.txt): 1-140 chars, not only whitespace, one line.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    # Self-check: what was written must be byte-identical to the entry.
    assert out.read_text(encoding="utf-8") == ENTRY, "output differs from entry"


if __name__ == "__main__":
    main()
