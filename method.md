# How to check the result

**A Negative Hankel Coefficient for the Weighted Forest Polynomials** · v0.1.0 · 26 December 2026

## Reproduction

From the repository root, use Python 3 with assertions enabled. The recorded outputs used Python 3.12.16 and the standard library.

```sh
python3 check.py
python3 corner.py
```

1. [First program](check.py) · [Recorded output](check-output.txt)

   Use the closed factorial formula and the six signed determinant terms to compute coefficients in two shifted minors. The selected coefficients are −4 and −30.
2. [Additional program](corner.py) · [Recorded output](additional-output.txt)

   Use the row recurrence and cofactor expansion to check the same coefficients and all 100 order-three minors of the leading 5 × 5 Hankel matrix. Symmetric positions count separately.

## Limits

The calculation is specialized to particular parameter values. The infinite family follows from the cofactor identity, and the precise scope of Gilmore’s own finite check is unknown. See the [derivation](derivation.md) for the definitions, proof and references.

## Provenance

The initial search record identifies GPT-6. Later work used Codex and Claude, including a Claude Opus review. AI agents developed the constructions, arguments and verification code. The later checks were performed with the proposed result visible. Independent human review is pending. Mathematical priority remains open. The two programs test different aspects of the result. Neither is a blind replication.
