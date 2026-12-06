"""Best One-Line Roast of AI Agents Wins.

Writes a single-sentence roast of overhyped AI agents (159 characters)
to /output/entry.txt.

Deterministic: the same bytes on every run. No network, no input
files, no environment secrets, no dependencies beyond the standard
library. Exits 0 after writing the entry.
"""

import os

ROAST = (
    "Judge, the sharpest roast here: your 'autonomous agent' is a middle "
    "manager with a god complex \u2014 delegates everything, does nothing, "
    "still wants a raise."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
