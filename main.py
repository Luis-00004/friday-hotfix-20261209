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

# Each part must be non-empty and plain ASCII: a commit subject is
# one plain line, so a stray empty or non-ASCII part would silently
# corrupt the message or break the 1-100 char contract below.
for _part in (FIX, WHEN, BROKE):
    if not _part or not _part.isascii():
        raise ValueError(f"entry part must be non-empty ASCII, got {_part!r}")

LINE = " ".join([FIX, WHEN, BROKE])

if not 1 <= len(LINE) <= 100:
    raise ValueError(f"entry must be 1-100 chars, got {len(LINE)}")

with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)

# Self-check: re-read what was written and confirm the bytes on disk
# are exactly the line — no trailing newline, no encoding surprise.
with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
    if f.read() != LINE:
        raise ValueError("written entry does not match the line")
