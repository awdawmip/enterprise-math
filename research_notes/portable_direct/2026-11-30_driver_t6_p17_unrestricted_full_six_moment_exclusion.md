# T6: full unrestricted p17 exclusion under six positive moments

Progress-Event-ID: dvr-20261130-0205-p17-full-six-scope
Driver EM-DVR-DEBB5E; shared informed context. Retain EM-X6-FB6990, EM-T6SM-B134BD, original order1 task author and all earlier contributors. New exact finite execution, not a clean independent decisive review of own synthesis.

## Statement
Let A,B be positive exponent multisets each of mass <=2331 and H_k=sum(e/(e+1))^k. Assume H1..H6 agree. Cancel common atoms. Then no remaining denominator d=e+1 is divisible by 17. No H0 equality or maximal-prime restriction. This does not prove T6=2332 or exclude other primes.

## Proof and scope dependencies
Use the prior observer/17-square bridge at 3d642087e4263182392e6c088199da299a31b111:research_notes/portable_direct/2026-11-29_driver_t6_p17_q7_unrestricted_six_moment_scope.md: binomial inversion gives Delta S_j=Delta H0 integral, so prior universal 17-square cancellation e4efdec710abca45bfd1cf93255049fab53bd72e applies and once-17 atoms satisfy six mixed congruences. Prior five-row Q<=7 and six-row Q7, Q6, Q5 exclusions imply Q<=4, using the original finite evidence at its actual author-level strength; latest scope argument 89601810c3df0d0794a90734544ad1ed36bead78:research_notes/portable_direct/2026-11-30_driver_t6_p17_q6_q5_unrestricted_six_moment_scope.md. This step does not newly rerun their entire domains.

For once-17 denominators write d=17a, a=17q+r, 1<=r<=16, q>=0; w(a)=17a-1. Let A+,B+ be multisets of the positive-q atoms, each within budget. Global sign swap reduces to sum q on A+ <= sum q on B+. When equal, use unordered pairs, discarding identical/shared-support pairs by prior cancellation. All remaining q=0 differences are u in Z^16. For k=1..6:
sum_r u_r r^(-k) = sum_(a in B+) a^(-k)-sum_(a in A+) a^(-k) mod17^k.
The separate residual masses C+=2331-sum_(A+)w(a), C-=2331-sum_(B+)w(a) imply sum_r ((17r-1)u_r)^2 <= C+^2+C-^2: for each sign sum of squares <= square of sum.

Reuse exact integral basis U from earlier six-row author work, as copied from executed JS audit at aeda78a7751bb361afc107324062d7aac7615eeb. New Python Fraction implementation checks all 96 mixed-kernel identities, absolute determinant 17^21, and min weighted GS squared diagonal D_i > 2*2331^2. The first six columns are unit Vandermonde modulo17, hence invertible modulo17^6; their simultaneous lift implies surjectivity onto product Z/(17^k), k=1..6. Thus kernel index 17^21 and U spans entire kernel. For each a=18..84 prime to17, solve all six rows modulo17^6 using first six atoms (not a restriction on full affine coset). Verify every particular against all six rows. Multiplying by U inverse and taking each coefficient modulo integers produces c for the same affine coset. All possibilities u=(c+z)U with z in Z^16.

For Gram-Schmidt coefficients mu_ji, the exact squared norm is sum_i D_i(c_i+z_i+sum_{j>i}(c_j+z_j)mu_ji)^2. Descend i=15..0. Because every D_i exceeds all allowed squared radii, only floor(-h_i) and floor(-h_i)+1 can survive for h_i=c_i+sum_{j>i}(c_j+z_j)mu_ji. Reject only if exact partial norm exceeds radius. Nonnegative remaining terms make pruning sound. At a leaf check exact reconstruction, all original congruences, squared norm identity, and separate signed masses. New enumeration uses nondecreasing positive-q a, increment q by floor(a/17), decrement remaining mass by w(a); a<=17(q_remaining+1)-1 and all candidates divisible by17 excluded. It covers every admissible positive-q multiset once. Counts 1,16,152,1088,6460 match earlier independently recorded roster counts. Equal-split pairs are unordered and shared support removed exactly.

## Actual execution
Executed Python checker at 1f9d9ee6e4ac6554865c3fb845a86555b08ba9b5:research_notes/portable_direct/2026-11-30_driver_t6_p17_q1_q4_exact_affine.py, exact git blob 374cc314d263633a35dd23a516da486747d330e1, local SHA256 376a5166b9ff23d87ac42849b59fa12c5c9a82dc296e5edca67214897ba3392d. Each invocation completed successfully, all invariant assertions passed. Q1/2 run used an identical algorithm with only the precomputation/roster range smaller (up to Q3); Q3 and Q4 run used the saved expanded file. The expanded file reproduces Q1/2 using the same recurrence and coefficients.

split | primitive pairs | reverse GS nodes | full sphere leaves
(0,1) | 16 | 154 | 0
(0,2) | 152 | 1079 | 0
(1,1) | 120 | 770 | 0
(0,3) | 1088 | 6290 | 0
(1,2) | 2176 | 11008 | 0
(0,4) | 6460 | 32991 | 0
(1,3) | 14976 | 61697 | 0
(2,2) | 9556 | 36719 | 0
Total: 34544 primitive pairs, 150708 nodes, zero leaves. In particular Q1 includes the four previously OUTSIDE maximal-p17 classes a=19,23,29,31; no smoothness filter. Original accepted child proof COMPLETE_ENUMERATION_ARGUMENT.md blob 85341717d1b7161d826cc96a025d5cf1403bf3bf explicitly had no relaxed EMPTY assertion for these. Do not alter its original scope or redispatch completed child.

Q0: u belongs to kernel U. If nonzero, take largest nonzero integer basis coefficient z_i. Its GS summand is D_i*z_i^2 >= min D > 2*2331^2, impossible by the original two mass budgets. Hence u=0. Cancellation-normalized sides have no once-17 atoms. Prior bridge excludes squared-17 atoms, so all denominators divisible by17 are absent.

## Boundaries and control
This extends p17-free to all maximal primes, H0 not needed, under six positive moments, with prior scope dependencies and finite evidence preserved. Five-positive-moment bound remains Q<=7. Other primes and global T6 remain open; no new Result acceptance, Working Truth, Task completion or independent decisive review of own result.

Original artifact dvr-20261130-0055-t6-rr-artifact-pass7-v1 SUCCEEDED exact Result hash 4d2ebdb11a15bdc1a52a3baca99e8045188bc206414cb3e61b22153171359976. Own review flow dvr-20261130-0205-t6-review-flow-pass7-v1 SUCCEEDED Source 5e6e6ae01eabbd4d8a2cc68027916d092b643159, six existing references, nonterminal RVS-CB68113DFE8202D7F2D1; exact own driver authority validated. Keep historical review and child completion. New association only through native contract.
