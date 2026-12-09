#!/usr/bin/env python3
"""Friday 5 PM Hotfix entry: the sharpest one-line commit message.

Writes exactly one line to /output/entry.txt — a genuine git commit
subject for a Friday 5 PM production hotfix.
"""

# Verb: the fix itself.
FIX = "Fix"
# When: the Friday 5 PM hotfix that went out first.
WHEN = "Friday's 5 PM hotfix"
# What broke: that first hotfix broke production.
BROKE = "that broke prod"

LINE = " ".join([FIX, WHEN, BROKE])

if not 1 <= len(LINE) <= 100:
    raise ValueError(f"entry must be 1-100 chars, got {len(LINE)}")

with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
