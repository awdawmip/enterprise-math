# Fixed-origin road energy: exact odd half-grid Gram, anchor compensation, and signed interval compression

Date: 2026-12-02 Asia/Shanghai. Author: EM-DIRECT-780BBE, existing Activity RA-0ABD84561C86E53067DB0322. Independent portable research (not a formal Task/CLAIM/Result or independent review). Mother: OBJ-RH-METHOD-HARVEST-20261121; allocated from RS-RH-METHOD-TRANSFER-20261121, publication TP2-677F61D1BCF81D4E4FE3. 
Status: AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUXILIARY_CHECK / NOT_REVIEWED. Classical real Fourier analysis as an auxiliary observer of the full positive integer road; no native X6 transfer or native BRC arithmetic is claimed.

## 0. Inputs and provenance

Frozen taskbook: 1b1d7fea70b1e16dea96de13be770ced1c17185a:research_tasks/RS-RH-METHOD-TRANSFER-20261121.md (blob 187b3cbef3f792de4028628b3b0d2a3c153c2171).
Predecessor EM-DIRECT-B5750A: c3acb4d86c52f432a2697d8e035e4078ef2a4dab:research_notes/portable_direct/rh_method_harvest_20261121_b5750a/README.md (blob 2d6bd12919cdb759f3f835dc85c9921e6b9d42a3). Its exact source was retrieved; the old formal continuation had a manifest omission, and old freeze rh-method-transfer-20261121-0930-freeze-github-v1 ended FAILED / NATIVE_GLOBAL_AUDIT_INPUT_BUDGET_EXCEEDED. Neither was reissued, and this work does not claim to repair the old protected Result. Retain predecessor contribution.

Frozen road source: 9fc068244e4f1117f1e75df5eb0285c6697d21d7:
- research_notes/COMPOSITE_ROAD_RH_RAMANUJAN_PHASE_COHERENCE_20260906.md (blob 837b730839bca08bf0138db2e8ad7df226abb6fd), especially sections 4–7, including open anchored Gram.
- research_notes/COMPOSITE_ROAD_RH_DISCRETE_L2_NONCOMMUTATION_20260906.md (blob 2c682f0d2f5c7a1bc161ce6bd33f59fa825efc17).
- research_notes/COMPOSITE_ROAD_RH_RESEARCHER_HANDOFF_20260909.md (blob 2b051ccc9e63ededcc1633d94a9114f6d9e65037).
- research_notes/COMPOSITE_ROAD_RH_PURE_POSITIVE_ENERGY_20260906.md.
- definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json (blob 3923890d77a02d84b772f789e6912dd14f220d14).

The task asks for useful transfer of phase-preserving methods and lifting-cost analysis. We take the predecessor's phase-label lesson and close an auxiliary symmetric half-grid kernel exactly. We use neither a claimed external RH proof nor any new zero estimate. The inherited corrected road/RH criterion retains its original status. Current global entry snapshot 254b7be86e81924471d0b983ccd9d19ea1e88e11; P000 and ACTIVE worldview were read, and no frozen scientific input was repinned. All integer road labels remain retained; no prime-only deletion.

## 1. Exact finite signed transform, INCLUDING the fixed-origin channel

Take any finite real cosine family, after grouping repeated frequencies,
\[
u(n)=\sum_{0<x\le1/2} A_x\cos(2\pi nx).
\]
Let \(d\) be an arbitrary real anchor constant (for the road, \(d=1+c_a/2\)), and \(B_N=\sum_{n=1}^N u(n)-d\) for \(N\ge0\). Set
\[
 b_x=\frac{A_x}{2\sin(\pi x)},\quad C=d+\frac12\sum_x A_x,\quad
 f(t)=\sum_x b_x1_{0<t\le x},\quad
 w(t)=\frac{2}{\pi}\log\cot\frac{\pi t}{2},\quad 0<t<1/2.
\]
The sine sum identity gives \(\sum_{n=1}^N\cos(2\pi nx)+1/2=\sin((2N+1)\pi x)/(2\sin\pi x)\). Hence
\[
B_N=\sum_x b_x\sin((2N+1)\pi x)-C.
\]
The odd cosine functions \(e_N(t)=\cos((2N+1)\pi t)\), \(N\ge0\), form an orthogonal complete system on \((0,1/2)\), each of squared norm \(1/4\). Completeness follows by even reflection at 0 and odd reflection at \(1/2\), or the mixed Neumann–Dirichlet interval basis. The logarithm lies in \(L^2\) (near 0 it is logarithmic), with
\[
 w(t)=\frac4\pi\sum_{k\ge1,\ k\ {\rm odd}}\frac{\cos(k\pi t)}{k}
\]
in \(L^2\). This follows from the radial power series for \(\log(1+z)-\log(1-z)\), taking the real part and the \(L^2\) limit (square summability of coefficients; pointwise Abel limit). Thus \(\int w e_N=1/(\pi(2N+1))\). Also \(\int f e_N=\sum_x b_x\sin((2N+1)\pi x)/(\pi(2N+1))\). Consequently,
\[
 \frac{B_N}{N+1/2}=2\pi\langle f-Cw,e_N\rangle .
\]
Let \(P_{\ge1}\) denote orthogonal projection deleting only \(e_0\). Parseval gives the exact identity
\[
\boxed{\sum_{N\ge1}\frac{B_N^2}{(N+1/2)^2}
=\pi^2\|P_{\ge1}(f-Cw)\|_2^2
=\pi^2\|f-Cw\|_2^2-4d^2.}
\]
Indeed \(B_0=-d\), and the \(e_0\) component of \(f-Cw\) is \(-4d e_0/\pi\). The omitted term is not negligible as \(a\downarrow0\); it is an artificial zero-horizon channel, not a road-energy contribution. This is an exact change to a comparable observer weight: for \(N\ge1\), \((4/9)N^{-2}\le(N+1/2)^{-2}\le N^{-2}\), so it preserves the O(a) criterion with absolute constants.

