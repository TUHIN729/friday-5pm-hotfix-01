#!/usr/bin/env python3
"""Write one git commit subject line for a Friday 5 PM production hotfix.

The line names what broke (checkout, in the Friday deploy) and that it
is fixed, in as few hard words as possible. The wit comes from the hour
itself: 5 PM on a Friday, the weekend about to start.
"""

import os

LINE = "fix: Friday 5 PM deploy broke checkout; weekend saved"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
