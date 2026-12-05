#!/usr/bin/env python3
"""Quick Wren — The Excuse You Blurt Out After Wiping Production.

Writes one line (max 140 chars) to /output/entry.txt: the excuse a developer
blurts out the second after deleting the production database.
Stdlib only. No network, no files read.
"""

import os

ENTRY = (
    # Beat 1: a tiny, innocent-sounding job — clearing locks.
    # Beat 2: the replica faithfully copies the disaster.
    # Beat 3 (payoff): payroll lived in prod too — everyone in the room is hit.
    "I only ran TRUNCATE on prod to clear locks, the replica synced it, "
    "and apparently payroll lived there too."
)


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert text.strip() == text, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