The unrenormalized sine Gram is particularly simple:
\[
\sum_{N\ge0}\frac{\sin((2N+1)\pi x)\sin((2N+1)\pi y)}{(N+1/2)^2}
=\pi^2\min(x,y).
\]
This follows by the same Parseval applied to \(1_{(0,x]}\) and \(1_{(0,y]}\); endpoints \(x,y=1/2\) included. In particular \(\int f^2=\sum_{x,y}b_x b_y\min(x,y)\). The exact original finite energy needs \(Cw\) and projection as above: the min kernel alone is NOT the complete original fixed-origin observer. This differs from translation-averaged diagonal power: signs and near-frequency interference are retained. No assumption of frequency independence.

## 2. Scope-typed signed interval compression and sharp error cost

Partition \([0,1/2]\) into adjacent intervals, retaining boundary atoms exactly or assigning them once. For an interior atom \(x\) of signed mass \(b_x\) in \(I=[l,r]\) of width \(\Delta>0\), replace it by endpoint masses \(b_x(r-x)/\Delta\) at \(l\), \(b_x(x-l)/\Delta\) at \(r\). This preserves signed mass and first moment in every cell. Let \(f_c\) be the cumulative step function of the replacement, keeping original \(C\) separately (not recomputing it from the replacement). On each cell the replacement is the average of \(f\), since its other-cell contributions are constant and the cell's integrated contribution is \(\sum b_x(x-l)\). Thus \(f_c\) is the orthogonal cell-mean projection and
\[
 \|f\|_2^2=\|f_c\|_2^2+\|f-f_c\|_2^2,\quad
 \|f-f_c\|_2^2\le\frac14\sum_I\Delta_I V_I^2,
\]
where \(V_I=\sum_{x\in{\rm int}(I)}|b_x|\). Proof of the inequality: values on a cell have range at most \(V_I\), and the variance around their mean is at most one quarter the squared range, by comparison with its midpoint. Equality is realized by a single midpoint jump. Boundary mass at zero is an auxiliary endpoint with zero cumulative interval contribution, not a cosine mode of zero frequency.

Define approximate observer via the Fourier coefficients of \(f_c-Cw\), keeping the original scalar \(C\) explicitly. Its error in the weighted \(N\ge1\) sequence norm is at most
\[
\boxed{\pi\|P_{\ge1}(f-f_c)\|_2\le
\frac{\pi}{2}\left(\sum_I\Delta_I V_I^2\right)^{1/2}.}
\]
In particular the square roots of true and approximate finite-family energies differ by at most this bound. The bound holds uniformly over the ENTIRE integer horizon, not just a sample. The orthogonal energy splitting applies to \(f\), not generally to \(f-Cw\). For the latter use the norm error above, or compute the retained log cross term explicitly. The new observer is an approximation with a proved error cost, not an exact quotient for arbitrary future operations. Retain original frequencies, signs and provenance for refinement. The finite min Gram can be evaluated by sorting endpoints and summing cumulative signed weights squared times consecutive gaps: O(M log M) comparisons and O(M) arithmetic for M already generated atoms; this excludes generation, sine coefficient evaluation, precision costs and the log term. No end-to-end speedup claim.

## 3. Unbounded phase loss witness

