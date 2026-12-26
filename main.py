#!/usr/bin/env python3
"""Two Drops Left: The Passive-Aggressive Coffee Machine Note.

Writes one impeccably polite, passive-aggressive line to
/output/entry.txt, as if taped to the shared office coffee machine
after someone left exactly two drops in the pot.
"""

import os

# The note, revised after a local check run. It addresses the culprit
# as a generous "two-drop donor",
# grants them their technicality (two drops mean the pot is, strictly,
# not empty), then quietly takes the high road by brewing a fresh pot
# and lands the sting: a technicality is not a drink.
NOTE = (
    "Dear two-drop donor, thank you: technically the pot isn't empty, "
    "so nobody had to brew more. I brewed a fresh pot anyway; "
    "technically isn't a beverage."
)


def main() -> None:
    # Gate guard: one line, 1 to 180 characters, never only whitespace.
    assert 1 <= len(NOTE) <= 180
    assert "\n" not in NOTE and NOTE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(NOTE)


if __name__ == "__main__":
    main()
