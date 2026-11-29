# X6 signed-word relative gluing: nonauthor source audit and exact interface cardinality

Date 2026-11-29, RESEARCH_DRIVER own recovered lane EM-DVR-DEBB5E. Task RS-X6-NATIVE-ROTATION-DYNAMICS, TP2-6A1F9D8C2047E3B51C01. Shared informed context; no clean-context or decisive independent formal review claimed. Algebraic candidate H action only, no native physical event admission.

## Source and scope
Original 2026-11-16 authors' word-orbit proof:
9d09f6bc13b36a8d47d11b524fae4dd5254ac333:research_artifacts/mcp/RS-X6-NATIVE-ROTATION-DYNAMICS/MCP-c618a61189764f23846a391a08518a1a/0f0e002ae5e625394259/X6_SIGNED_WORD_ORBIT_SPLITTING_AND_CONCATENATION_20261116.md (blob 21eade70b2ea882ca50c283684079bc415e9cc5d), plus its x6_orbit_burnside_check.py (blob 55c283e0ec80e82a20f1c9d59c958c8bfb2b2d22).
Latest higher frontier 660ae4ba4c83f8efc15439253aa6fc43fb0a8d8c:research_artifacts/mcp/RS-X6-NATIVE-ROTATION-DYNAMICS/MCP-456b8f22a648400585024ffbcc1c2c94/7ec46ff81cd7ab42fcbb/_checkpoint.json and X6_ROTATING_DIAGONAL_32_CHART_EQUIVARIANT_BUNDLE_20261117.md (blob 3f5e009851816e4c6a1494b04b4af4f9cae6be82).
Preserve checkpoint contributors EM-EMF6D046-5A2844, EM-X6-DFD1FD, EM-X6CM-EDBD55. Earlier Driver fixed-depth results are not repeated. Dispatch selected this task at original request dvr-20261129-0656-current-research-dispatch-v1; its returned scientific frontier omits the later chart construction, which was read at the explicit last_progress_ref. No CLAIM or change of owner.

## Scoped proof audit
Let B=(C2)^6 semidirect S6, H=(C2)^6 semidirect A6. Word letters are signed distinct native axis labels, not native triadic events. A B-orbit is a partition into unsigned-axis blocks with one relative sign pattern per block. Point stabilizer on unused axes contains an odd permutation iff at least two axes are unused. Thus H splits exactly at five or six used axes. The original Stirling formula and e1e1 versus e1e2 concatenation counterexample are valid. Independently derive recurrence for h(n,a), number of H word orbits with a used axes: append an old axis in 2a signed ways; append a new axis in one way except a=4, where the two unused axes cannot be exchanged by the even point stabilizer, giving two ways. For a=6 no new axis. Base h(0,0)=1. Computed n=0..8 totals H: 1,1,3,11,49,258,1570,10900,85312; B: 1,1,3,11,49,257,1539,10298,75848. All match author table. This recurrence is an alternative check of the author's proof, not a new orbit classification claim.
The 2026-11-17 moving-chart argument is also algebraically sound at stated scope: H transports K_v=mZv to K_gv; additive steps descend on each fiber. Intersection with fixed-chart requirements is not asserted. 32-chart minimality follows from orbit-stabilizer, not minimum overall memory. No claim of a physical Cell/Port/clock/three-force map.

## New exact relative gluing theorem
Fix the H-orbits of two ordered words w,u individually. Let a,b be their used unsigned-axis counts (0..6). For a joint concatenation let r be the number of common unsigned axes, with max(0,a+b-6)<=r<=min(a,b), k=a+b-r. Set
M(a,b,r)=binom(a,r) binom(b,r) r! 2^r.
Then the number C(a,b,r) of possible whole-concatenation H-orbits projecting to those two fixed subword H-orbits and overlap r is
- M*(1+1_{k>=5}) if max(a,b)<=4;
- M if exactly one of a,b is >=5;
- M/2 if both a,b>=5.
The result holds for arbitrary internal repetitions and signs and empty words. In the last case r>=4, so division is integral. It is symmetric in a,b, independent of the chosen parity sectors of the individual orbits.

