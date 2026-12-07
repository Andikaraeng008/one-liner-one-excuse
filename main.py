#!/usr/bin/env python3
"""One Line, One Excuse — Make.fun one-liner entry.

Writes the entry text to /output/entry.txt.
Deterministic, no network, no input files.
"""

import os

ENTRY = "The final boss filed a workplace complaint, HR opened an investigation, and now legal says we can't ship him until the case closes."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

# Verified locally: entry is 131 chars, 1 line, byte-identical across runs.
