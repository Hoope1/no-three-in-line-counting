"""Reproduce the exact upper bound. See the accompanying article, Sections 6 and 7.
Copyright (c) 2026 Markus Christian Schwankhardt. MIT license. Python 3.10+.
"""
import argparse
from bisect import bisect_left
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled, without -O.")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import geometry

COST = 10**12
EXPECTED = {
    (19, 384): F(63999149113293, 64000000000000),
    (19, 512): F(255992475610647, 256000000000000),
    (19, 768): F(767968519000921, 768000000000000),
    (24, 384): F(383871847077583, 384000000000000),
    (24, 512): F(511820877827291, 512000000000000),
    (24, 768): F(383861198950073, 384000000000000),
}
SINGLE = {
    384: F(63987036167927, 64000000000000),
    512: F(102377478939577, 102400000000000),
    768: F(383910726951181, 384000000000000),
}
# Weight 0 alone, without axis capacities. Comparison value only, above one.
BASELINE = F(77218828409317, 76800000000000)


def table(weight, M):
    """The three exact floors g,l,r in Section 7.1, for 0 <= c < M."""
    d, q, b, _, A, _, e, lam = weight
    p = [-2*v for v in geometry.power(d, b)]
    p[0] += q-e
    R = 2*M
    L = lcm(*range(1, 2*d+2, 2))
    den = lam*L*R**(2*d+1)
    w = [x*R**(2*d-2*i) for i, x in enumerate(p)]
    h = [v*(L//(2*i+1)) for i, v in enumerate(w)]

    def value(t, z):
        acc = 0
        for v in reversed(z):
            acc = acc*t*t+v
        return acc

    const = R*value(R, h)

    def integral(t):
        return 100*A*M*(const-t*value(t, h))

    g, left, right = [], [], []
    for c in range(M):
        t = R-2*c
        corner, mid = integral(t), integral(t-1)
        half = 50*A*L*R*value(t-1, w)
        assert mid-half <= corner <= mid+half <= integral(t-2)
        g.append(corner//den)
        left.append((mid-half)//den)
        right.append((mid+half)//den)
    assert g[0] == 0
    return g, left, right


def root(u):
    """Floor cube root, verified without floating point."""
    assert u > 0
    v = 1 << ((u.bit_length()+2)//3)
    while True:
        t = (2*v+u//(v*v))//3
        if t >= v:
            assert v**3 <= u < (v+1)**3
            return v
        v = t


def cell(prefix, w, triple, M):
    # prefix lists the NEGATIVES of earlier roots in increasing order,
    # followed by a zero sentinel. Integrate exactly on each gap.
    g, left, right = triple
    m = bisect_left(prefix, -w)
    above = 0
    if m:
        above = (-prefix[m-1]-w)*g[m]
        for j in range(1, m):
            above += (prefix[j]-prefix[j-1])*g[j]
    a = above + (prefix[m]+w)*left[m]
    b = above + (prefix[m]+w)*right[m]
    for j in range(m+1, len(prefix)):
        length = prefix[j]-prefix[j-1]
        a += length*left[j]
        b += length*right[j]
    prefix.insert(m, -w)
    assert a <= b
    if a < 0:
        return (0, 0)
    # Multiply by 10**8 * (2/M) / (10**7 * 10**7).
    u, v = a//(M*500000), b//(M*500000)
    p = min((u+v)//2, (3*u)//2)
    return tuple(303963550*p*p*(3*z-2*p)//10**18 for z in (u, v))


def suffix_minimum(v):
    out = list(v)
    for k in range(len(out)-2, -1, -1):
        out[k] = min(out[k], out[k+1])
    return out


def bounds(y, branches, tables, old=None):
    prefix, pairs = [0], []
    for k, v in enumerate(y):
        pair = cell(prefix, root(v*500000), tables[branches[k]], len(y))
        if old is not None and any(x < z for x, z in zip(pair, old[k])):
            pair = old[k]
        pairs.append(pair)
    joints = [min(a[1], b[0]) for a, b in zip(pairs, pairs[1:])]
    return suffix_minimum([0]+joints+[pairs[-1][1]]), pairs


def evolve(initial, choices, tables):
    y = initial[:]
    for branches in choices:
        # The SAME branch is used in each cell throughout this step.
        b, pairs = bounds(y, branches, tables)
        star = [v+2*(b[k+1]-b[k]) for k, v in enumerate(y)]
        larger, _ = bounds(star, branches, tables, pairs)
        c = suffix_minimum(x-z for x, z in zip(larger, b))
        assert c[0] == 0 and all(c[k]+b[k] <= larger[k] for k in range(len(b)))
        y = [v+c[k+1]-c[k] for k, v in enumerate(star)]
    assert all(v >= z > 0 for v, z in zip(y, initial))
    return y


def costs(initial, final):
    top = bottom = previous = 0
    result = []
    for x, y in zip(initial, final):
        top += x
        bottom += y
        rho = -(-COST*top//bottom)
        assert (rho-1)*bottom < COST*top <= rho*bottom
        result.append(max(previous, rho)+rho)
        previous = rho
    return result


def data(J, M):
    path = geometry.DATA
    source = (path/f"profiles-{M}.txt").read_text("ascii").splitlines()
    header, *profiles = [list(map(int, row.split())) for row in source]
    N = M//4
    assert header == [N, M] and len(profiles) == 7
    assert all(len(r) == M and min(r) > 0 for r in profiles)
    text = (path/f"branches-{J}-{M}.txt").read_text("ascii").splitlines()
    assert len(text) == 7*N
    assert all(len(r) == M and "a" <= min(r) <= max(r) < chr(97+J) for r in text)
    return profiles, [[ord(ch)-97 for ch in row] for row in text]


def calculate(J, M, single=False):
    x, witness = data(J, M)
    tables = [table(w, M) for w in list(geometry.weights())[:J]]
    N = M//4
    best = [2*COST]*M
    for i in ([1] if single else range(7)):
        final = evolve(x[i], witness[i*N:(i+1)*N], tables)
        row = costs(x[i], final)
        integral = F(sum(row), M*COST)
        if J == 24 and i == 1:
            assert integral == SINGLE[M] < 1
        print("weights", J, "cells", M, "profile", i, integral, flush=True)
        best = [min(a, b) for a, b in zip(best, row)]
    result = F(sum(best), M*COST)
    if single:
        assert result == SINGLE[M]
    else:
        assert result == EXPECTED[J, M]
    assert result < 1
    print("upper bound", result, "strict gap", 1-result, flush=True)
    return result


def baseline(M=768):
    """Bound from weight 0 alone. Its penalty vanishes, so no capacity enters."""
    x, _ = data(24, M)
    weight = next(geometry.weights())
    assert not any(weight[2])
    tables = [table(weight, M)]
    choices = [[0]*M]*(M//4)
    best = [2*COST]*M
    for i, row in enumerate(x):
        cost = costs(row, evolve(row, choices, tables))
        print("weight 0 only, cells", M, "profile", i, F(sum(cost), M*COST), flush=True)
        best = [min(a, b) for a, b in zip(best, cost)]
    result = F(sum(best), M*COST)
    assert result == BASELINE
    print("weight 0 only, upper bound", result, flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["short", "main", "full", "base"],
                        nargs="?", default="full")
    mode = parser.parse_args().mode
    geometry.check()
    if mode == "short":
        calculate(24, 384, single=True)
    elif mode == "main":
        calculate(24, 768)
    elif mode == "base":
        baseline()
    else:
        for J, M in EXPECTED:
            calculate(J, M)
    print("PASS", mode)


if __name__ == "__main__":
    main()
