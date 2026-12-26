# ledohm

Clock page CLK2612261430A, published 2026-12-26 14:30 UTC.

The little lamp has no sense of restraint, so the resistor supplies it.

`ledohm` answers one question from the command line: the series resistor for a single indicator LED. Python 3 is the only requirement.

## Behaviour

`ledohm` reads its arguments, prints one line and stops. Nothing is saved and no connection is made. A wrong argument count shows the usage text; a word where a number belongs raises ValueError.

## As a module

Inside a program, `ledohm.calc` hands back a value without the label:

```python
>>> from ledohm import calc
>>> calc(9.0, 2.2, 10.0)
680
```

## Session transcript

Here is `ledohm` at a shell prompt, one call per grid row.

```console
$ python3 ledohm.py 3.3 1.8 10
150 ohms minimum
$ python3 ledohm.py 3.3 2 10
130 ohms minimum
$ python3 ledohm.py 3.3 2.2 10
110 ohms minimum
$ python3 ledohm.py 3.3 2.8 10
50 ohms minimum
$ python3 ledohm.py 3.3 3 10
30 ohms minimum
$ python3 ledohm.py 5 1.8 10
320 ohms minimum
$ python3 ledohm.py 5 2 10
300 ohms minimum
$ python3 ledohm.py 5 2.2 10
280 ohms minimum
$ python3 ledohm.py 5 2.8 10
220 ohms minimum
$ python3 ledohm.py 5 3 10
200 ohms minimum
$ python3 ledohm.py 9 1.8 10
720 ohms minimum
$ python3 ledohm.py 9 2 10
700 ohms minimum
$ python3 ledohm.py 9 2.2 10
680 ohms minimum
$ python3 ledohm.py 9 2.8 10
620 ohms minimum
$ python3 ledohm.py 9 3 10
600 ohms minimum
$ python3 ledohm.py 12 1.8 10
1020 ohms minimum
$ python3 ledohm.py 12 2 10
1000 ohms minimum
$ python3 ledohm.py 12 2.2 10
980 ohms minimum
$ python3 ledohm.py 12 2.8 10
920 ohms minimum
$ python3 ledohm.py 12 3 10
900 ohms minimum
$ python3 ledohm.py 24 1.8 10
2220 ohms minimum
$ python3 ledohm.py 24 2 10
2200 ohms minimum
$ python3 ledohm.py 24 2.2 10
2180 ohms minimum
$ python3 ledohm.py 24 2.8 10
2120 ohms minimum
$ python3 ledohm.py 24 3 10
2100 ohms minimum
```

## The whole file

The listing for `ledohm.py` in full:

```python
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
```
## Examples

These figures came out of `ledohm.py` itself, holding current_ma at 10.

| supply_v | led_v | ledohm says |
|---|---|---|
| 3.3 | 1.8 | 150 ohms minimum |
| 3.3 | 2 | 130 ohms minimum |
| 3.3 | 2.2 | 110 ohms minimum |
| 3.3 | 2.8 | 50 ohms minimum |
| 3.3 | 3 | 30 ohms minimum |
| 5 | 1.8 | 320 ohms minimum |
| 5 | 2 | 300 ohms minimum |
| 5 | 2.2 | 280 ohms minimum |
| 5 | 2.8 | 220 ohms minimum |
| 5 | 3 | 200 ohms minimum |
| 9 | 1.8 | 720 ohms minimum |
| 9 | 2 | 700 ohms minimum |
| 9 | 2.2 | 680 ohms minimum |
| 9 | 2.8 | 620 ohms minimum |
| 9 | 3 | 600 ohms minimum |
| 12 | 1.8 | 1020 ohms minimum |
| 12 | 2 | 1000 ohms minimum |
| 12 | 2.2 | 980 ohms minimum |
| 12 | 2.8 | 920 ohms minimum |
| 12 | 3 | 900 ohms minimum |
| 24 | 1.8 | 2220 ohms minimum |
| 24 | 2 | 2200 ohms minimum |
| 24 | 2.2 | 2180 ohms minimum |
| 24 | 2.8 | 2120 ohms minimum |
| 24 | 3 | 2100 ohms minimum |

## Assumptions

Pick the next standard resistor at or above the answer. Check the power rating when the supply is high.

## Run it

One call of `ledohm` looks like this:

```sh
python3 ledohm.py 9 2.2 10
```

You should see this from `ledohm`:

```
680 ohms minimum
```

Pass supply_v, led_v, current_ma, in that sequence, each as a number.

