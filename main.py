#!/usr/bin/env python3
"""Write one short cold brew concentrate recipe to /output/entry.txt.

The recipe is a 1:5 concentrate (100g coffee to 500g water) diluted
1:2 before serving, landing the served cup at a balanced 1:15 overall.
It fits the 180-character cap exactly, with no trailing newline.
"""

import os

ENTRY = (
    "100g coarse coffee (raw-sugar size)+500g cold filtered water in jar; "
    "stir, cover, steep 16h. Strain via paper filter; never squeeze"
    "—bitter fines. Dilute 1:2 water/ice (1:15 final)."
)


def main() -> None:
    """Print the recipe and write it to /output/entry.txt when possible."""
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        # Local runs may not be able to create /output; printing still works.
        pass


if __name__ == "__main__":
    main()
