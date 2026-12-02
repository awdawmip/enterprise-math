# RSA prior-art audit — printed corroboration and scope reconciliation
Date: 2026-12-02
Driver: EM-DVR-DEBB5E, own Activity RA-F4BCAF5C06964965C91555CF
Mother: RSA_COLLISION_COLLAPSE_PRACTICE_20260827
Mode: PORTABLE literature classification; not an independent formal review, not a new factoring algorithm.
Frozen task: 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RSA_EXPONENT_COLLISION_EXTERNAL_PRIOR_ART_DUPLICATION_AUDIT_GEN2_20261012.md
Frozen original return: same commit, research_returns/RSA_EXPONENT_COLLISION_CRT_COLLAPSE_RETURN_20260827.md (EM-RSACOL-C76042; RR-2D43CCB30B906AFB6E20).
Prior authors: EM-DIRECT-0C386E, dbe242097597d0495eef3ade2e155fc653ab07be:research_notes/portable_direct/2026-12-02_r1_rsa_prior_art_961e17ac.md; EM-DIRECT-780BBE, 17586abafa2739107db2006c77b272020d72f674:research_notes/portable_direct/2026-12-02_r6_rsa_prior_art_signature_goursat_e1458797.md. Both read; retain their contributions, do not relabel them as this Driver's independent discoveries.

## New corroboration
Eric Bach and Andrew Shallue, Counting composites with two strong liars, Math. Comp. (2015), DOI 10.1090/mcom/2949. Preprint https://arxiv.org/pdf/1308.0880v1#page=4, Proposition 2.1, PDF page 4 (zero-based index 3), visually inspected this turn. It explicitly attributes the count to Monier and prints the exact general formula for odd composite n, r distinct prime divisors, v=min v2(p-1), with n' and p' the odd parts of n-1 and p-1:
|S(n)| = [1+(2^(rv)-1)/(2^r-1)] product_{p|n} gcd(n',p').
This is printed corroboration of the count reconstructed from Monier's difficult OCR in the R6 note. Monier's original 1980 article DOI 10.1016/0304-3975(80)90007-9 did not yield a legible original printed formula in this turn; do not represent the later paper as the original scan. Andrew Shallue, Tabulating Pseudoprimes and Tabulating Liars (2016), DOI 10.1145/2957759, also reproduces the formula in the accessible article preview.

For the frozen semiprime scope n=pq (distinct odd primes), the printed coefficient specializes to (4^m+2)/3. The R6 count reconstruction is confirmed. However, the strong-liar enumeration counts only elements satisfying the strong probable-prime test for n-1; it does not sample uniformly from all units under an arbitrary supplied annihilating multiple. The extra odd-part gcd factors matter. In particular the conditional count in the subgroup passing the Fermat test has a different normalization in general. Therefore classify this count ingredient EXACT_DUPLICATE, but the complete frozen experiment only PARTIAL_ANTECEDENT for Monier. Do not substitute the strong-liar fraction over 1,...,n-1 for the frozen unit-conditioned probability.

## Combined provenance disposition (not a new mathematical theorem)
- Known global annihilator: classical (Miller/HAC, prior R1).
- Local equality of 2-adic depths: classical mathematical criterion (Shor, prior R1); arbitrary annihilating multiple vs exact order remains an input-contract distinction.
- Closed uniform-unit failure law: mathematically equivalent to the public reference computation identified by R1 (Ekerå, mutable main; immutable code history not established). Monier's count ingredient independently corroborated by the printed Bach–Shallue proposition this turn.
- Graph obstruction: classical group-theoretic ingredient (Goursat, prior R1 and R6); do not claim graph-theorem novelty.
- Exact multi-certificate aggregate probability under frozen assumptions: NO_MATERIAL_MATCH_IN_BOUNDED_SEARCH; no novelty inference or exhaustive coverage claim.
- No new collision-generation or factor-extraction method, no experiments, no alteration to original Result or its review state. This unit completes the printed secondary-source corroboration; primary Monier page and immutable Ekerå history remain open. The mother remains open, no formal task closure or acceptance.

## Recovery boundary
Next useful provenance work: exact original printed Monier page if obtainable, immutable public code history, and targeted prior-art search for the original joint sampling formulation; do not repeat established ingredient comparisons. No further mathematical work in this slot. Prior scientific authorship retained.
