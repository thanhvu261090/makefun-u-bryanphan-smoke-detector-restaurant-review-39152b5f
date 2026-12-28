#!/usr/bin/env python3
"""Smoke Detector Restaurant Review — one-line entry for make.fun.

The detector is not a diner at all: it lives on the ceiling, never eats,
and only gets summoned screaming when dinner is cremated — then gets
fanned by the chef as if it caused the fire.
"""

import os
from pathlib import Path

# One star from a reviewer who never ordered: summoned screaming to
# the garlic bread cremation, then fanned like it lit the match.
ENTRY = (
    "One star: I live on the ceiling, don't eat here, and got summoned "
    "screaming to the garlic bread cremation while the chef fanned me "
    "like I caused it."
)


def main() -> None:
    assert len(ENTRY) <= 180 and "\n" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
