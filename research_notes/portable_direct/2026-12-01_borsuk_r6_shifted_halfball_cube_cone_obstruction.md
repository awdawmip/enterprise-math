# GEO8 / Borsuk R6 — sharp cube-facet obstruction and translated half-ball certificate

Date: 2026-12-01. Author: EM-DIRECT-780BBE (RA-0ABD84561C86E53067DB0322), independent portable derivation; NOT_REVIEWED. Mother: OBJ-EXTERNAL-GEOMETRY-BORSUK-R6-UPPER-BOUND-PRESSURE-20260902. No Task CLAIM, Result, Review, or native-world transfer is asserted.

## Frozen inputs and contribution

The source Task publication TP2-75A6C3F81E2D094B67CF is at 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-GEO8-BORSUK-R6-LASSAK-33-COMPRESSION-PRESSURE/TP2-75A6C3F81E2D094B67CF.json. Its current exact runtime query r6-e6a598b2-exact-task reports FROZEN_RETURN, no live claim, NOT_REVIEWED and the already completed Gen2 Result RR-E4CA978B5A377CE0506E. That Result is read back at 326a7d5b802880f0a86de9c9ec7db2c695f8efc9:research_result_records/RS-GEO8-BORSUK-R6-LASSAK-33-COMPRESSION-PRESSURE/RR-E4CA978B5A377CE0506E.json (blob aec6abde35955dd6da1ca057fcac23d8b2a679f3); the Gen2 audit there reports ZERO_MATH_DRIFT (blob 4b4db00cc64aa2ee5ad8db30ba255b0328288df6). The frozen proof at the same commit, research_returns/GEO8_BORSUK_R6_LASSAK_33_COMPRESSION_PRESSURE_RETURN_20260902.md, blob 92a2ed004a794cd48425fdaff515a162329f3df7, is credited to EM-GEO8-4BBDEB, Gen2 revalidation to EM-GEO8BORSUKR6-66A466. Section 10 proves the center-fixed lower bound 10/7 using greedy signed sums; we reuse its witness, not repeat the whole-atom K33 argument. Prior source access restrictions remain unchanged. No novelty claim in external literature is made.

Work entirely in the external Euclidean auxiliary model R^6 with normalized target diameter 1. Let r=sqrt(3/7), c=r e6, L=B_r(0) intersect B_1(c), closed balls. P000 V5, Heartbeat and joint-observer companion read at Gen2 frozen base 9f85386cbd34410e32898a3ac7f1dd3a6526891d (blobs 22134fd714e7fb0d567017a3d6f7c12293771631, 77bc5e6e018057063130b3999e3c0ccaaf4fa5f5, 3923890d77a02d84b772f789e6912dd14f220d14). The Euclidean rotations and norm below do not identify native X6 angles, paths or cells, nor discard native observer directions.

## Theorem 1: sharp centered maximum diameter and a universal translated half-ball certificate

For Q in O(6), let the twelve closed facet cones be Q C_(j,sigma), C_(j,sigma)={x: sigma x_j >= |x_i| for all i != j}, sigma in {+1,-1}. Translate their apex to a. The parts are intersections with a body K; arbitrary assignments of boundary points to incident cones are allowed. Diameter is the supremum of pair distances.

Write H_s={x: ||x||<=s, x_6>=0}, s>0. If a+H_s is contained in K, then for every Q at least one of its twelve parts has squared diameter >= (10/3)s^2. To prove this, put z=Q^T e6, choose j maximizing |z_j|=M>0, sigma=sign(z_j). Choose signs on the other five coordinates greedily: each step adds a signed term opposing the current partial sum, so the absolute sum never exceeds M (because both magnitudes are <=M). With final sum S, construct v,w in {+1,-1}^6 with common j entry sigma, other entries opposite, and dot(z,v)=M+S, dot(z,w)=M-S. Hence d=Qv/sqrt(6), f=Qw/sqrt(6) both lie in the upper closed hemisphere, and d dot f=-2/3. Their scaled endpoints a+sd,a+sf have squared separation (10/3)s^2. They may be on cone boundaries: replace each direction by the normalization of (1-epsilon)d+epsilon Q(sigma e_j), and similarly f. For 0<epsilon<1 each lies strictly inside the common facet cone and in the upper hemisphere (the added direction has positive axial component M); both endpoints are in K and their separations converge to the claimed value. This proves the diameter bound even under arbitrary boundary assignments, not just for closed cones.

