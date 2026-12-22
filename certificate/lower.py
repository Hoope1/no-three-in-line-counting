"""Certify the density profile for the lower bound. See the accompanying article, Section 8.
Copyright (c) 2026 Markus Christian Schwankhardt. MIT license. Python 3.10+.

The profile is a polynomial rho(u, w) on [-1, 1]^2, even in both variables and symmetric.
With normalized area put L(p, q) = integral of rho along the segment from p to q,
B(p) = integral of rho(q) L(p, q) dq, mu = integral of rho and J = integral of rho B.
All steps use integers and fractions. The program proves

  0 < rho < 4,
  every horizontal or vertical segment carries less than 2,
  every segment of slope 1 or -1 carries less than 2,
  B < 8/5 < pi^2/6,
  mu - 3 J / pi^2 > 0.74656.

It does not check the results of arXiv:2612.12629v1 that turn these facts into a count.
"""
from fractions import Fraction as F
import json
from math import comb, factorial, lcm
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled, without -O.")

INPUT = Path(__file__).resolve().parent/"inputs"/"density.json"
TARGET = F(74656, 100000)
CAP = F(8, 5)


def load():
    """Symmetric coefficient matrix c[i][j] of P_2i(u) P_2j(w)."""
    source = json.loads(INPUT.read_text("ascii"))
    K, den, rows = source["half_degree"], source["denominator"], source["upper_triangle"]
    assert len(rows) == K+1 and all(len(r) == K+1-i for i, r in enumerate(rows))
    assert den > 0 and all(isinstance(x, int) for r in rows for x in r)
    c = [[F(0)]*(K+1) for _ in range(K+1)]
    for i, row in enumerate(rows):
        for step, x in enumerate(row):
            c[i][i+step] = c[i+step][i] = F(x, den)
    return K, c


def even_legendre(K):
    """Coefficients of P_0, P_2, ..., P_2K in powers of the squared variable."""
    old, new, result = [F(1)], [F(0), F(1)], [[F(1)]]
    for n in range(1, 2*K):
        row = [F(0)]*(n+2)
        for i, a in enumerate(new):
            row[i+1] += F(2*n+1, n+1)*a
        for i, a in enumerate(old):
            row[i] -= F(n, n+1)*a
        old, new = new, row
        if n % 2:
            assert sum(new) == 1 and not any(new[1::2])
            result.append(new[::2])
    return result


def transpose(p):
    return [list(r) for r in zip(*p)]


