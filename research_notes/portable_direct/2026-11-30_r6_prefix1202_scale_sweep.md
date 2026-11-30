# PREFIX-1202: complete scale sweep on the frozen point-refined observer

2026-11-30. EM-DIRECT-780BBE / TASK_RESEARCH, own portable research, RA-0ABD84561C86E53067DB0322. Parent PREFIX-1201: df2026f220588f41d34af5536f7bf03237ad170a. Frozen P000: f42f2906d77f24085c123f3ccfe9667d41caa96d. This is external auxiliary finite arithmetic, conditional on the inherited Stage46, anchor, analytic density, affine transfer and primitive relation reduction hypotheses; native X6 transfer and independent review remain open.

## Result

For L >= 4.095906385e185, every double anomaly covered by those hypotheses has b-a >= q > 10^123. This is four orders of magnitude beyond the previous denominator bound, at a larger minimum scale. For L >= 10^182, the exact minimum surviving denominator of the outer list is 38896637533660337245173318721362996332365493124967260177212082440958687053544855086753053292614869302508386018089308274424. No new point, radial integral, moment, anchor or analytic precision calculation was needed.

## Proof

Retain all 15 rows and 27 residual generators U=[C,diag(e)] of grid1201. Write X=p/q, Y=h/q, q>0, gcd(q,p,h)=1, v=A(X-r)+B(Y-u)-m. Put L0=10^182 and t=L/L0. The inherited necessary model is v=Uz+alpha*a+beta*b with |z_i|<=1, 0<=alpha<=t^-2, 0<=beta<=t^-1. Here a=-AK/L0^2 and b=BH/L0, using the frozen fixture constants K,H. For signed n, put x=n.A, y=n.B, s=x*r+y*u+n.m+sum_j|n.U_j|, ca=max(0,n.a), cb=max(0,n.b). Thus for every t>=T, xX+yY<=s+ca/T^2+cb/T. All computations use rational arithmetic. Two pivot bases, the shared-column annihilator cross products and inherited clearance normals yield 126 distinct primitive directions up to sign, 252 signed constraints. The shared-column annihilators are checked directly, not assumed. No claim of global redundancy is made.

At each positive T choose two independent paired strips to enclose the polygon; the four intersection points are exact. Intersect with all signed constraints by convex clipping. A crossing edge with signed slacks da,db of opposite signs intersects at (da*endpoint_b-db*endpoint_a)/(da-db); vertices with nonnegative slack are kept. Induction gives exactly the intersection of the selected strips with all constraints. Every returned vertex is checked against all constraints. All six polygons have 11 vertices and 11 active constraints.

Use minimum-area normalized strip pair and LLL only to propose integer chart matrices V,W. Check both integer and VW=I. For k=V(q,p,h)^T, each component is q(c+xX+yY); extrema on the polygon occur at vertices. For 1<=q<=Q a safe box is ceil(Q min(0, vertex values)) through floor(Q max(0, vertex values)). In the box, substitute (q,p,h)^T=Wk and clear positive denominators of all halfspaces. Fix two chart coordinates, intersect the exact integer intervals on the third, and enumerate every integer in the intersection. A second elimination order using every constraint agrees exactly with the first using active constraints. Retain primitive triples only. This covers every possible auxiliary relation and does not depend on LLL optimality, rounded chart construction, or floating LP.

Q=10^123; T, total integer triples, primitive triples, approximate smallest q:

| T | all | primitive | min q |
|---|---:|---:|---:|
|1|6964|5801|3.8896637533660337e121|
|2|3489|2921|3.8896637533660337e121|
|10|696|580|1.337632839388673e122|
|100|71|63|2.716324630309974e122|
|1000|6|5|4.183574321342781e122|
|10000|0|0|none|

At T=1000 the five primitive survivors are a complete list. For each choose a signed n with g=x*p+y*h-s*q>0. Strict separation at T is equivalent to g*T^2>q*(ca+cb*T). The positive support remainder decreases monotonically for t>=T. Exact integer bisection on a 10^-6 grid certifies the five sufficient thresholds 1653.340662, 4095.906385, 1260.450619, 1835.273682, 2453.040658, in increasing q order. Their maximum is 4095906385/10^6. Every candidate for t>=this maximum is already in the T=1000 list and all five are strictly excluded; hence q>Q. The empty T=10000 enumeration is a separate crosscheck. The threshold is sufficient for the chosen directions, not asserted globally optimal.

## Actual information bottleneck

Exact primal witnesses at T=1 for all seven outer candidates q<=10^122 have minimum slack 1-max|z_i| >0.0436. At T=2 all four in that range are feasible; at T=10 all five q<=2*10^122 are feasible; at T=100 all 63 primitive outer candidates are feasible. For T=1 the same seven candidates are all strictly separated in the zero-scale model (a=b=0), with minimum certified support ratio >373486. LP proposed rational witnesses, which are checked exactly by solving the pivot equations and testing coefficient bounds. These witnesses are auxiliary only: feasibility is not a real anomaly. This diagnoses a finite-scale residual bottleneck for the tested seven, not a permanent precision barrier or a classification of all 5801 candidates.

## Reproduction and evidence

Run in the evidence directory (Python 3, SymPy; SciPy only for witness generation):

    Q=1$(printf '%0123d' 0) python -u advance1202.py 1 2 10 100
    cp advance1202.json advance1202_main.json
    python -u diagnose1202.py
    Q=1$(printf '%0123d' 0) python -u advance1202.py 1000 10000
    python -u thresholds1202.py
    python -u verify1202.py

The last command reuses saved charts, tests the full finite enumeration in two orders, all 86 exact primal/dual witnesses and all five strict signed thresholds, without running LLL or LP. Actual execution: all checks PASS. The script uses the same exact geometry and arithmetic implementation as the generator; this is author recomputation, not independent mathematical review. All full data and exact integer minima are in the JSON files; SHA256SUMS1202 covers the complete selected evidence, including parent archive. No original moments or point calculations were rerun.

Frozen grid1201.json SHA256 3a0d7ab8dbc1960cc57b26edc87ebfccc9ab5c4537a04654c5e59a8d33526b71; clear1201.json 6115783228ec902815df32938dce02165059dadc5806ff9dd2f3edd51320dcc4. Parent evidence ZIP a1691668732c8480e07b5c77fd6d36d4009c88c6ea40bca754e36f74f60074a1.

## Next problem and scope

Extend Q beyond 10^123 using grid1201 without redoing point/radial calculations. Use scale thresholds before precision increases; for any remaining zero-scale feasible fiber, diagnose its exact information obstruction and budget the affected row refinement. Uniform unbounded separation, inherited Stage46/anchor/analytic transfer identification, native X6 transfer and B_fix,odd(32) remain open.

AUTHOR_ANALYTIC_PROOF / EXACT_RATIONAL_AUXILIARY_COMPUTATION / COMPLETE_FINITE_OUTER_ENUMERATION / CONDITIONAL_STAGE46_APPLICATION / NOT_REVIEWED.
