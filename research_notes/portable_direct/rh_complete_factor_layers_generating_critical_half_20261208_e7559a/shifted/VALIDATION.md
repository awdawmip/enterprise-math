# Shifted cutoff: actual verification

2026-12-08. Same-team mathematical derivation and exact arithmetic; not an
independent Review or a formal-checker result.

1. Read both completed critical manuscripts before expanding the cutoff.
2. Recorded the three expected logarithmic window moments in TASK_RECORD.md
   before running the new exact integration slice. Independently evaluated
   polynomial monomial antiderivatives at 1/2,1,2; all three predictions
   matched exactly as polynomials in log2.
3. Proved compact-uniform parameter dependence in manuscript section2,
   including pointwise source bounds, shifted divisor shells, repeated
   factors and the uniformly bounded-variation central weight. No bounded
   xi(X) conclusion is inferred merely from fixed-xi convergence.
4. Ran certify_shifted_cutoff.py once after the initial moment slice. All
   six assertions passed. The script reads and checks the exact SHA256 of
   the arithmetic primitive certificate and uses only Fraction arithmetic.
5. The variance and energy coefficients were interval evaluated from those
   already certified primitive constants. Every resulting exact interval
   width is below 10^-43; display bounds round outward to40 decimal places.

No new G values, ordinary-prime queries, log series, pi series, zero data,
numerical quadrature or predecessor main execution was required. The actual
energy statement concerns the complete triprime source, not original G or
the whole retained source F. No explicit sufficient-X threshold is claimed.

Replay interface:

```
python -B certify_shifted_cutoff.py --primitives <newly-generated-arithmetic-certificate> --output <temporary-output>
```

Root can bind the same-run arithmetic output and compare the shifted output
with shifted_cutoff_certificate.json byte for byte. The root unified-replay
record, rather than this note, records whether that later execution occurred.