def bernstein(a):
    """Power basis to Bernstein basis on [0, 1], up to a common positive factor."""
    d = len(a)-1
    n = lcm(*(comb(d, i) for i in range(d+1)))
    b = [x*(n//comb(d, i)) for i, x in enumerate(a)]
    return [sum(comb(k, i)*b[i] for i in range(k+1)) for k in range(d+1)]


def halves(b):
    """De Casteljau at the midpoint, both halves multiplied by 2^degree."""
    d, left, right, row = len(b)-1, [], [], list(b)
    for k in range(d+1):
        left.append(row[0] << (d-k))
        right.append(row[-1] << (d-k))
        row = [x+y for x, y in zip(row, row[1:])]
    return left, right[::-1]


def prove_positive(p, name, limit=40):
    """Prove p > 0 on the unit square. Rows are powers of the first variable."""
    n = lcm(*(F(x).denominator for r in p for x in r))
    b = [bernstein([int(x*n) for x in r]) for r in p]
    stack, pieces, deepest = [(transpose([bernstein(r) for r in transpose(b)]), 0)], 0, 0
    while stack:
        b, depth = stack.pop()
        if min(map(min, b)) > 0:
            pieces += 1
            deepest = max(deepest, depth)
            continue
        # Corner coefficients are values of the polynomial.
        assert min(b[0][0], b[0][-1], b[-1][0], b[-1][-1]) > 0, name+" is false"
        assert depth < limit, name+" was not proved"
        if len(b[0]) > 1 and (depth % 2 == 0 or len(b) == 1):
            pairs = [halves(r) for r in b]
            stack += [([x for x, _ in pairs], depth+1), ([y for _, y in pairs], depth+1)]
        else:
            pairs = [halves(r) for r in transpose(b)]
            stack += [(transpose([x for x, _ in pairs]), depth+1),
                      (transpose([y for _, y in pairs]), depth+1)]
    print("proved", name, "pieces", pieces, "depth", deepest, flush=True)


def below(bound, p):
    """The polynomial bound - p."""
    return [[(bound if a == b == 0 else 0)-x for b, x in enumerate(r)] for a, r in enumerate(p)]


def pi_lower():
    """Machin's formula. An even number of terms is below, an odd number above."""
    def arctan(x, terms):
        return sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(terms))
    return 16*arctan(F(1, 5), 24)-4*arctan(F(1, 239), 9)


def main():
    K, c = load()
    P, r = even_legendre(K), range(K+1)
    rho = [[sum(c[i][j]*P[i][a]*P[j][b] for i in range(a, K+1) for j in range(b, K+1))
            for b in r] for a in r]
    mu = c[0][0]
    assert mu == sum(rho[a][b]/((2*a+1)*(2*b+1)) for a in r for b in r)
    prove_positive(rho, "rho > 0")
    prove_positive(below(4, rho), "rho < 4")

    axis = [sum(c[i][0]*P[i][a] for i in range(a, K+1)) for a in r]
    assert axis == [sum(rho[a][b]/(2*b+1) for b in r) for a in r]
    prove_positive(below(2, [[x] for x in axis]), "axis segments < 2")

    # On slope one the segment from (-1, 1-2s) to (2s-1, 1) carries
    # s * integral of rho(2st-1, 1-2s(1-t)) over 0 <= t <= 1. Here 0 <= s <= 1.
    diagonal = [F(0)]*(4*K+2)
    for a in r:
        for b in r:
            for p in range(2*a+1):
                for q in range(2*b+1):
                    beta = F(factorial(p)*factorial(q), factorial(p+q+1))
                    diagonal[p+q+1] += (rho[a][b]*comb(2*a, p)*comb(2*b, q)
                                        * (-1)**(p+q)*2**(p+q)*beta)
    prove_positive(below(2, [[x] for x in diagonal]), "diagonal segments < 2")

    moment = [[sum(rho[a][b]/((2*a+2*i+1)*(2*b+2*j+1)) for a in r for b in r) for j in r] for i in r]
    H = [[comb(2*i+2*j, 2*i)*moment[i][j] for j in r] for i in r]
    B = [[F(0)]*(K+1) for _ in r]
    J = F(0)
    for i in r:
        for j in r:
            factor = rho[i][j]/((2*i+2*j+1)*comb(2*i+2*j, 2*i))
            for a in range(i+1):
                for b in range(j+1):
                    B[a][b] += factor*H[i-a][j-b]*comb(2*a+2*b, 2*a)
                    J += factor*H[i-a][j-b]*H[a][b]
    assert J == sum(B[a][b]*moment[a][b] for a in r for b in r)
    pi = pi_lower()
    assert F(314159265358979, 10**14) < pi < F(314159265358980, 10**14)
    assert 6*CAP < pi**2
    prove_positive(below(CAP, B), "B < 8/5 < pi^2/6")

    value = mu-3*J/pi**2
    assert value > TARGET, "target not reached"
    assert int(mu*10**10) == 11106695919 and int(J*10**10) == 11978698166
    print("mu", mu, "J", float(J))
    print("lower coefficient for all sizes", float(value), ">", float(TARGET))
    print("for size c*n: c -", float(3*J/pi**2/mu**3), "c^3, valid for 0 < c <= mu")
    print("PASS lower")


if __name__ == "__main__":
    main()