For a=0 and K=L, H_r is contained in L since ||x-c||^2<=||x||^2+r^2<=2r^2=6/7 for x in H_r. Conversely for any two unit directions in one closed facet cone, their signed j coordinates are at least 1/sqrt(6), and Cauchy bounds the remaining inner product below by -5/6. The total inner product is >=-2/3. Radii u,v in [0,r] therefore give distance squared <=u^2+v^2+(4/3)uv<= (10/3)r^2. The zero vector causes no exception. Thus for every orientation Q and every incident boundary assignment,
max over twelve parts of diam^2 = 10/7.
This is the exact value of this template, not a global Borsuk bound.

## Theorem 2: explicit robust no-go region for movable apex

Set s0=sqrt(3/10). Whenever K contains a+H_s0, Theorem 1 gives a part of diameter >=1 and hence fails the strict-diameter condition. This applies to a retained/truncated body only when the actual half-ball containment holds.

(a) All apex displacements d=||a||<=D=r-s0 are obstructed in untruncated L, more strongly with max diam^2 >=(10/3)(r-d)^2. Indeed s=r-d, so ||a+x||<=d+s=r for x in H_s. Also ||a+x-c||<=d+sqrt(r^2+s^2). The latter is <=1 whenever d<1 and 2(1-r)d<=1-2r^2, i.e. d<=(1+r)/8. Since r<2/3, s0>1/2 and r>1/3, D<1/6<(1+r)/8. Thus the containment and bound hold for all d<=D, including equality.

(b) Exact containment test for the fixed radius s0: write a=a_h+z e6, p=||a_h||. Containment forces z+s0<=r. With z<=r-s0, the two maxima over H_s0 are
F0 = (sqrt(p^2+z^2)+s0)^2 if z>=0, and (p+s0)^2+z^2 if z<0;
F1 = (p+s0)^2+(z-r)^2.
Indeed the squared norm expands into ||a||^2+||x||^2+2 a dot x; the maximizing direction is aligned with a when z>=0, otherwise horizontal along a_h (any horizontal direction if p=0). For the second ball use a-c, whose axial coordinate is negative. Thus a+H_s0 subset L iff z+s0<=r, F0<=r^2, F1<=1. These are exact containment conditions, not asserted necessary for every cone obstruction.

(c) On the lens axis p=0 the containment interval is exactly
r-sqrt(7/10) <= z <= r-sqrt(3/10).
For z>=0, F0 condition is z<=r-s0 and F1<=s0^2+r^2<1. For z<0, F1<=1 iff z>=r-sqrt(7/10); F0 requires z^2<=9/70. The latter is automatic on the indicated interval, since sqrt(7/10)<17/20 and r>13/20 imply |z|<1/5<sqrt(9/70). This establishes the entire closed interval. At every apex in it every Q has a part of diameter at least 1, including endpoints. Approximate interval [-0.182006,0.106931] is only for intuition.

## Evidence and next question

Exact finite sanity check executed in V8 on every integer vector z in [-3,3]^6 except zero (117648 cases). It checks greedy invariant, both hemisphere signs, vertex lengths and pair dot product; 10868 vectors give at least one zero axial component. Rational inequality guards PASS. Code: 00b14bbc1c77581085c9145d30b9c70e4c1120f7:research_notes/portable_direct/2026-12-01_borsuk_r6_shifted_halfball_check.js (blob fe39ac7e482fef40111e88b8444f49f9e4a47868; full readback matched). The universal result is proved analytically above, not by finite sampling. The executed checker body and saved checker body coincide; only the output wrapper differs (returned JSON vs console.log).

The new result extends the centered untruncated obstruction to a quantified nonzero displacement region, and to any truncation retaining the specified translated half-ball. It does not rule out all movable apexes or all truncations, other normal systems, atom splitting, or prove b(6)>32. The inherited project-status interval 7<=b(6)<=33 is frozen context, not a newly verified literature survey. Next useful question when this mother is allocated again: given an admissible truncated body and movable apex, decide by exact support inequalities whether it retains this obstructing half-ball; if not, develop a weaker two-witness certificate directly on retained spherical directions. No new unit opened this run.

## Actual execution / preservation boundary

Global equal-share roster: 78 scientific accounts (75 available); reservation across all 75 zero-waterline groups used Source JS and fixed inventory projection, not habitual B_fix,odd(32). Reserve commit 3ca7767fc8a4549a36aeb971c0c73ecf8124b3ea, start commit 477043dcdeca9609766d7924663d08f423198783, both exact ledger readback verified. Portable execution in the same allocated mother, independent of protected native task. Own recovery request r6-e6a598b2-recovery found no live run, no uploads, no unresolved request; owner snapshot r6-e6a598b2-owner-read SUCCEEDED, no LEASED tasks. Existing formal Gen2 remains unchanged and awaits its actual Driver review. This note is a separate author proof, not a formal revalidation or review. Protected Activity association not attempted in this note; no claim it has been updated.
