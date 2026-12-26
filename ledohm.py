#!/usr/bin/env python3
"""ledohm: series resistor for a single indicator LED."""
import sys
from math import ceil


def calc(supply_v, led_v, current_ma):
    """ledohm takes supply_v, led_v, current_ma."""
    return ceil((supply_v-led_v)/(current_ma/1000))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: ledohm.py supply_v led_v current_ma")
    ledohm_in = [float(x) for x in sys.argv[1:]]
    print(calc(*ledohm_in), "ohms minimum")
