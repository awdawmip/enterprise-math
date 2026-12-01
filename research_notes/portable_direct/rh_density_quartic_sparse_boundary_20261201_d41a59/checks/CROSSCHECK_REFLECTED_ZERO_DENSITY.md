# Author crosscheck: reflected zero-density tail and real-parameter positivity

Date: 2026-12-01.
Contributor: source_recovery subagent, author collaboration under the root directed-research session.
Status: analytic derivation, published constants and exact-arithmetic implementation checked; all three author cases replayed successfully. This is author collaboration, not an independent Review or a formal Result registration.

## Scope and inherited mathematics
Read R12 finite_height/FINITE_HEIGHT_SIGN_TRANSFER.md, continuous_sign/CONTINUOUS_SIGN_AND_SQUARE_BRIDGE.md and the corresponding fixed input/certificate. Reused the project's P000 / Heartbeat X6 / joint-observer / residual-fidelity rules. This remains the retained full-integer-road scalar readout on the fixed native axis; no claim of complete native-state compression is made.

The unchanged kernel is
\[
G(x)=\sum_n\Omega_x(n)-\sum_p\Omega_x(p)\log p.
\]
The exact decomposition \(G=T-K+Q\), \(|K|\le2\), nonnegative higher prime-power terms and favorable trivial-zero tail are inherited without modification. R12 gives the low-zero bound
\[
T_{\rm low}(x)\ge-\sqrt{x}(C_T+4\sqrt2\,R_H),
\quad R_H=\sum_{|\gamma|>H}\gamma^{-2}<3\cdot10^{-12},
\quad H=3\cdot10^{12}.
\]
Its normalized reserve satisfies
\(\delta_*=6\sqrt2-8-C_T>
0.21997921744308347363772603210364505\).

## 1. Multiplicities, reflection and the factor eight
All zero sums include multiplicity exactly once. Put \(u(\rho)=\max(\beta,1-\beta)\) and let \(\mu\) be the measure assigning weight \(\gamma^{-2}\) to every zero with \(|\gamma|>H\), pushed forward to \(u\in[1/2,1]\). Then \(\mu([1/2,1])=R_H\).

For \(\sigma\ge1/2\), reflection \(1-\bar\rho\) doubles the positive-height strictly right-half-plane count, and conjugation doubles again:
\[
\mu((\sigma,1])
=4\sum_{\gamma>H,\,\beta>\sigma}\gamma^{-2}.
\]
There is no extra multiplicity factor after this equation. Finite-height RH gives no off-line zero with \(0<\gamma\le H\). Stieltjes partial summation therefore gives
\[
\mu((\sigma,1])
\le8\int_H^\infty N(\sigma,t)t^{-3}\,dt.
\]
With the 2025 definition using \(\beta\ge\sigma\), its count upper-bounds the required strict count. Its \(0<\gamma\le t\) convention causes no issue at the measure integral. The zero lower boundary term belongs to the strict count \(N_>(\sigma,H)=0\), including \(\sigma=1/2\); the inclusive external count at \(\sigma=1/2\) need not vanish and is used only to bound the integrand. For \(\sigma>1/2\) the inclusive count vanishes at H as well. The terminal term vanishes for each density exponent used, since \(a<2\).

## 2. Symmetric majorant and all-real-x monotonicity
Define
\[
F_x(s)=(4x)^s+3(2x)^s+2x^s,\qquad
q_x(s)=\frac{F_x(s)+F_x(1-s)}{2\sqrt{x}}.
\]
The triangle bound on the original numerator followed by exact reflection symmetry gives
\[
|T_{\rm high}(x)|/\sqrt{x}\le\int q_x(u)\,d\mu(u).
\]
The factor \(1/2\) is required here because \(\mu\) already includes both reflected zeros. Equivalently,
\[
q_x(s)=2\cosh((s-\tfrac12)\log(4x))
+3\sqrt2\cosh((s-\tfrac12)\log(2x))
+2\cosh((s-\tfrac12)\log x).
\]
Thus \(q_x(s)\) is nondecreasing in \(s\ge1/2\) for every real \(x\ge1\). For \(1/2\le a<b\), the difference \(q_x(b)-q_x(a)\) is nondecreasing in real \(x\ge1\): its derivative with respect to \(\log x\) is a positive linear combination of
\[
v_b\sinh(v_b L)-v_a\sinh(v_a L),\quad
v_a=a-\tfrac12,\ v_b=b-\tfrac12,\ L\ge0,
\]
and \(v\mapsto v\sinh(vL)\) is nondecreasing for \(v\ge0\).

Consequently the finite staircase bound
\[
E(x)=q_x(s_0)R+
\sum_i\bigl(q_x(s_{i+1})-q_x(s_i)\bigr)M_i
\]
with \(M_i\ge\mu((s_i,1])\), \(R\ge R_H\), bounds the full tail at every real \(x\), and \(E(x)\le E(B)\) on \(1\le x\le B\). Zeros exactly on a layer boundary are covered by the preceding layer; use of strict tail \((s_i,1]\) is consistent. This is a continuum proof, not an interpolation from finitely many x samples.

