# PREFIX-1188 — Regrid and full wide-list exclusion

2026-11-30. Informed direct continuation of R6 PREFIX-1187, immutable source d18f90c2147b997fe0076958d6a3ea422c231fb1. Historical lineage RA-0ABD84561C86E53067DB0322 / EM-DIRECT-780BBE; no new authenticated CLAIM, and no claim to possession of predecessor session credentials. External auxiliary spectral observer, not a native spatial plane or complete native slice. Frozen Source P000 V5 f42f2906; inherited Stage46, radial representation, anchor, affine transfer and primitive reduction premises. Keep all 15 observations and 12 shared columns. AUTHOR_ANALYTIC_PROOF / EXACT_RATIONAL_AUXILIARY_COMPUTATION / COMPLETE_FINITE_ENUMERATION / CONDITIONAL_STAGE46_APPLICATION / NOT_REVIEWED.

## Main result

For the frozen auxiliary model at L0=10^166, all primitive relations in 1<=q<=3*10^109 are strictly excluded, uniformly in t=L/L0>=1. Conditional on the inherited analytic reduction, L>=10^166 implies b-a>=q>3*10^109. This is a finite bound, not unbounded separation or a closure of B_fix,odd(32).

## Input and precision update

Inherited archive PREFIX-1187-execution-evidence.zip SHA256 a84753353fdd4c3f91a33658956a56bd270ec8abc8d10561dbc879124399be08; its incremental manifest checked. grid1185.json SHA256 87f9baa3730ebd909a651bd129755771143aa983ae1b63e4de124a29f3e518bc. No new radial integrations or shared anchor calculation. Execute the exact GMP recurrence for all 13 moments with M=10^181 instead of 10^175. Each new floor integer divided by 10^6 with floor recovers the original. Preserve 600-order Frobenius series, coefficient mesh J=10^184, R=36/25, sqrt(R)=6/5, w=1-R/36. Reuse certified radial coefficient rows; evaluate exact tails from radial1180_tight.py. Set final G=10^184 (old 10^178); rescale first two rows exactly. For each of remaining rows with channel j, moment k, old certified row H_i, anchor c,W,d, new raw integer v, take

m_i=floor(G*(H_i.c-(2v+1)/(2M))),
C_i=floor(G*[H_i W,H_i diag(d)]) componentwise,
e_i=ceil(G*(T_window+1/(2M)+T_Frob+2405/J))+13,
T_window=(6^(j+1)/(j+1) if j>0 else 1)*w^k,
T_Frob=T*R^(1+bool(j)), T=sum(64*T_branch*(6/5)^(2a)*(R/2)^601/(1-R/2)).
T*R^3<10^-268 and max_i(|c_i|+sum_l|W_il|+d_i)<1 checked exactly. The thirteen final floor payments bound the center plus twelve shared columns, whose latent coordinates are bounded by one.

For s=10^6 verify for each i:
|m_new_i-s*m_old_i|+sum_j|C_new_ij-s*C_old_ij|+e_new_i<=s*e_old_i.
All 15 checks passed. This gives inclusion of the new joint model into the old one at the same L and same parameters, not merely a coordinatewise numerical comparison. In physical observation units row 2 radius is 5159126*10^-184 versus 519*10^-178 (100.5984-fold improvement, dominated by window tail). Rows 3..14 each have radius 2919*10^-184 versus 514*10^-178 (176087.70-fold improvement). Maximum changed-row nesting payment fraction 0.9733061750972762. The 12 shared columns are retained and their new quantized values are paid for explicitly.

## Complete wider coverage (old model)

PREFIX-1187 search1187_3e109.json (SHA256 60af1e0355d00c56726a1798ceefd1df5d9694509a789f83acd639619baf70ef) was previously exploratory. This run independently reconstructed its exact rational support constraints and dual bounds, using the 91 quotient normals and the inverse pivot directions, zero-based pivots [5,0,3,15,16,4,1,19,20,21,22,23,2,25,26]. At L0=10^166 the five-vertex external parameter section and unimodular W,V satisfy VW=I. For each coordinate row and sign, verify a nonnegative two-active-constraint dual certificate for the extremum; this proves the enclosing integer box for every 1<=q<=3*10^109: [-876,581] x [-78,262] x [-486,490]. Box volume 485742906. Clear all rational denominators, enumerate first and third integer coordinates, solve the second coordinate integer interval exactly (original search eliminated first coordinate instead). The q constraints are checked first; every enumerated point satisfies all pulled-back inequalities. Result: 1208 integer points, 1052 primitive, exact list equality with the previous wider list. This proves complete coverage of all old-model feasible primitive relations in the specified denominator range, without relying on LLL quality or floating point. Nesting transfers this coverage to the new model.

## Single separating direction

Write v=A(X-r)+B(Y-u)-m, X=p/q,Y=h/q, U=[C,diag(e)], a=-KA/L0^2, b=HB/L0. Feasibility requires v=Uz+alpha*a+beta*b with ||z||inf<=1, 0<=alpha<=t^-2, 0<=beta<=t^-1. At t=1 form S=[U,a/2,b/2], v_c=v-(a+b)/2. For each feasible point |n.v_c|<=sum_j |n.S_j|. Smaller scale payments for t>=1 remain contained in this t=1 model.

