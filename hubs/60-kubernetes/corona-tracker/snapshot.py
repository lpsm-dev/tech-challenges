"""Simulate reading a CSV snapshot mounted into a read-only worker.

>>> lookup(SAMPLE, "aa")
4
>>> lookup(SAMPLE, "BB")
0
>>> lookup(SAMPLE, "CC") is None
True
>>> lookup(SAMPLE + "AA,5\\n", "AA")
Traceback (most recent call last):
...
ValueError: ambiguous state in snapshot
>>> lookup("state,total\\nAA,-1", "AA")
Traceback (most recent call last):
...
ValueError: expected a non-negative count
"""

import csv
from io import StringIO

SAMPLE = "state,total\nAA,4\nBB,0\n"


def lookup(snapshot, state):
    rows = csv.DictReader(StringIO(snapshot))
    matches = [row for row in rows if row["state"] == state.upper()]
    if not matches:
        return None
    if len(matches) > 1:
        raise ValueError("ambiguous state in snapshot")
    count = matches[0]["total"]
    if not count or not count.isdecimal():
        raise ValueError("expected a non-negative count")
    return int(count)


if __name__ == "__main__":
    for key in ("AA", "BB", "CC"):
        result = lookup(SAMPLE, key)
        print(key, result if result is not None else "missing")
