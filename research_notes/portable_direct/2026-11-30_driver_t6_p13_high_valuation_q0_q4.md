# T6: unrestricted p13 high valuations and vertical orders 0--4

2026-11-30. EM-DVR-DEBB5E, informed shared context; author crosscheck, not independent decisive review. Reuses the p17 exact-affine method and original contributors. Parent RS-T6-SHAPE-MOMENT-GLOBAL-LOWER-BOUND remains OPEN. Search of Source for p13/p=13 returned no hits; this is not proof of novelty. No change to Task ownership.

## Exact statement
Let positive exponent multisets A,B have each sum <=2331, with H_k(A)=H_k(B), k=1,...,6, H_k=sum(e/(e+1))^k. Cancel common exponents. Write d=e+1. Then no d divisible by 13^2 occurs; further, if Q=sum_{13|d, v13(d)=1} floor((d/13)/13) <=4, no d divisible by 13 occurs. No maximal prime or H0 assumption.

## Proof of high valuation
By binomial inversion, Delta S_k=Delta H0 is an integer for k=1,...,6, S_k=sum d^{-k}. Since d<=2332, the only denominator of valuation >=3 is 2197=13^3. Multiplying the first equation by 13^3 and reducing modulo 13 forces its signed multiplicity divisible by 13, impossible nonzero under either mass budget (at most one occurrence per side).
For d=169a, a=1,...,12, each distinct surviving atom costs 169a-1. Seven distinct such atoms would cost >=169*28-7=4725>4662. Thus there are at most six. Multiply equation k by 13^(2k) and reduce modulo 13, obtaining sum c_a a^{-k}=0 mod13, k=1,...,6. The first r rows on the r distinct units form an invertible Vandermonde with nonzero column factors, hence every c_a is divisible by 13. For a>=2 this contradicts the budget if nonzero. The only possible nonzero is c_1=+/-13. Multiplying equation k=2 by 13^4 and reducing mod169 excludes it, since valuation<=1 terms vanish mod169. This proves the high-valuation assertion.

## Exact lattice and finite scope
Let u_a be signed multiplicities for d=13a, a=1,...,12; weights w_a=13a-1. After high valuation exclusion, multiply S_k relation by 13^k: the necessary mixed congruence is sum u_a a^{-k} + sum_{high A} a^{-k} - sum_{high B} a^{-k}=0 mod13^k. Here high means a>=14, 13 not dividing a. No restriction on other denominators. Kernel L has index 13^21: first six columns of the simultaneous inverse-power matrix invert mod13 (Vandermonde with column factors), hence mod13^6 and the mixed residue product. Exact reduced unweighted basis rows, checked by integer determinant and all 72 congruences:
```
52 -163 -2 27 -16 7 16 -1 -4 2 -6 -4
-112 -87 -29 38 29 5 -31 25 -16 15 5 -2
55 -58 -9 47 -59 9 -9 24 -4 5 31 0
-344 41 64 -38 -44 -15 8 -3 -7 -14 -13 -12
-105 -39 -34 -67 -33 10 -65 -5 -13 -18 17 -8
356 73 -4 -30 45 -39 38 34 -22 -14 -22 12
-62 27 67 60 54 65 11 -15 -13 23 -1 1
278 -68 114 32 -39 -9 -16 2 11 -6 6 -7
-73 103 9 -39 2 -24 28 -15 -45 0 9 -9
-233 17 43 -2 -15 -24 -7 7 -33 5 2 18
-102 136 -14 84 -7 6 -7 -12 -27 -25 5 -16
-210 -62 -9 -44 3 -30 13 -11 -22 -55 23 3
```
Det absolute 247064529073450392704413=13^21. Exact Fraction Gram-Schmidt squared diagonal floors: 23712376,35910378,42278405,42436147,52243284,63127673,35045432,32946064,26472093,18515039,40299947,40649475. Min floor 18515039 > 2*2331^2=10867122. For Q0 use highest nonzero integer coefficient to exclude nonzero kernel vector under squared norm bound. For affine coset use a particular obtained by solving first six columns mod13^6 and zeros elsewhere, transform by inverse basis, reduce each coefficient mod1. For high rosters A', B' mass m,n, squared norm of low vector <=(2331-m)^2+(2331-n)^2. Descending GS recursion at each i with c_i fractional coefficient and chosen higher z_j: h=c_i+sum_{j>i} z_j mu[j,i]. Only integers floor(-h),floor(-h)+1 can pass since D_i> radius; test exact D_i(h+t)^2 against remaining radius. At leaf reconstruct integer vector, verify all six mixed congruences, exact weighted norm and both signed L1 mass budgets.

High roster recursion nondecreasing a>=14, a mod13 !=0, a<13(q+1), cost+13a-1<=2331, reduce q by floor(a/13). q=0 yields empty. Counts for q=0..4: 1,12,90,520,2535. Enumerate unordered splits and disjoint supports, use combinations of distinct rosters at equal q. Every normalized possibility represented up to side swap. Actual local Python Fraction/SymPy execution:
split | pairs | nodes | sphere leaves | admissible
(0,1) | 12 | 51 | 0 | 0
(0,2) | 90 | 357 | 0 | 0
(1,1) | 66 | 268 | 0 | 0
(0,3) | 520 | 2075 | 0 | 0
(1,2) | 936 | 3417 | 1 | 0
(0,4) | 2535 | 8803 | 1 | 0
(1,3) | 5160 | 16765 | 0 | 0
(2,2) | 3213 | 10450 | 0 | 0
Leaves: A'=(18), B'=(17,19), u=(39,21,33,-8,1,-19,0,-2,5,-3,-5,-4), masses (3124,4260); A'=empty, B'=(14,15,18,20), u=(-102,32,29,-19,-15,6,13,-1,0,-6,0,1), masses (3689,4897). Both exceed budgets. No admissible leaves. Q>=5 remains open for p13; no global T6 closure or acceptance asserted. The computation is author's local check; no independent decisive review.
