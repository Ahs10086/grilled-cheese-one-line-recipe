#!/usr/bin/env python3
"""Write the one-line grilled cheese recipe to entry.txt.

The recipe is a single sentence of at most 200 characters: bread and its
thickness, a two-cheese blend by weight, mayonnaise instead of butter on
the outside with a Parmesan crust as the memorable trick, low covered
heat with a time per side, and a short rest before halving.
"""

import os
from pathlib import Path

LINE = (
    "Spread 2 tsp mayo (not butter) + 2 tsp Parmesan on outsides of "
    "two sourdough slices (1.5cm), fill to edges with 40g grated Gruyere "
    "+ 40g mozzarella, cook covered on low 3 min/side, rest 1 min, halve."
)


def validate(candidate: str) -> None:
    """Enforce the contest format: one line, 1-200 characters, unpadded."""
    if not 1 <= len(candidate) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(candidate)}")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("line must be a single line")
    if candidate.strip() != candidate:
        raise ValueError("line must not have leading or trailing whitespace")


def output_directory() -> Path:
    """Use MAKEFUN_OUTPUT_DIR when set, otherwise the contest default."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def main() -> None:
    validate(LINE)
    payload = LINE.encode("utf-8")
    directory = output_directory()
    directory.mkdir(parents=True, exist_ok=True)
    entry_path = directory / "entry.txt"
    entry_path.write_bytes(payload)
    # Read back raw bytes so a stray newline or re-encoding cannot slip by.
    found = entry_path.read_bytes()
    if found != payload:
        raise RuntimeError("read-back bytes do not match the intended line")
    validate(found.decode("utf-8"))


if __name__ == "__main__":
    main()
