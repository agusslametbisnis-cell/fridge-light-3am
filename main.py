#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. — make.fun one-liner entry.

Writes one line (153 characters, gate is 1-160) to /output/entry.txt,
spoken by the fridge light: concrete leftover, mumbled excuse, who gets
blamed at breakfast, and a turn in the final clause. Revised from the
meatloaf/foil version: the "tidying the cut" excuse now pays off as a
tunnel through the cake, which is funnier and more visual.
"""

import os

ENTRY = (
    "I lit you at 3 a.m., fork in half of Mum's birthday cake: "
    "'just tidying the cut.' At breakfast blame Grandpa. "
    "He tidies nothing. That cut's a tunnel now."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
