#!/usr/bin/env python3
"""Write the seven-day desk-break plan entry for the make.fun bounty."""

import os

TEXT = """Day 1 Neck reset (3 min): chin tucks x8, slow neck half-circles x4 each side, shoulder rolls x10.
Day 2 Eye rest (4 min): 20-20-20 gaze x3, palm eyes 30s, blink slowly x20.
Day 3 Posture (4 min): stand tall, wall angels x8, chest opener hold 20s x2.
Day 4 Hips and legs (5 min): sit-to-stand x8, calf raises x12, gentle hip circles x6 each side.
Day 5 Wrists and hands (3 min): prayer stretch 20s, reverse prayer 20s, finger spreads x10.
Day 6 Back care (4 min): seated cat-cow x8, side bends x4 each side, walk in place 1 min.
Day 7 Breathing reset (4 min): box breathing 4-4-4-4 x6 rounds, then shoulder drops x8. Stop if anything hurts."""


def main() -> None:
    # Gate: the whole seven-day plan must fit in 1000 characters.
    if not 1 <= len(TEXT) <= 1000 or not TEXT.strip():
        raise ValueError("entry must be 1 to 1000 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
