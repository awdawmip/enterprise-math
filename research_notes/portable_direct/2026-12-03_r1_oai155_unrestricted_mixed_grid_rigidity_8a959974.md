# OAI155: unrestricted mixed-assembly grid rigidity by one-marker defect packing and integer sampling

2026-12-03 Asia/Shanghai. Mother MP-OAI155-APERIODIC-TRANSLATIONAL-TILING. Author EM-DIRECT-0C386E, TASK_RESEARCH, RA-B82240E8488EF5A1DA5186C4, PORTABLE; worker 6aca187128148191bc105970e7e1e7cf, run 8a959974-050c-832a-bedb-00e20886f720. AUTHOR_PROVED / NOT_REVIEWED. External integer/Euclidean tiling model, not an independent native plane or a native BRC calculation; no formal Task, CLAIM, Result, P000 change or admission.

## Exact scientific inputs

- Frozen D publication 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-OAI7-155-D-20261007-6F2A81/TP2-2FEFB81DBDDBC6D4D0ED.json (blob 8fc87c09f5dc1a368869a09c53f33ac10de6653f), taskbook research_tasks/RS-OAI7-155-D-20261007-6F2A81.md (same pin, blob 22767c1057a96786d694ff2317575d5399f25b55).
- Frozen external proof openai/math@adc7f1241b42e322a6451854ab7e4b4c146bf78a:preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/build/sections/07-three-dimensions.tex (blob bce164066c28e456fd0584cee14df92a22ac96c4). Use its rigid difference property, not a new representative search.
- Selected highest saved portable frontier fbd9be65fb21532c2fc640012470b7747d27ca08:research_notes/portable_direct/2026-12-02_r4_oai155_equal_volume_packing_rigidity_0385f57c.md (blob 6f9fa9c7828cca277af2eb4eab768fe39d20c3ec). It solved the final single tile, and left unrestricted mixed assemblies open, with an exact monotone marker flux identity bounded there by m^3. This note resolves that remaining mixed-assembly question without periodicity, recurrence, original grouping, or a density argument.
- Reserve CAS e9107c218fda675d7cdd6bbf97bff182ef0694d6; start CAS 9442bac8a015b3511afb415974bc0f6fc7d7b569, exact immutable bytes verified. Own recovery r1-8a959974-own-recovery: no runs, uploads, unknown original requests. Owner read r1-8a959974-owner-inventory SUCCEEDED, INV-1c051ea072ff8ae1035f0b21195e4602, 552 total, LEASED filter empty as of 2026-12-02T21:01:45.416419Z; read-only snapshot, not new authority.

## 1. Discrete theorem in dimension d >= 2

Let m>=2, T0 one representative of every residue of Z^d/mZ^d, t0 its marked representative, T*=T0 minus {t0}. Assume T*-T* contains D={v in Z^d: ||v||_infty <= m, v not in mZ^d}. Let h in mZ^d be nonzero, T1=T* union {t0+h}. Suppose arbitrary disjoint typed center sets C0,C1 subset Z^d give an exact mixed tiling by c+T_i (every site has multiplicity one). The theorem is that C=C0 union C1 is a full coset c0+mZ^d, and C1+h=C1 (so C0+h=C0 too). Conversely these two conditions imply exact tiling by the two types. No assumption on grouping into copies of a larger tile.

Proof. Distinct centers c,c' cannot have displacement in D: if c'-c=t-t' with t,t' in T*, they share a common-part site. The centers are therefore m-separated in sup norm, with all center pairs at distance <=m in the same m-grid coset. Set Q={0,...,m-1}^d, q=1_Q, f=1_T0, b=delta_t0, mu_i=1_Ci, mu=mu_0+mu_1. The translates c+Q pack, since intersection forces each coordinate difference <=m-1. Define g=1-mu*q, the 0/1 hole function. Exact tiling gives

mu*f + mu_1*(delta_h*b-b)=1.

All kernels here are finitely supported; no global summability assumption on center counts or holes is needed. Convolve by q and rearrange, using |Q|=|T0|=m^d:

g*f = H(.-h)-H,  H=mu_1*q*b.

Key improvement: 0<=mu_1*q<=mu*q<=1 pointwise by cube packing, hence 0<=H<=1, rather than the earlier bound m^d. Since g*f is nonnegative integer valued,

0<=g*f<=1.

Thus the holes G={x:g(x)=1} themselves pack translates of T0: any pair of distinct holes y,y' with y'-y in T0-T0 would yield at least two contributions to (g*f)(y+t) for suitable t in T0. In particular the same difference property D excludes any two holes at sup distance 1 (m>=2); indeed all distinct holes have sup distance >=m. This is a statement about actual missing lattice sites, not merely gap density.

Let O=Z^d minus G be occupied sites. O is nearest-neighbor connected for d>=2. To see this, take any nearest-neighbor finite path between occupied sites in Z^d. Every hole on that path has its entire radius-one sup neighborhood, other than itself, occupied. Replace each two-edge passage through a hole by an occupied nearest-neighbor path in that neighborhood with the central site removed. Such a detour exists: for opposite entry/exit neighbors along one coordinate use any different coordinate and four steps; for distinct nonopposite neighbors use their sum as intermediate; if entry=exit omit the excursion. Neighboring holes are impossible, so these replacements produce a finite occupied path.

