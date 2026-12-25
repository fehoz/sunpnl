#!/usr/bin/env python3
"""sunpnl: daily energy from a solar panel."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: panel_watts, sun_hours."""
    return round(a*b*0.75)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: sunpnl.py panel_watts sun_hours")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "watt hours")
