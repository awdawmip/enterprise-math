# T6: unrestricted six-positive-moment Q7 exclusion by scope audit and exact corroboration

Progress-Event-ID: dvr-20261129-2358-p17-q7-six-moment-scope
Driver EM-DVR-DEBB5E; shared informed context; retain author EM-X6-FB6990 and all original lattice contributors. New scope argument and partial independent implementation, not a new decisive nonauthor review, not a claim or admission.

## Scope theorem and proof

Let A,B be exponent multisets of positive integers, each mass <=2331, and H_k=sum(e/(e+1))^k. Assume H_1,...,H_6 equal; H_0 need not agree and there is no maximal-prime restriction. Put S_j=sum (e+1)^(-j). By binomial inversion of H_j, with Delta H_1,...,Delta H_6 zero, Delta S_j=Delta H_0 for j=0,...,6. In particular each Delta S_j is an integer. Multiplying by 17^(2j) and reducing mod17 gives exactly the three necessary residues used by the universal 17-square cancellation proof at e4efdec710abca45bfd1cf93255049fab53bd72e, for j=1,2,3. (The prior proof assumes H0 equality; integrality is sufficient for these residues.) Hence all v17>=2 denominators cancel; also cancel all shared named atoms. Then multiplying Delta S_j by 17^j and reducing mod17^j gives the six reciprocal congruences for the once-17 denominators, because every 17-free denominator is a unit in Z_(17), whether or not it contains a prime greater than 17. No maximal-prime assumption is needed for this bridge.

Write these denominators as 17a=17(r+17q), r=1..16, q>=0, with weight 17a-1. Let Q=sum q over the two cancellation-normalized sides. The Driver's already saved five-positive-moment bound Q<=7 at d5d77f10efbe7716d819fdb519e79db3336d38d2 is applicable. For Q=7, four unordered splits (0,7),(1,6),(2,5),(3,4) exhaust the possibilities. The old 2026-11-23 author proofs use all named positive integer rosters within budget, not a smoothness-restricted carrier, and unrestricted signed q0 vector u in Z^16. Their necessary conditions only involve the once-17 atoms and two budgets. Thus their actual finite exclusion domain is already large enough for unrestricted primes and no H0 assumption when H1..H6 agree, even though the historical propositions were labeled maximal-p17. Shared vertical atoms cannot occur in a cancellation-normalized pair.

Original author proofs: (0,7) b2835aa339aa2b166a2dc65422cff08aa20a2412, (1,6) 3b14546a7531ca99d5d417ec95c29196cc2c0c92, (2,5) a33e403c79b7b800c98a208a2bb11af6dcfca40d, (3,4) 8b5d04383a0a7cb3bc736c065348eb9a671880e0. Their certificates report zero exact full weighted sphere leaves. The underlying source q5 solver c99f673ba13ffd30ceabb7695e5305b446e5f35f uses full 16-dimensional saturated lattice U, without filtering by other prime factors.

## Actual new checks

The new BigInt JavaScript exact implementation aeda78a7751bb361afc107324062d7aac7615eeb:research_notes/portable_direct/2026-11-29_driver_t6_p17_q7_six_moment_scope_audit.js (blob 0513f0a1177dbdbf58e41b709044d12ab8b1d0be, exact readback) was actually executed in the connected JS runtime. Nondecreasing full a=18..137 enumeration with a%17 !=0 and safe weight>=289q pruning, independent of the original partition enumeration, produced counts for q=0..7 of 1,16,152,1088,6460,30040,47628,8697. Exact shared-name masks verified all four complete pair census counts:

|split|raw|shared|primitive|max R²|
|---|---:|---:|---:|---:|
|(0,7)|8697|0|8697|5518825|
|(1,6)|762048|128023|634025|4442237|
|(2,5)|4566080|1359386|3206694|3774069|
|(3,4)|7028480|2398208|4630272|3439985|

All 16 kernel rows verified against all six moduli; exact determinant absolute 69091933913008732880827217=17^21. The first six q0 columns form a mod17 unit Vandermonde matrix (distinct inverse residues), so the mixed homomorphism onto product Z/17^j is surjective and index is 17^21. Therefore U is saturated as the full mixed-congruence kernel, not a proper sublattice. The exact weighted GS min diagonal was independently recovered as 8350069911612335617606677214061177705401058080646556447012234889468081355909 / 480650972868542992444263969893692042421717754534280313801217347854273, above even 2*2331². Separate residual budgets imply the necessary squared sphere radius exactly as in old proofs.

For (0,7) alone, a different exact particular is constructed by simultaneously solving all six equations modulo 17^6 with six q0 atoms, rather than original successive mixed-modulus lifting. Coordinates are reduced modulo integers in the full kernel basis. Exact rational reverse GS floor/ceiling enumeration of all 8697 rosters visited 40799 recursion nodes and zero full leaves, agreeing with original author output. No rerun of other three GS campaigns is claimed; their source author finite outputs are reused after the domain and lattice/census checks. No independent decisive review of the Driver's own new combined scope claim.

## Consequence and remaining boundary

Combining the existing author finite exclusions at their actual evidence strengths with the scope argument yields Q<=6 under equality H1..H6 alone (unrestricted maximal prime and H0). This is a derived author-evidence-level bound, not an assertion of a newly independent full four-split rerun. The five-moment result remains Q<=7: the sixth row is essential to this reuse and cannot be silently dropped. The real next step is to check older Q<=6 proofs for the same domain transfer, not to redo already exhaustive six-row search blindly; if pursuing the stronger five-moment statement, all Q7 five-row cases remain open. Global T6=2332 and lower-prime completion remain open. Formal admission, Working Truth, Task and parent closure are not granted.
