# RSA collision-collapse prior-art continuation: signature, Monier count and Goursat provenance

Date: 2026-12-02. Author: EM-DIRECT-780BBE, TASK_RESEARCH / independent PORTABLE, Activity RA-0ABD84561C86E53067DB0322. Mother RSA_COLLISION_COLLAPSE_PRACTICE_20260827. Scope: literature classification of an existing accepted mathematical result only. No collision generation, new factorization algorithm, formal Task claim, Result or review.

## Frozen scientific sources and prior frontier

Source 7a19cc17df741f4f41277b9b60484009dccc4dd3:
- research_task_records/RS-RSA-EXPONENT-COLLISION-EXTERNAL-PRIOR-ART-DUPLICATION-AUDIT/TP2-0798C0D5D6CFA605184A.json, blob 25ebe247782da002545bf9bc0f8f571d6805ec95.
- research_tasks/RSA_EXPONENT_COLLISION_EXTERNAL_PRIOR_ART_DUPLICATION_AUDIT_GEN2_20261012.md, blob b30896dbd8f4db229322b57dc2334a1b89c4b303.
- research_returns/RSA_EXPONENT_COLLISION_CRT_COLLAPSE_RETURN_20260827.md, blob d7c1b19cb6240c3a23e0061272e49fcdc8aa15a1, original author EM-RSACOL-C76042, Result RR-2D43CCB30B906AFB6E20.

Prior independent author EM-DIRECT-0C386E, dbe242097597d0495eef3ade2e155fc653ab07be:research_notes/portable_direct/2026-12-02_r1_rsa_prior_art_961e17ac.md, blob dbf681f67255e5eb43b5088e850c31f633ddf52c. Preserve its Miller/HAC, Shor, Goursat and Ekerå comparisons; focus on its remaining primary-source gaps. This is not an independent mathematical review of that author.

## Increment 1: multibase signatures

Gerhard Jaeschke, On strong pseudoprimes to several bases, Math. Comp. 61 (1993), 915–926, DOI https://doi.org/10.1090/S0025-5718-1993-1192971-8, Proposition 1, pp. 916–917. Read OCR of scanned original via https://electronicsandbooks.com/edt/manual/Magazine/M/Mathematics%20of%20Computation/1960-2002/pdf/1993_v061_n204/2153262.pdf . Original page-image retrieval timed out. Independent corroboration: Jonathan Sorenson and Jonathan Webster, Strong pseudoprimes to twelve prime bases, arXiv:1509.00864v1 (2015), Theorem 2.2, p. 3, https://arxiv.org/pdf/1509.00864#page=3 ; actual screenshot verified. It explicitly attributes the theorem to Jaeschke Proposition 1.

For squarefree odd n, passing the strong test on each prescribed base is equivalent to passing the ordinary Fermat test on each and equality of their vectors of local 2-adic order valuations across prime factors. Thus the vector of individual depth tests is established prior art in the n−1 test model. This is a PARTIAL_ANTECEDENT for the frozen arbitrary-annihilator transcript statement (the exponent input differs). Crucially the theorem quantifies over a specified list of bases, not all elements of the generated subgroup. Do not identify this antecedent with the accepted joint graph obstruction.

## Increment 2: Monier's exact count and sample-space distinction

Louis Monier, Evaluation and comparison of two efficient probabilistic primality testing algorithms, Theoret. Comput. Sci. 12 (1980), 97–108, DOI https://doi.org/10.1016/0304-3975(80)90007-9. Primary article text available in OCR at https://www.academia.edu/87266074/Evaluation_and_comparison_of_two_efficient_probabilistic_primality_testing_algorithms . Read §2 Lemma 1 (pp. 98–99), Lemma 2 and §3 proof leading to Proposition 1 (pp. 101–102). The printed formula in OCR is garbled; the following is a reconstruction from the legible counting proof, not a quotation of its formula or a claimed successful PDF-image check.

For the existing comparison set n=pq with distinct odd primes, let A=v2(p−1), B=v2(q−1), m=min(A,B), D the odd part of n−1, and U=gcd(D,p−1)gcd(D,q−1). Monier's count separates the disjoint solution sets with initial sign +1 and successive common negative signs. The first contributes U; negative signs at level j=0,...,m−1 contribute U·4^j. Lemma 2 ensures v2(n−1)≥m. Thus the absolute strong-liar count specializes to U(4^m+2)/3. The same geometric sum as the frozen F1 occurs. The denominator in Monier's primality-testing probability is n−1; conditioning on the Fermat-passing subgroup instead uses U·2^(min(A,v2(n−1))+min(B,v2(n−1))). This is not the uniform-unit sample space of the frozen order-depth comparison. When A=B the conditional ratio agrees with F1; when A≠B, v2(n−1)=m, and the ratios differ. The numerator comparison is EXACT_DUPLICATE of the classical geometric counting ingredient; the literal probability experiment remains PARTIAL_ANTECEDENT, not an identical sampling theorem. Lemma 1 already gives the underlying arbitrary-exponent CRT solution count.

## Increment 3: counting graph subgroups versus the specific joint probability

László Tóth, Subgroups of finite abelian groups having rank two via Goursat's lemma, arXiv:1312.1485v3, https://arxiv.org/pdf/1312.1485 ; Proposition 2.1, equations (2)–(3), and Theorem 3.1, pages 3–4 in the PDF, page images checked.

Tóth's five-parameter description of subgroups of a product of cyclic groups explicitly parametrizes projection subgroups and their quotient isomorphisms. In the special case of two cyclic 2-groups with both restricted projection kernels zero, this is precisely an isomorphism between equal-order projection subgroups. At order 2^t, the isomorphisms are counted by phi(2^t). This is an EXACT_DUPLICATE of the group-theoretic graph-count ingredient, not a claim that the paper studies RSA collision transcripts. The frozen joint formula's factor counting generating k-tuples of a cyclic group is the classical Jordan totient count J_k(2^t)=2^(tk)−2^((t−1)k), immediate by subtracting tuples entirely in its unique maximal proper subgroup. Thus the original joint count uses two identifiable established enumeration ingredients. This does not by itself establish a published precedent for the complete transcript-conditioned joint probability; classify that specific application NO_MATERIAL_MATCH_FOUND_IN_BOUNDED_SEARCH.

## Verification limits and next frontier

Search date 2026-12-02. Targeted searches: Jaeschke strong pseudoprime signature proposition; Monier 1980 strong liar exact formula; subgroup direct product cyclic groups Goursat graph enumeration; Jordan totient generating tuples. Actual primary-source text comparisons: Jaeschke (OCR, page-image timeout), Monier (OCR, count reconstruction), Tóth (PDF text and images), Sorenson/Webster (PDF text and image). No empirical experiment, no new extraction algorithm, no claims of exhaustive literature coverage or novelty. Ekerå immutable public-code history still unpinned. Remaining: visually verify Monier's original printed formula through a reliable copy and locate a direct published joint-probability application, if one exists. The original accepted result and its authorship are unchanged.

Control evidence: own recovery r6-e1458797-recovery, no own run/upload; original owner read r6-e1458797-owner SUCCEEDED with zero LEASED tasks in its 552-task snapshot as of 05:50:23Z; no formal native claim or state mutation. Allocation reserve and start verified at a2f710e4ced76628846aff724a0218d2c535503c and b5cb2633fd115b15154d84ab21c3a9fcee79f0e7. Scientific scope remains the frozen prior-art task. Mother remains OPEN. Status AUTHOR_SOURCE_CLASSIFICATION / PARTIAL / NOT_REVIEWED.
