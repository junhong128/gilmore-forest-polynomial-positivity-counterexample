"""Rebuild rows by recurrence. Inspect every order-three minor of H[0:5,0:5]."""
from itertools import combinations
from collections import Counter
from math import comb


def rows():
    # B(n,k) = B(n-1,k-1) + (2n-k-2) B(n-1,k) for n >= 2.
    yield {(0, 0): 1}
    row = {1: 1}
    for n in range(1, 9):
        if n > 1:
            row = {k: row.get(k-1, 0) + (2*n-k-2)*row.get(k, 0)
                   for k in range(1, n+1)}
        if n == 5:
            assert list(row.values()) == [105, 105, 45, 10, 1]
        # The y exponent is n minus the x exponent in each entry.
        yield {(k, u): b*comb(k*(k-1)//2, u) for k,b in row.items()
               for u in range(k*(k-1)//2+1)}


def product(p, q):
    out = Counter()
    for (i, j), a in p.items():
        for (k, l), b in q.items():
            out[i+k, j+l] += a*b
    return out


def det(r, c):
    # Recursive Laplace expansion, including the constant P_0.
    if len(r) == 1:
        return polynomials[r[0]+c[0]]
    out = Counter()
    for i, j in enumerate(c):
        term = product(polynomials[r[0]+j], det(r[1:], c[:i]+c[i+1:]))
        if i % 2:
            out.subtract(term)
        else:
            out.update(term)
    return out


polynomials = list(rows())
triples = list(combinations(range(5), 3))
bad = []
for r in triples:
    for c in triples:
        minor = det(r, c)
        if min(minor.values()) < 0:
            bad.append((r, c))
        if r == (0, 1, 2) and c == (1, 2, 3):
            assert minor[6, 6] == -4
        if r == c == (1, 2, 3):
            assert minor[7, 10] == -30
assert ((0, 1, 2), (0, 1, 2)) not in bad
print("Leading 5 by 5 Hankel matrix, order-three minors with a negative coefficient:",
      len(bad), "of", len(triples)**2)
assert len(bad) == 24