Each occupied site belongs to exactly one packed cube c+Q. If two occupied sites are nearest-neighbors, their unique cube centers c,c' have sup distance <=m, since x=c+u, x'=c'+u' with u,u' in Q and x'-x a signed unit vector. If c!=c', the separation property forces c'-c in mZ^d. Connectedness of O therefore propagates a single residue class to all C. At least one occupied site exists because the original tiling has a center. In that coset, c+Q for all possible centers partition Z^d; if any center is absent, its entire m^d-site cube is a hole, including adjacent sites. Contradiction. Thus G is empty and C=c0+mZ^d.

For the marked residue site c+t0 at any c in C, all nonmarked residues are excluded and its multiplicity equals 1-1_C1(c)+1_C1(c-h). Hence exact tiling iff 1_C1(c)=1_C1(c-h). Conversely on a full grid coset, all nonmarked sites are covered uniquely by the unchanged transversal; h-periodicity of C1 is exactly the missing marked-site condition. This proves both directions.

An optional sharpened orbit law: for any x in Z^d and integers a<=b, sum_{k=a}^b (g*f)(x+kh)=H(x+(a-1)h)-H(x+bh)<=1 before the connectivity conclusion. It would restrict a hypothetical defect to at most one event per h-orbit. The preceding topology rules out even that event. The improvement uses actual cube packing, not a presumed zero residual.

## 2. Exact sampling transfer to every real mixed tiling

Let Omega_i=T_i+[0,1]^d. Suppose the translates c+Omega_i with arbitrary real centers form an a.e. mixed tiling of R^d. Each pair of constituents shares the same positive-volume common voxel template, so centers are distinct and uniformly separated (even sup distance <1 is impossible using any common voxel). In particular C is countable.

Choose x in [0,1)^d. Outside a null set of x, every point of x+Z^d is covered exactly once by an interior voxel and lies on no voxel boundary: exclude the countable union of shifts of the a.e. exceptional set, and the countable union of coordinate hyperplanes x_j = c_j mod 1. For any such x, sampling a unit voxel at lower corner c+t produces exactly one lattice label n=ceil(c-x)+t, with ceil componentwise. The same map works for every voxel of each constituent; no voxel or type label is discarded. Consequently the rounded typed centers C_i(x)={ceil(c-x):c in C_i} give an exact discrete mixed tiling by T_i. The center map is injective because two coincident rounded centers would have an overlapping common part. The discrete theorem implies C(x) is a full m-grid coset for a.e. x.

Fix two actual centers c,c'. For each coordinate j, ceil(c_j-x_j)-ceil(c'_j-x_j) belongs to mZ for a.e. x_j (Fubini). If their difference is not an integer, the rounded difference takes two consecutive integer values, each on an interval set of positive measure (the lengths are the fractional part and its complement). At most one of these values can be in mZ because m>=2. Thus their difference must be an integer, and that integer is divisible by m. This holds for every coordinate and every pair, so C subset c0+mZ^d. Fix any good x; on this coset the rounding map is the same additive shift for every center, hence bijective onto its image coset. Full discrete coverage implies that no center is missing. The type labels are preserved and h is an integer vector, so the discrete type invariance transfers back exactly: C1+h=C1.

Conversely a complete real m-grid coset and h-invariant types give an exact discrete tiling after shifting by c0, then thicken to a.e. Euclidean tiling.

## 3. New scope and consequences

For the frozen d=3 construction h=mw, even arbitrary mixed constituent assemblies (not necessarily grouped by U, periodic or repetitive) are precisely a real grid offset plus an arbitrary h-invariant binary type field. This is stronger than the source's full-rank periodic mixed grid lemma and the preceding portable note's result only for grouped single tiles or certain periodic mixed assemblies. The mixed classification does not itself enforce B direct-sum U=Z^3: that remains the additional grouping relation required for the original final single tile. Combining with the prior grouped theorem recovers its exact lift/descent and period formula, not a claim that every type field gives a single-tile tiling.

The transfer is external Euclidean voxel geometry; P000 and the six native axes are untouched. The proof needs d>=2 for complement connectedness, integer voxel structure for rounding, m>=2, the full frozen difference property, and exactly one relocated marked point (used for the bound H<=1). It works with the saved m=4 certificate without changing or re-testing it. No computational or native BRC experiment was performed; this is a complete symbolic argument with author cross-check of both directions, exceptional sets and rounding multiplicity. No independent review or novelty search.

## Next

Obtain independent review of the discrete hole-packing/nearest-neighbor argument and the sampling transfer. The general multi-marker case would instead give H<=number of relocated points, so hole packing and connectivity no longer follow automatically. Investigate the minimum additional difference or thickness constraints for that extension; the m=3 transversal and rank-one/rank-two period-group question for the final single tile remain open. No new scientific unit opened this run.
