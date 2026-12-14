#!/usr/bin/env python3
"""Entry for make.fun bounty: The Product Photo Prompt Formula.

Writes the product-photo prompt formula to /output/entry.txt.
"""
import os

ENTRY = """Swap only [PRODUCT] + [FINISH]; photography stays locked:
"Studio e-commerce photo of [PRODUCT], [FINISH], centred on seamless matte #F7F3EC, 30° three-quarter view, 85mm lens, f/8, 4:5 crop, 60×90cm softbox 60cm away at 45° left-above, white fill card right, soft contact shadow, crisp detail, true colour; no hands, props, duplicates, warped text, messy reflections."
EXAMPLE: "Studio e-commerce photo of a 50ml amber glass serum bottle, matte black dropper cap, centred on seamless matte #F7F3EC, 30° three-quarter view, 85mm lens, f/8, 4:5 crop, 60×90cm softbox 60cm away at 45° left-above, white fill card right, soft contact shadow, crisp detail, true colour; no hands, props, duplicates, warped text, messy reflections."
Warped text? Regenerate; never upscale it."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Guard: read the entry back and refuse anything outside the gate.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match the intended formula"
    assert 1 <= len(written) <= 780, "entry must be 1-780 characters"
    assert len(written.split()) < 120, "entry must stay under 120 words"


if __name__ == "__main__":
    main()
