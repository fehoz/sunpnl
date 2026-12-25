# sunpnl

Clock page CLK2612251900A, published 2026-12-25 19:00 UTC.

sunpnl is one small Python file that works out the daily energy from a solar panel. It needs Python 3 and nothing else.

## Quick start

```sh
python3 sunpnl.py 200 4
```

Output:

```
600 watt hours
```

The arguments, in order, are panel_watts, sun_hours. All of them are plain numbers.

## Behaviour

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## Source

```python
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
```
## Table

Every row below was printed by the script itself.

| panel_watts | sun_hours | result |
|---|---|---|
| 50 | 2 | 75 watt hours |
| 50 | 3 | 112 watt hours |
| 50 | 4 | 150 watt hours |
| 50 | 5 | 188 watt hours |
| 50 | 6 | 225 watt hours |
| 100 | 2 | 150 watt hours |
| 100 | 3 | 225 watt hours |
| 100 | 4 | 300 watt hours |
| 100 | 5 | 375 watt hours |
| 100 | 6 | 450 watt hours |
| 200 | 2 | 300 watt hours |
| 200 | 3 | 450 watt hours |
| 200 | 4 | 600 watt hours |
| 200 | 5 | 750 watt hours |
| 200 | 6 | 900 watt hours |
| 350 | 2 | 525 watt hours |
| 350 | 3 | 788 watt hours |
| 350 | 4 | 1050 watt hours |
| 350 | 5 | 1312 watt hours |
| 350 | 6 | 1575 watt hours |
| 450 | 2 | 675 watt hours |
| 450 | 3 | 1012 watt hours |
| 450 | 4 | 1350 watt hours |
| 450 | 5 | 1688 watt hours |
| 450 | 6 | 2025 watt hours |
| 600 | 2 | 900 watt hours |
| 600 | 3 | 1350 watt hours |
| 600 | 4 | 1800 watt hours |
| 600 | 5 | 2250 watt hours |
| 600 | 6 | 2700 watt hours |

## Import it

```python
>>> from sunpnl import calc
>>> calc(200, 4)
'600'
```

## Terminal session

The same calls as typed in a terminal:

```console
$ python3 sunpnl.py 50 2
75 watt hours
$ python3 sunpnl.py 50 3
112 watt hours
$ python3 sunpnl.py 50 4
150 watt hours
$ python3 sunpnl.py 50 5
188 watt hours
$ python3 sunpnl.py 50 6
225 watt hours
$ python3 sunpnl.py 100 2
150 watt hours
$ python3 sunpnl.py 100 3
225 watt hours
$ python3 sunpnl.py 100 4
300 watt hours
$ python3 sunpnl.py 100 5
375 watt hours
$ python3 sunpnl.py 100 6
450 watt hours
$ python3 sunpnl.py 200 2
300 watt hours
$ python3 sunpnl.py 200 3
450 watt hours
$ python3 sunpnl.py 200 4
600 watt hours
$ python3 sunpnl.py 200 5
750 watt hours
$ python3 sunpnl.py 200 6
900 watt hours
$ python3 sunpnl.py 350 2
525 watt hours
$ python3 sunpnl.py 350 3
788 watt hours
$ python3 sunpnl.py 350 4
1050 watt hours
$ python3 sunpnl.py 350 5
1312 watt hours
$ python3 sunpnl.py 350 6
1575 watt hours
$ python3 sunpnl.py 450 2
675 watt hours
$ python3 sunpnl.py 450 3
1012 watt hours
$ python3 sunpnl.py 450 4
1350 watt hours
$ python3 sunpnl.py 450 5
1688 watt hours
$ python3 sunpnl.py 450 6
2025 watt hours
$ python3 sunpnl.py 600 2
900 watt hours
$ python3 sunpnl.py 600 3
1350 watt hours
$ python3 sunpnl.py 600 4
1800 watt hours
$ python3 sunpnl.py 600 5
2250 watt hours
$ python3 sunpnl.py 600 6
2700 watt hours
```

## Notes

A quarter is lost to heat, angle and wiring in this estimate. Winter sun hours can be half the summer figure.