Choose pivot columns P=[5,0,3,15,16,4,1,19,20,28,22,23,2,25,26] (zero-based); solve the exact rational transpose system S_P^T n=e_11, with unit coordinate index 11. Verify all 15 equations and n.A or n.B nonzero. Let s_n=sum |n.S_j|>0. Compute the signed-centered ratio |n.v_c|/s_n, with exact Fraction. The previously certified 28 candidates all satisfy ratio>3; minimum 3.047902718995465 at index 12. In the entire independently covered wide list all 1052 ratios exceed 133/100; exact minimum approximately 1.33686699691028. Thus no feasible fiber remains for q<=3*10^109, including the earlier 12 permanent and 9 finite-scale candidates. No claim that the new fixed observer globally lacks permanent neighborhoods.

## Exact reproduction (from inherited 1187 archive)

1. Verify PREFIX1187_SHA256SUMS. Make moment1188.cpp by replacing the literal ',10,175)' with ',10,181)' in moment1183.cpp. Compile g++ -O3 moment1188.cpp -lgmpxx -lgmp -o moment1188; execute to moment1188.txt (13 lines).
2. In refine1183.py substitute grid1180_tight.json -> grid1185.json, old grid hash -> 87f9baa3730ebd909a651bd129755771143aa983ae1b63e4de124a29f3e518bc, G=10**178 -> G=10**184, J=10**175; M=10**175 -> J=10**184; M=10**181, moment1183.txt -> moment1188.txt, grid1183.json -> grid1188.json. Execute. The exact loop in this existing script verifies all 13 old raw values and nesting payments.
3. In verify1187.py retain prefix before 'classes=[]'; substitute Q=10**109 -> Q=3*10**109, open('search1187.json') -> open('search1187_3e109.json'), box [(-292,193),(-26,87),(-162,163)] -> [(-876,581),(-78,262),(-486,490)], count==28 and sorted(rows)==E['records'] and len(rows)==28 -> count==1208 and sorted(rows)==E['records'] and len(rows)==1052, '28 integer points; 28 primitive' -> '1208 integer points; 1052 primitive', and move the q constraints to the front as cs=[(tuple(-x for x in W[0]),-1),(tuple(W[0]),Q)]+cs instead of cs.extend(...). Run coverage1188.py. This exact independent second-coordinate interval verification completed.
4. Use compact1188.py (single rational pivot system as specified above); verify input dimensions and mesh, all nesting payments, pivot equations, support positivity, old 28 ratios >3 and wide 1052 ratios >133/100. Evaluate wider ratios cheaply as |(n.A)p/q+(n.B)h/q-[ (n.A)r+(n.B)u+n.m+n.a/2+n.b/2 ]|/s_n. This is precisely the same centered functional, not a different observer.

Executed local SHA256:
moment1188.cpp f0591d539e4c8a68bdde10b7372b66d364f70f78df0ea3bcfc3902b1ee43c57c
moment1188.txt b1b7bcbac8a2e6e1ce14d6fac9be95020e516591a638b44aa7807fd8e45438b6
refine1188.py 6c6f3218f42f89639ce0f9f57061e59415b62764cdd1d68603b12111d769bba3
grid1188.json 616742edf27d6ea88963c81212f35b33c6b7dd4fe4465333b81e51e8fea14db6
compact1188.py 88d9c4c3f2bba394c0ba178bfdfc0196f67678d1b51f8eb795f448a21be5b0e5
compact1188.json 0b350b20fa94353bba1306b8380a68c9b0ad95a8e2956f654943b57ebc15df44
compact1188.log 85ad69194d28e14185efba3b3900fbfa87aaddc8396be742c5ea9ac498b41e41
coverage1188.py 24454cd932598f22b14eae96a3374df142f58365c8df7988f2d9264f1e197965
coverage1188.log 8fcbc1760f391fec5306ff8f1f9c0bed063f8fd4c3ba5dc557cd6ab6a658dbf1

## Control and next

Owner read r6-20261130-0249-owner-read SUCCEEDED/error=null, as_of 2026-11-29T18:50:57.625617Z, 550 tasks, LEASED filter returned [], full event pages revalidated, Source 525dd1856f32a4f29305aaca3a272dfeaf725de9 unchanged at completion. This is an as-of read, no authority or shared task mutation. Global entries verified against immutable 2ae30ebd11ad8b8b1514bcde98429bd6c8b39675. Next: use grid1188.json to reconstruct the narrower joint section at L0=10^168 and enlarge complete denominator search; diagnose zero-scale permanence before deciding between higher precision and scale growth. Rows 3..14 are limited largely by 2405/J; row 2 by the fixed window tail. Investigate row-selective window refinement and quantitative scale-dependent precision, rather than assuming repeated finite exclusions prove the unbounded target. Inherited anchor confirmation, native geometry transfer, independent review and B_fix,odd(32) remain open.