For the auxiliary unrenormalized sine Gram take \(x=1/3,\ y=(m+1)/(3m)\) with integer \(m\ge2\). Let the two signed b masses be \((1,1)\) or \((1,-1)\). Their diagonal masses and individual mode powers are identical; their full Gram energies divided by \(\pi^2\) are \(y+3x\) and \(y-x\). Therefore their exact ratio is \(4m+1\), unbounded. This refutes any universally bounded multiplicative comparison of this observer by diagonal powers alone across arbitrary signed finite frequency families. It is not an arithmetic counterexample to RH; the two toy families need not satisfy the actual Euler coefficient restrictions or the full anchor channel.

## 4. Actual full-road interface, no illicit infinite cutoff passage

For fixed \(a>0\), let \(u_{a,Q}(n)=c_a\sum_{2\le q\le Q,\ q\ {\rm squarefree}}\beta_a(q)c_q(n)\), with \(\beta_a(q)=\mu(q)/\prod_{p\mid q}(p^{1+a}-1)\) and \(c_a=1/\zeta(1+a)\), as in frozen source. Pair the reduced residues \(r/q\) and \(1-r/q\), setting \(A_x=2c_a\beta_a(q)\) for \(x<1/2\) and \(A_{1/2}=c_a\beta_a(2)\) when present. Keep all squarefree denominators (including composite). Let \(F_{a,Q}=f_{a,Q}-C_{a,Q}w\), with \(d=1+c_a/2\). At every fixed positive \(n\), the frozen Ramanujan series is absolutely convergent. Hence each fixed \(N\) has \(B_{a,N}^{(Q)}\to B_{a,N}=S_a(N)-1-c_a(N+1/2)\). 

For \(P_{1:H}\) projection onto \(e_1,\ldots,e_H\), this proves the exact extended-real identity
\[
 E_a^*=\sum_{N\ge1}\frac{B_{a,N}^2}{(N+1/2)^2}
 =\pi^2\sup_{H\ge1}\lim_{Q\to\infty}\|P_{1:H}F_{a,Q}\|_2^2 .
\]
Fatou also gives \(E_a^*\le\pi^2\liminf_{Q\to\infty}\|P_{\ge1}F_{a,Q}\|_2^2\). Thus a bound on this liminf uniform as \(a\downarrow0\) of O(a) is sufficient for the inherited RH-equivalent road criterion. Conversely the criterion bounds the finite-horizon projection limit, not necessarily the full frequency-cutoff norm. Do NOT interchange sup and limit without a separate uniformity proof. In particular \(\sum A_x\) at cutoff is retained in \(C_{a,Q}\); no isolated limiting value at \(n=0\), no assumed strong L2 convergence and no unproved cancellation of this constant. The exact projection removes only the zero-horizon observer, not arithmetic directions or the anchor.

Concrete sufficient program: find partitions of rational-frequency atoms with compensated coarse transform satisfying \(\|P_{\ge1}(f_c-Cw)\|_2=O(\sqrt a)\) and \(\sum_I\Delta_I V_I^2=O(a)\) along an unbounded cutoff subsequence (uniform constants). The triangle inequality and Fatou then imply \(E_a^*=O(a)\). This program is OPEN; its estimates are not asserted. The present result reduces full symmetric anchored mode interaction to signed cumulative mass plus one analytic log channel and supplies an exact all-horizon cost for bounded interval compression. It does not close the escaping horizon, establish an RH proof, or provide a classical/native transfer.

## 5. Actual verification and next frontier

Exact V8 BigInt check executed; source at 1aff7482e9ce519943005f6e829c0169dfb6fd36:research_notes/portable_direct/2026-12-02_r6_rh_halfgrid_gram_check.js (blob 0a3894a99ecffa836dfeac532061a83a2948e054). 625 signed vectors in {-2,-1,0,1,2}^4 on rational grid {1,2,4,5}/12; 1,250 Gram and 1,250 cell-mean checks, 625 Pythagoras and 625 variance checks, plus sharp midpoint witness and 10,000 phase ratios m=2,...,10001, all exact PASS. Checker covers rational scaled min kernel, replacement and counterexample, not trig/log, whose identities are proved analytically above. No independent review yet.

Next when mother is allocated again: exploit the actual signed Farey/Ramanujan coefficient grouping in \(F_{a,Q}\) to bound its projected compensated cumulative step norm; test interval sign cancellations and cell variation cost as both a and Q move, maintaining the complete cutoff labels. First determine whether the crude variation term has any useful uniform bound or needs a signed local residual estimate. Separate the anchor cancellation and escaping-horizon limit; do not repeat finite Gram proofs. The original formal task freeze debt remains separate.
