"""Write the one-line Bitcoin price call to /output/entry.txt.

The bounty asks for a single exact USD number for next Friday plus the
single sharpest reason behind it, in at most 160 characters.
"""

import os

ENTRY = (
    "Bitcoin prints $46,850 on Friday Dec 18: with 68% of accounts long "
    "into a spot market that sells every push to $48,700, crowded "
    "positioning unwinds lower."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
