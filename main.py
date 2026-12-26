#!/usr/bin/env python3
"""One line: the phone's funniest excuse at 12 percent battery."""
import os

# Used as a flashlight to find another phone: not a side piece.
line = (
    "Battery at 12%. You used me as a flashlight to find your other phone. "
    "I'm not your side piece."
)

out_dir = "/output"
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(line + "\n")

print(line)