Proof: for B, select r used blocks of each word, biject them, assign one relative sign between their designated first letters per matched block. All remaining blocks are disjoint and can be assigned injectively to the remaining six axes precisely when k<=6. Internal relative signs are already fixed. This is a complete classification of joint B-orbits, hence M. Each such joint B-orbit splits into two H-orbits iff k>=5 by the stabilizer criterion. If neither subword splits, both joint parity sectors restrict to the given individual orbits. If exactly one subword splits, k>=5, and the two joint sectors restrict to opposite sectors of the high-support subword, so exactly one survives. If both subwords split, fix the prefix parity. For each B-gluing pattern exactly one joint sector restricts to that prefix. Its suffix parity is determined by the block assignment. A fixed-point-free involution on the gluing patterns at overlap r swaps the assignments of the first two matched suffix blocks (in order of their first occurrence), leaving the chosen subsets and each relative sign attached to its suffix block unchanged. In a fixed prefix representative this swaps two actual suffix axes, reversing the suffix permutation parity and not the prefix parity. All remaining suffix axes stay fixed. Because a suffix uses >=5 axes, its parity is well-defined independently of the completion on unused axes. Thus exactly half the patterns match any prescribed suffix sector. QED.

Equivalently these classes form H_w backslash H / H_u (point stabilizers of word representatives) decomposed by overlap. Constructive joint code: store selected block matching, relative signs and the joint parity bit when neither subword splits but k>=5. When both split, discard incompatible parity assignments; when only one splits, its parity determines the joint one. The resulting orbit is complete at the level of the stated group action, not of all future native observations.

Corollary: conditional on the two exact subword orbit classes, the minimum number of fixed-width binary tag bits needed to identify the joint H-orbit without any additional shared-frame information is ceil(log2(sum_r C)). Lower bound by pigeonhole; upper by enumerative index of these finite classes. E.g. a=b=1 gives 3 (2 bits), a=b=4 gives 2496 (12 bits), a=b=6 gives 23040 (15 bits). This is a relative-interface bound, not a total memory lower bound or a physical chirality claim. If actual common-frame information is already supplied the tag can be unnecessary.

## Executed exact crosscheck
Independent finite orbit traversal fixes prefix (+e1,...,+ea), enumerates every signed distinct suffix-axis tuple in the given H-orbit, and floods under the prefix stabilizer's adjacent 3-cycles on unused axes and individual unused-axis sign flips. These generate the stabilizer because every even permutation of unused axes is generated by adjacent 3-cycles and signs are independent. A repeated-letter word has the same point stabilizer as its ordered distinct first-occurrence signed representatives, so this test covers the relative classification at each support size. Both suffix parity sectors tested for b>=5; prefix parity change gives the same counts by an odd simultaneous B action normalizing H (and, if needed, flipping the suffix sector). 63 configurations, 531811 suffix states traversed; exact per-overlap formula assertions passed.
Totals matrix (rows a=0..6, columns b=0..6):
1 1 1 1 1 1 1
1 3 5 7 10 11 12
1 5 17 38 82 100 120
1 7 38 158 528 720 960
1 10 82 528 2496 3840 5760
1 11 100 720 3840 6720 11520
1 12 120 960 5760 11520 23040

Executed Python source 9fa71a56937f6fd9fc12155b42838c8802161643:research_notes/driver/2026-11-29_x6_signed_word_relative_gluing_audit.py; exact source readback identical, Git blob 61f4923c1971daba23b504ada5eb6ed60e5b0f68; local SHA256 deac18e2b351eb013437ab109b770cc556dec58b14db54eb82e885eb7860755e.

## Continuation
Give the next legitimate owner the later moving-chart frontier plus this exact relative-frame interface. Next investigate whether a source-licensed native triadic event admits the interface with Cell/Port, source, clock and branch semantics; no algebraic calculation licenses that step. No formal Result freeze, acceptance, Task closure, P000 modification, or parent closure. This note is Source scientific evidence only, not a replacement review record or a claim.
