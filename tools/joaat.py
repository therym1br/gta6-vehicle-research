#!/usr/bin/env python3
"""joaat: the game's name hash (Jenkins one-at-a-time, lower case). Every code in this repository is joaat of a name.

    python tools/joaat.py cmn_paint1_colour_black        -> cd483452
    python tools/joaat.py name1 name2 ...
"""
import sys


def joaat(s):
    x = 0
    for c in s.lower().encode():
        x = (x + c) & 0xFFFFFFFF
        x = (x + (x << 10)) & 0xFFFFFFFF
        x ^= x >> 6
    x = (x + (x << 3)) & 0xFFFFFFFF
    x ^= x >> 11
    return "%08x" % ((x + (x << 15)) & 0xFFFFFFFF)


assert joaat("cmn_paint1_colour_black") == "cd483452"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for name in sys.argv[1:]:
        print(joaat(name), name)
