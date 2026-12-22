"""Exact checks for Sections 3 and 6. Python 3.10+ standard library.
Copyright (c) 2026 Markus Christian Schwankhardt. MIT license.
"""
from functools import lru_cache
from fractions import Fraction as F
from math import comb, factorial, lcm, isqrt
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("The certificates require assertions. Do not use -O.")

DATA = Path(__file__).resolve().parent / "inputs"


def weights():
    rows = json.loads((DATA / "weights.json").read_bytes())
    assert len(rows) == 24
    for i, row in enumerate(rows):
        d, q, b, c, A, n = [row[k] for k in (
            "order", "denominator", "b", "c", "scale", "subdivision")]
        assert d in (20, 28) and len(b) == d and len(c) == d+1
        assert all(len(v) == d+1 for v in c)
        assert all(type(x) is int for x in [d, q, A, n] + b + sum(c, []))
        assert q == (10**13 if i < 19 else 10**14)
        assert n in (144, 154, 192) and 0 < A < 300000
        e = q // (10**10 if i < 19 else 10**8)
        yield d, q, b, c, A, n, e, (q-e if i == 0 else q)


def nonnegative(b, depth=0):
    """Check the Bernstein coefficients of the derivative by bisection."""
    if min(b) >= 0:
        return
    assert b[0] >= 0 and b[-1] >= 0 and depth < 32
    left, right = [], []
    while b:
        # Keep a common factor of 2**(degree) for the two halves.
        left.append(b[0] << (len(b)-1))
        right.append(b[-1] << (len(b)-1))
        b = [x+y for x, y in zip(b, b[1:])]
    nonnegative(left, depth+1)
    nonnegative(right[::-1], depth+1)


def power(d, b):
    """Power coefficients of q*g(t), starting with its constant term."""
    return [comb(d, u)*sum((-1)**(u-i)*comb(u-1, i-1)*b[i-1]
                           for i in range(1, u+1)) for u in range(d+1)]


def transform(matrix, basis):
    """Compute basis.T @ matrix @ basis, with no symmetry assumption."""
    def one(a):
        return [[sum(x*y for x, y in zip(row, col)) for col in zip(*basis)]
                for row in zip(*a)]
    return one(one(matrix))


@lru_cache(None)
def projection_table(d):
    # Coefficients of x^(2p)y^(2r) from u^(2i) w^(2p+2r), scaled by h.
    h = factorial(4*d+1)
    table = []
    for j in range(d+1):
        for p in range(j+1):
            r = j-p
            beta = [comb(2*j, 2*p)*factorial(2*p+t)*factorial(2*r)
                    * (h//factorial(2*j+t+1))*(-2)**t for t in range(2*d+1)]
            table.append((p, r, [sum(comb(2*i, t)*beta[t] for t in range(2*i+1))
                                  for i in range(d+1)]))
    return table, h


def project(d, q, b, c, e):
    nonnegative(b)
    assert 0 <= 2*sum(b) <= q-e
    # Row i is the even-power expansion of 4**d * P_(2i).
    legendre = [[(-1)**(i-j)*comb(2*i, i+j)*comb(2*i+2*j, 2*i)*4**(d-i)
                 if i >= j else 0 for j in range(d+1)] for i in range(d+1)]
    assert all(sum(row) == 4**d for row in legendre)
    z, den = transform(c, legendre), q*16**d
    table, h = projection_table(d)
    residual = [[0]*(d+1) for i in range(d+1)]
    for p, r, coeff in table:
        residual[p][r] = sum(v[p+r]*x for v, x in zip(z, coeff))
    residual[0][0] -= den*h
    for j, v in enumerate(power(d, b)):
        residual[0][j] += v*16**d*h
        residual[j][0] += v*16**d*h
    cheb = [[(1+(k > 0))*comb(2*j, j-k)*4**(d-j) if k <= j else 0
             for k in range(d+1)] for j in range(d+1)]
    total = sum(abs(v) for row in transform(residual, cheb) for v in row)
    err = F(total, den*h*16**d)
    assert err <= F(e, q)
    return z, den, err


def square(z):
    """Ordinary bivariate convolution of integer coefficients."""
    size = 2*len(z)-1
    out = [[0]*size for i in range(size)]
    terms = [(i, j, x) for i, row in enumerate(z) for j, x in enumerate(row) if x]
    for i, j, x in terms:
        for k, l, y in terms:
            out[i+k][j+l] += x*y
    assert sum(map(sum, out)) == sum(map(sum, z))**2
    return out


@lru_cache(None)
def primitives(d, n):
    """Integrals of the monomials t^(2i) on a rational partition of [0,1]."""
    h = n*n
    L = lcm(*range(1, 2*d+2, 2))
    edges = [h-j*j for j in range(n, -1, -1)]
    rows = []
    for i in range(d+1):
        factor = h**(2*d-2*i)*(L//(2*i+1))
        rows.append([(b**(2*i+1)-a**(2*i+1))*factor
                     for a, b in zip(edges, edges[1:])])
    return rows, L*h**(2*d+1)


def integrals(z, den, n):
    basis, common = primitives(len(z)-1, n)
    def integrate(m):
        out = []
        for col in zip(*m):
            acc = [0]*n
            for v, powers in zip(col, basis):
                if v:
                    acc = [a+v*b for a, b in zip(acc, powers)]
            out.append(acc)
        return out
    return integrate(integrate(z)), den*common**2


def norm(z, den, n, c, q):
    I, r = integrals(z, den, n)
    J, s = integrals(square(z), den**2, n)
    # Independent integral checks by Legendre orthogonality.
    assert F(sum(map(sum, I)), r) == F(c[0][0], q)
    assert F(sum(map(sum, J)), s) == sum(
        F(x*x, q*q*(4*i+1)*(4*j+1)) for i, row in enumerate(c)
        for j, x in enumerate(row))
    assert s % r == r % n**4 == 0
    Y, total = 10**20, 0
    for i in range(n):
        for j in range(n):
            area = (2*(n-i)-1)*(2*(n-j)-1)  # in units of n**(-4)
            u, v = I[i][j], J[i][j]
            a, b = area*(r//n**4), area*(s//n**4)
            assert v >= 0 and v*a*a >= u*u*b
            x, y = Y*u//a, Y*Y*v//b
            t = max(1, isqrt(max(0, isqrt(x*x+3*y)-x)))
            # The positive parameter t/10**10 may be chosen arbitrarily.
            # Round the rectangle average of the upper polynomial upwards.
            num = 9*Y**2*v + 6*t*t*Y*u*(s//r) + t**4*b
            assert num >= 0
            total += (-(-num//(16*t*b)))*area
    return F(total, n**4*10**30) + F(1, 10**9)


def check():
    def atan(x, terms):
        return sum(F((-1)**j, (2*j+1)*x**(2*j+1)) for j in range(terms))
    pi_upper = 16*atan(5, 9)-4*atan(239, 4)
    assert F(303963550, 10**9)*pi_upper**2 < 3
    for i, (d, q, b, c, A, n, e, lam) in enumerate(weights()):
        z, den, err = project(d, q, b, c, e)
        upper = norm(z, den, n, c, q)
        assert F(A, 100000)**3 * upper**2 <= 4*F(lam, q)**3
        print("weight", i, "projection error", err, "norm upper", upper, flush=True)


if __name__ == "__main__":
    check()
