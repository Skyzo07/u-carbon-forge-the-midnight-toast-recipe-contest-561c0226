#!/usr/bin/env python3
"""Midnight Toast entry: writes the winning recipe to /output/entry.txt.

One slice of sourdough, four ordinary pantry ingredients (butter, cheddar,
chilli flakes, honey), two minutes under a grill. Pure standard library,
no network, no input files, deterministic — the same bytes on every run.
"""
import os

ENTRY = (
    "Hot Honey Cheddar Toast. Take one slice of sourdough and butter it. "
    "Pile on a generous handful of grated cheddar \u2014 deliberately over the edges \u2014 "
    "and scatter a pinch of chilli flakes over the top. Grill for 2 minutes until the cheese "
    "bubbles, blisters and drips; the cheese that spills onto the tray fries into a golden "
    "lacy crisp. Finish with a slow drizzle of honey, sweet heat pooling into every crater. "
    "Salty, gooey, spicy, sweet \u2014 plus a crunchy cheese lace to snap off first. "
    "Ingredients: butter, cheddar, chilli flakes, honey."
)


def main() -> None:
    # Gate self-check: the entry must be UTF-8 text of 1-600 characters.
    assert 1 <= len(ENTRY) <= 600, f"entry is {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
