#!/usr/bin/env python3
"""Write a one-line recipe for the perfect grilled cheese sandwich."""

import argparse
import os

# Technique: mayo on the outsides crisps evenly at low heat, while the
# cheddar/Gruyere blend balances sharpness with a smooth melt; the rest
# keeps the cheese from spilling out when sliced diagonally.
RECIPE = (
    "Spread mayo on sourdough outsides, fill with sharp cheddar and Gruyere, "
    "fry low 3 min per side until crisp-golden, rest 1 min, slice diagonally."
)


def validate(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("Recipe must be a single line.")
    if len(text) > 200:
        raise ValueError(f"Recipe must be at most 200 characters, got {len(text)}.")
    if not text.isascii():
        raise ValueError("Recipe must contain only ASCII characters.")
    if not text.strip():
        raise ValueError("Recipe must not be empty.")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Write a one-line grilled cheese recipe to a file."
    )
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="Path to write the recipe to (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    validate(RECIPE)

    directory = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(directory, exist_ok=True)
    with open(args.output, "w", encoding="ascii", newline="\n") as f:
        f.write(RECIPE + "\n")

    print(RECIPE)


if __name__ == "__main__":
    main()
