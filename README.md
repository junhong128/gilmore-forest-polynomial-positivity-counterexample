# A Negative Hankel Coefficient for the Weighted Forest Polynomials

**JunHong Ong** · Preliminary mathematical note · [GitHub](https://github.com/junhong128)

A three-by-three Hankel minor has coefficient **−4** at x⁶ y³ (γ′)⁶. The same mechanism produces an infinite family of negative coefficients even after discarding any finite prefix.

This concerns coefficientwise positivity in [Gilmore, Conjecture 6.9](https://doi.org/10.37236/10465), numbered [6.7 in the preprint](https://arxiv.org/pdf/2106.00656v2#page=50). It leaves open whether these minors can be negative at positive numerical inputs.

[Read the argument](derivation.md) · [Verification program](check.py) · [Recorded output](check-output.txt)

## Reproduce the calculation

Run `python3 check.py` with assertions enabled from this directory. The program uses the Python standard library. The check expands the specialized polynomials and tests a second shifted minor. The infinite family is derived in the note.

## Review status

AI agents developed the constructions, arguments and verification code. Follow-up checks had access to prior work on these examples. These preliminary results await independent human review. Mathematical priority is open.
