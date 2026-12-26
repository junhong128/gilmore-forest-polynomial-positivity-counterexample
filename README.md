# A Negative Hankel Coefficient for the Weighted Forest Polynomials

**JunHong Ong** · [GitHub](https://github.com/junhong128)

**v0.1.0 · Preliminary mathematical note · 26 December 2026**

A three-by-three Hankel minor has coefficient **−4** at x⁶ y³ (γ′)⁶. The same mechanism produces an infinite family of negative coefficients even after discarding any finite prefix.

This concerns [Gilmore, Conjecture 6.9](https://doi.org/10.37236/10465), numbered [6.7 in the preprint](https://arxiv.org/pdf/2106.00656v2#page=50). In the stated specialization, 24 of the 100 order-three minors of the leading 5 × 5 Hankel matrix have a negative coefficient. The calculation does not determine the signs of the minors at positive numerical inputs.

[Read the argument](derivation.md) · [Methods and scope](method.md)

## Reproduce the checks

Run both programs from this directory with assertions enabled. Both use only the Python standard library and were tested with Python 3.12.16.

| Command | What it checks | Saved output |
|---|---|---|
| `python3 check.py` | Use the closed factorial formula and the six signed determinant terms to compute coefficients in two shifted minors | [First check](check-output.txt) |
| `python3 corner.py` | Use the row recurrence and cofactor expansion to check the same coefficients and all 100 order-three minors of the leading 5 × 5 Hankel matrix | [Additional check](additional-output.txt) |

## Review status

AI agents developed the constructions, arguments and verification code. The later checks were performed with the proposed result visible. Independent human review is pending. Mathematical priority remains open.
