#!/usr/bin/env python3
"""The phone's funniest excuse at 12 percent, told straight."""

import os

# Twelve percent left, and the phone still has opinions.
# The excuse, spoken in the battery's own voice.
line = "Battery at 12%. You used me as a flashlight to find your other phone. I'm not your side piece."
# Where the phone writes the excuse.
out_dir = "/output"
# The battery makes the place it writes its excuse.
os.makedirs(out_dir, exist_ok=True)
# The excuse goes in entry.txt.
path = os.path.join(out_dir, "entry.txt")
# The battery writes its excuse here.
with open(path, "w", encoding="utf-8") as handle:
    handle.write(line + "\n")
print(line)
