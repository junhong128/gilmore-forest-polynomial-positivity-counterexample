"""Exact coefficients in two consecutive shifted Hankel minors."""
from itertools import permutations, product
from math import comb, factorial
from collections import Counter


def entry(n):
    # y has exponent n-k and is forced by total degree, so store only x and u.
    for k in range(1, n + 1):
        b = factorial(2*n-k-1) // (2**(n-k)*factorial(n-k)*factorial(k-1))
        d = k*(k-1)//2
        for i in range(d+1):
            yield k, i, b*comb(d, i)


def minor(c):
    result = Counter()
    for a, b, d in permutations(range(3)):
        sign = (-1)**((a > b) + (a > d) + (b > d))
        for (i, u, r), (j, v, s), (k, w, t) in product(
                entry(c+a), entry(c+1+b), entry(c+2+d)):
            result[i+j+k, u+v+w] += sign*r*s*t
    return result


first = minor(1)
coeffs = [first[6, i] for i in range(7)]
assert coeffs == [2, 42, 102, 70, -12, -24, -4]
assert all(v >= 0 for (k, i), v in first.items() if i == 0)
print("First shift, x^6 y^3, ascending powers of u:", coeffs)
second = minor(2)
assert second[7, 10] == -30
print("Second shift, x^7 y^5 u^10:", second[7, 10])
