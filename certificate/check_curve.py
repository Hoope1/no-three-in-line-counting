"""Verify the exact data for Figure 1 against the main time evolution.

Copyright (c) 2026 Markus Christian Schwankhardt. MIT license.
Run with standard Python 3.10+ and assertions enabled. Use verify.py main
separately for the geometric checks. This file only checks the new table.
"""
import csv
from fractions import Fraction
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run without -O so that all checks remain active.")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "certificate"))
import verify


def main():
    m = 768
    steps = m // 4
    unit = 10**12
    assert verify.COST == unit
    initial, choices = verify.data(24, m)
    tables = [verify.table(w, m) for w in verify.geometry.weights()]
    assert len(tables) == 24 and len(initial) == 7

    # Entry 7 represents the constant bound one. Ties use that bound
    # first, followed by the profiles in increasing index order.
    endpoints = []
    for i, row in enumerate(initial):
        final = verify.evolve(row, choices[i * steps:(i + 1) * steps], tables)
        p = q = 0
        previous = None
        cells = []
        for x, y in zip(row, final):
            p += x
            q += y
            rho = (p * unit + q - 1) // q
            left = rho if previous is None else max(rho, previous)
            assert 0 < rho <= left <= unit
            cells.append((left, rho))
            previous = rho
        assert [a + b for a, b in cells] == verify.costs(row, final)
        endpoints.append(cells)
    endpoints.append([(unit, unit)] * m)

    with (ROOT / "paper" / "figure-1.csv").open("r", encoding="ascii", newline="") as f:
        rows = csv.reader(f)
        assert next(rows) == ["k", "profile", "left", "right", "prefix_numerator"]
        total = 0
        for k in range(m):
            best = min((7, *range(7)), key=lambda i: sum(endpoints[i][k]))
            a, b = endpoints[best][k]
            assert list(map(int, next(rows))) == [k, best, a, b, total]
            total += a + b
        assert next(rows) == [str(m), "", "", "", str(total)]
        assert next(rows, None) is None
    bound = Fraction(total, m * unit)
    assert bound == verify.EXPECTED[24, m] < 1
    print("PASS Figure 1, 768 cells, upper bound", bound, "gap", 1 - bound)


if __name__ == "__main__":
    main()
