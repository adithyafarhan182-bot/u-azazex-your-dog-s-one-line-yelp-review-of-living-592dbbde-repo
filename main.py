#!/usr/bin/env python3
"""Write one Yelp-style review, from the dog who lives there."""

import os
from pathlib import Path

REVIEW = (
    "★★★★☆ Marcus bought a pet camera to watch me sleep, then whispers "
    "through it, “stop doing that,” when I stare back at 3 a.m. "
    "Great couch; landlord startles easily. Would live here again."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
