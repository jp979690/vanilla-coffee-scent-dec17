#!/usr/bin/env python3
# Revision: gate limits re-checked before submission.
"""Entry for Luxury Vanilla Coffee Room Scent Recipe."""

import os

TEXT = """Vanilla-Coffee Room Scent (for the room only, not for skin)

You need: 250 ml water, 2 tbsp ground coffee, 1 tsp vanilla extract,
1 cinnamon stick, and 2 strips of orange peel.

1. Put everything in a small pan.
2. Simmer on the lowest heat for 20-30 minutes, topping up the water
   so it never boils dry.
3. Switch off the heat and let the gentle steam drift through the room.

Scent: warm cafe vanilla with soft spice and a bright citrus lift;
cosy and rich without smelling sweet. Water-based simmer only - no
flammable solvents. Never leave the pan unattended."""

assert len(TEXT) + 1 <= 780


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