## 3. Explicit density integration
If \(N(\sigma,t)\le A t^a(\log t)^b+B(\log t)^2\) for all \(t\ge H\), and \(28<\log H<29\), then setting \(t=He^v\) gives
\[
\log(He^v)\le29e^{v/28}.
\]
Hence, for \(2-a-b/28>0\),
\[
\mu((\sigma,1])
\le
\frac8{H^2}
\left[
\frac{A H^a29^b}{2-a-b/28}
+
\frac{B29^2}{2-2/28}
\right]=U_\sigma.
\]
Taking \(M_i=\min(R,U_{s_i})\) is valid. At a boundary shared by two published parameter rows, one may take the minimum of the two complete \(U\) values. Combining the smaller A from one row with the smaller B from a different row is not justified merely by the two bounds.

## 4. Primary sources checked
1. Kadiri, Lumley and Ng, *Explicit zero density for the Riemann zeta function*, author PDF, 2018, equations (4.71) and Table 1. URL:
https://www.cs.uleth.ca/~kadiri/articles/Explicit-zero-density-for-the-Riemann-zeta-function-JMAA-May2018.pdf

This counts positive-height zeros with \(\beta>\sigma\). For k=1 the logarithmic exponent is \(5-2\sigma\). Each fixed sigma row can be used as stated. The displayed theorem's \(\delta\ge1\) differs from Lemma 4.14's \(\delta>0\) and the table's approximately 0.303 parameters; direct use of the published (4.71)/Table 1 numerical bound avoids silently modifying parameters.

2. Chourasiya and Simonič, *An explicit form of Ingham's zero density estimate*, arXiv:2507.15184v2, 30 September 2025, equation (119), Table 4, PDF page 31. URL:
https://arxiv.org/pdf/2507.15184v2

The opening definition explicitly counts multiplicities, \(\beta\ge\sigma\), \(0<\gamma\le T\). Equation (119) is stated for all \(T\ge3\cdot10^{12}\), with each closed sigma interval in Table 4. It gives
\[
a=\tfrac83(1-\sigma),\qquad b=2(3-2\sigma)=6-4\sigma.
\]
The 2018 logarithmic exponent must not be carried over. The actual new inequality, its threshold, the interval endpoints and A,B data were read from the primary text. No new assumption of infinite-height RH is involved.

## 5. Independent numerical comparison of the constant formula
A separate 70-decimal mpmath computation, not importing the author's forthcoming implementation, used:
- H=3e12, R=3e-12;
- the conservative 28/29 logarithm bounds above;
- Table 4's published decimal A,B values;
- sigma=i/160, i=100,...,160;
- at overlapping endpoints, the minimum of complete cap formulas.

It obtained:
\[
E(10^{33})=
0.13683629221644081098749790719271326172375077951121\ldots
\]
and, after the inherited square/low-zero/background payments,
\[
\delta_{\rm lower}-E(10^{33})
-\frac{283}{128000}
-\frac1{5\,000\,000}
-\frac{849}{50\,000\,000\,000\,000}
=
0.080931787709662662650228124910931788276249220488793\ldots.
\]
At \(10^{34}\), the same formula gives \(E=0.3092460415\ldots\), so this particular bound no longer supplies the target reserve.

These decimal comparisons are a debugging crosscheck only. The final finite theorem must use the author's exact outward arithmetic certificate or another proved bound. No prime sieve, zero enumeration, or old certificate generator was rerun.

## 6. Splicing the real intervals
On all \(10^{14}\le x\le B\), the inherited Dusart estimate gives \(\epsilon\le1/1280\) and \(2/\sqrt{x}\le2\cdot10^{-7}\). Thus a single certified upper bound \(E(B)\) suffices for this entire interval. It overlaps the already certified original-kernel interval \([1,3\cdot10^{19}]\); the union contains every real x in \([1,B]\) with no gap.

## 7. Combined 2025 bounds and the certified 10^34 endpoint

The same primary paper's Corollary 1, equation (3), Table 1 (printed page 2) supplies a second complete bound:
\[
N(\sigma,T)\le A T^{3(1-\sigma)/(2-\sigma)}
(\log T)^{(7-5\sigma)/(2-\sigma)}
+B\log^2T+C\log T,
\qquad T\ge3\cdot10^{12}.
\]
Here A,B,C are the paper's B1,B2,B3. All 16 table rows, including their closed interval endpoints, were checked directly against the paper. The additional integrated term is
\[
\frac8{H^2}\frac{C\cdot29}{2-1/28}.
\]
It is positive and is included in the implementation. The two leading exponents are used exactly as rational functions of sigma; they are not replaced by the equation (119) exponents.

The combined case uses sigma=i/320, i=160,...,320. At each threshold it takes the minimum of R and every applicable *complete* cap from equation (119) or Corollary 1. This operation is valid because each cap bounds the same strict-tail mass; it does not combine coefficients from different theorems. At sigma=1/2 the actual selected cap is R.

