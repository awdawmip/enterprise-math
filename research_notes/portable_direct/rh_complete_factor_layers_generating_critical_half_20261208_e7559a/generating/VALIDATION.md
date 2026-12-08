# Author validation and replay scope

Date: 2026-12-08. Branch author /root/layer_generating.

The first execution was the new slice recorded beforehand in TASK_RECORD.md.
The incomplete-beta binomial series and the centered Stieltjes series agree
with the three prescribed elementary values within rigorous intervals.
The first --probe-only run passed. A full run then passed the tail bounds;
after improving only the decimal display precision for the very small
64-layer bound, the full artifact was regenerated. No old certificate,
prime prefix, zero list, or G observation was executed.

The generating function identity is a written proof. The Python program
does not claim to prove Laplace uniqueness, complex analytic continuation,
the prime asymptotic, or RH. It checks the finite arithmetic used by the
stated analytic error bounds.

## Exact arithmetic routes

- fractions.Fraction carries every asserted arithmetic inequality.
- The Machin formula uses 96 terms of each alternating arctangent series,
  with an explicit first-omitted-term bound. Its angle identity follows by
  tangent addition, with \(4\arctan(1/5)-\arctan(1/239)\in(0,\pi/2)\).
- An integer square-root bracket encloses \(\sqrt2\).
- The two incomplete-beta slices use 128 binomial terms. Absolute
  coefficient bounds by 1 give geometric tail bounds at \(r=1/2\).
- The Stieltjes slice expands \(1/(1+a)\) around \(3/2\). Its centered
  expansion parameter has absolute value at most \(1/3\); 72 terms and
  exact beta moments \(\mathrm{Cat}_k/(2\,4^k)\) give the retained tail.
- The \(\log2\) enclosure uses 96 terms of
  \(2\sum_{n\ge0}(1/3)^{2n+1}/(2n+1)\).
- The coefficient tails use the proved Cauchy bound, \(\pi>3\),
  \(\pi<22/7\), \(\log2<7/10\), and \(e<68/25\). The latter follows from
  the factorial sum through \(1/8!\) and a geometric bound for its tail.

The outputs retain rational endpoints. Decimal strings are directed
displays only. There are no floating-point assertions.

## Replay

    python -B generating/certify_generating.py --output-dir /absolute/new/output

Run from the Round22 package root, or provide the absolute script path.
The command recreates minimal_probe.json and generating_certificate.json.
Both are deterministic and are intended to be byte-compared by root's
new-branch replay entry. Python's standard library is the only runtime input.

## Mathematical author checks

Root read the full proof and script and reported that the Laplace
normalization, partial fractions, two-half-plane continuation and Cauchy
tail bound check. Root requested presentation repairs and an explicit
actual-family qualification; these were incorporated. Root records its
own author-check artifact separately.

The triprime author independently derived the third coefficient by
simplex geometry. This matches the coefficient extracted from the
generating function. These checks are within one author team with shared
inputs, not an independent Review.

## Limitations that remain visible

The entire generating function resums the limiting fixed-\(j\) coefficients.
The actual arithmetic theorem still fixes \(j\) before letting \(X\) grow.
The tail transfer in the paper is conditional for generic \(r\) on a matching
total-source estimate; that estimate is already paid for the actual
\(r=2/3\) family. Neither a growing-\(j\) uniform error nor an RH-level
joint energy bound is asserted.
