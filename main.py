#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. — make.fun one-liner entry.

Writes one line (147 characters, gate is 1-160) to /output/entry.txt,
spoken by the fridge light: concrete leftover, mumbled excuse, who gets
blamed at breakfast, and a turn in the final clause.
"""

import os

ENTRY = (
    "I lit Dad's cold meatloaf at 3 a.m., no plate: "
    "'just checking it's still good.' By breakfast the dog did it. "
    "Dogs don't rewrap foil—you did, badly."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