The exact outward certificate gives
\[
E(10^{34})<0.17794657151599314528935950004256687,
\]
and on the full analytic interval \([10^{14},10^{34}]\),
\[
G(x)/\sqrt{x}>
0.03982150841011032834836653206107818>1/50.
\]
Together with the inherited interval, this proves the author's finite claim for every real x in \([1,10^{34}]\), with the original kernel and integer background retained. The larger margin 0.0809317... belongs to the separate 10^33 case; it is not claimed up to 10^34.

## 8. Implementation inspection and exact replay

Read the complete author program `certify_density_layers.py`, the complete source input `density_inputs.json`, the three-case certificate, and the proof manuscript. Checked:

- `root_floor` starts above the positive root, and its returned integer is certified by the exact pair of power inequalities. `power_interval` consequently gives a proved enclosure for each nonnegative rational power.
- Every term in q is bounded before dividing by the positive sqrt(x) interval. A layer difference is bounded as upper(q_right) minus lower(q_left), which has the required direction.
- Positive power products in each density cap are rounded upward. All denominator signs are checked. The extra C log T term is paid separately.
- The exponential Taylor tail is geometric with ratio bounded by value/(degree+2). The exact comparisons certify both log-height bounds and log(10^7)>16.
- The pinned predecessor certificate hash is checked, together with its PASS status, original ratio-2 kernel, original interval and 1/50 target. The predecessor generator is not run.
- The square payment 283/128000, low-spectrum payment 849/50000000000000, background payment 1/5000000 and inherited lower reserve are subtracted as exact fractions.
- The new interval begins at 10^14 and overlaps the predecessor's endpoint 3e19. The certificate does not infer a continuous interval from samples.

Actual replay command (output only in this contributor's permitted directory):

```bash
python /workspace/scratch/d41a59020e88/negative_budget/certify_density_layers.py \
  --prior-height-certificate /workspace/scratch/5c218abfdf6b/research_round12/finite_height/finite_height_certificate.json \
  --output /workspace/scratch/d41a59020e88/source_recovery/density_certificate_replay.json
```

The replay returned PASS in all three cases. Its JSON equals the author's certificate byte for byte, including hashes, exact fractions and the complete layer ledger.

| Case | Final real interval | Certified high-tail upper bound | Certified normalized lower bound on the analytic subinterval |
|---|---|---|---|
| KLN2018 | [1,10^29] | 0.16670612121356016788398980581238941 | 0.05106195871254330575373622629125564 |
| CS2025v2 equation (119) | [1,10^33] | 0.13683629221644081098749790719271327 | 0.08093178770966266265022812491093178 |
| CS2025combined | [1,10^34] | 0.17794657151599314528935950004256687 | 0.03982150841011032834836653206107818 |

Reviewed program SHA-256:
`628432bd3fe9531cffeefe1374d7a25ee3e06ea380310b830f9c64c6118303d8`.

Reviewed input SHA-256:
`5dc47840b4a54e81499b1739278130e7e8f2563cadd8427ce7fe0e6f60c9d90b`.

Author certificate and replay SHA-256:
`85c15944aa0f9df1bea39e657191c16279e0ab3139200faa7de375e79dac0432`.

No unresolved mathematical or implementation defect was found in the three certified cases. Two manuscript clarifications were sent to the author: write T=Z+J with the favorable trivial-zero term present, and give nonnegative k explicitly when stating complete dyadic-window coverage. A further boundary clarification distinguishes strict N_>(1/2,H)=0 from the inclusive external count. All three clarifications were confirmed in the final 10^34 manuscript. The final complete dyadic windows are 0<=k<=111; window 112 is partial. The certified arithmetic did not change.

The external density theorems and finite-height RH computation remain cited mathematical inputs. This replay verifies the present constant arithmetic and its implementation, not those external proofs. No infinite-height RH result or unbounded subpolynomial negative-budget theorem follows from the finite interval.


Final proof manuscript SHA-256: `3ba3dfc420d88cc01ce6abc3d7b84684101897b9a7a736ce7e719210da209f91`.

## 9. Final precondition-only revision

After the complete replay above, the author added two explicit precondition assertions: H equals 3*10^12, and each selected density source has height_threshold <= H. Direct inspection confirmed these assertions. Removing exactly those added assertion lines reproduces the reviewed program SHA-256 628432bd3fe9531cffeefe1374d7a25ee3e06ea380310b830f9c64c6118303d8; no arithmetic code changed.

Final program SHA-256: `98f227ac49f9364fce043787f75a90175fbc8063c82a063bfd9789321affb12a`.

Final author certificate SHA-256: `15e68fe0bf7a2bd126f6a587086240c296c7629969382c4b0e271af66556e683`.

The final certificate was directly compared with this contributor's complete replay JSON. Every field is identical except the top-level `program_sha256` value. In particular, all three complete `cases` objects, exact fractions, selected source rows, totals, margins, input hash and cost ledger are identical. The final precondition-only version was not separately replayed by this contributor; its unchanged arithmetic result is supported by this exact comparison and the previously completed replay.
