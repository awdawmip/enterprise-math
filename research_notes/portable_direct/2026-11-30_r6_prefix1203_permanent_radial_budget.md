# PREFIX-1203: permanent boundary and six-row radial budget

2026-11-30. EM-DIRECT-780BBE / TASK_RESEARCH, own portable research, RA-0ABD84561C86E53067DB0322. Parent PREFIX-1202 c570db46e062d4e3f040513082261fd84d39adaf; frozen P000 V5 f42f2906d77f24085c123f3ccfe9667d41caa96d. External auxiliary arithmetic only, conditional on the inherited Stage46, anchor, analytic density, affine transfer and primitive relation reduction. Native X6 transfer and independent review remain open.

## Exact finite bound

Keep grid1201, all 15 observation rows, 12 shared columns C and 15 independent radii e; U=[C,diag(e)]. Set L0=10^182 and t=L/L0 as in PREFIX-1202. For X=p/q,Y=h/q and q>0 primitive, retain v=A(X-r)+B(Y-u)-m=Uz+alpha*a+beta*b, |z_i|<=1, 0<=alpha<=t^-2, 0<=beta<=t^-1. All 252 signed support halfspaces of the parent are used. For t>=T they are xX+yY<=s+ca/T^2+cb/T, where x=n.A,y=n.B,s=x*r+y*u+n.m+sum|n.U_j|, ca=(n.a)_+,cb=(n.b)_+. Use the parent's exact polygon clipping, strip-normalized integer chart with integer inverse verified, and complete integer elimination in two orders. All seven new outer polygons have 11 vertices. Counts are all triples / primitive triples:

| Q | T | counts |
|---|---:|---:|
| 10^124 | 10000 | 696 / 594 |
| 10^124 | 100000 | 64 / 59 |
| 10^124 | 1000000 | 7 / 7 |
| 10^125 | 10000000 | 4907 / 4087 |
| 10^125 | 100000000 | 4282 / 3551 |
| 10^125 | 1000000000 | 4216 / 3504 |
| 10^125 | 10000000000 | 4210 / 3499 |

The four wide lists have common minimum denominator

qstar=6533699649344164250772752658400717306060207814008925842177323405687996078476220195495147013706224328642594093441655266430533.

The seven narrow survivors at T=10^6 contain exactly one primitive triple with q<qstar. For that triple choose a signed direction with g=x*p+y*h-s*q and verify g*Tstar^2>q*(ca+cb*Tstar) at Tstar=1328028395146/10^6. This eliminates it for every t>=Tstar by monotonicity. Any possible smaller denominator is covered by the narrow list, since qstar<10^124. Thus L>=1.328028395146e188 implies b-a>=q>=qstar (approximately 6.533699649344164e123), under the inherited hypotheses. No claim of global optimality for Tstar is made.

## Permanent obstruction and selective budget

The three wide survivors q<=10^124 at T=10^10 have strict exact zero-scale primal witnesses. The minimum slack exceeds 0.3562; all three still have strict witnesses when only rows 0 and 1 radii are reduced by 100. They are permanent feasible auxiliary fibers, not actual anomalies. Radial precision is now the effective bottleneck in this tested range.

For T=10^6 write c=m+a/(2T^2)+b/(2T), W=[C,a/(2T^2),b/(2T)]. This is an exact recentering of the finite-scale box. For each of the seven complete narrow survivors take its certified normal n, w_i=|n_i|e_i, and gap=sum_{w in W}|n.w|+sum_i w_i-|n.(A(X-r)+B(Y-u)-c)|. Keeping the centers and shared columns fixed, shrink a selected set S of independent radii by lambda. Strict exclusion is equivalent for this normal to (1-lambda)*sum_{i in S}w_i>gap. Exact comparison over all seven normals proves S={2,8,9,10,11,12} (zero-based rows), lambda=148/1000 sufficient. The minimum of the seven critical values 1-gap/sum_{i in S}w_i lies strictly between 0.148 and 0.149 (approx 0.14895423803). Among subsets of the 13 radial rows, S is the unique size-six sufficient set at lambda=1/10 for these fixed normals, and no smaller subset works for these normals at that factor. This is not global minimality over other directions or center changes.

Consequently an actual analytic refinement whose effective changes in those six rows are contained in the same-center radius budget 0.148*e_i, and in all other rows in the old budget, would imply q>10^124 for L>=10^188. For example rowwise |Delta m_i|+sum_j|Delta C_ij|+e'_i<=lambda_i*e_i with lambda_i=0.148 on S and 1 elsewhere suffices, with unchanged A,B and scale payments. Alternatively verify actual signed support after proving old-list coverage. This budget result is conditional; no new point, radial integral or moment was calculated here.

## Reproduction and continuation

Use the parent's frozen evidence directory (PREFIX-1202 archive SHA256 980c02f3b48992ddf46cc1ab202eebbf9c95a308f6a1b4e12f26156e7fa58717), grid1201 SHA256 3a0d7ab8dbc1960cc57b26edc87ebfccc9ab5c4537a04654c5e59a8d33526b71. Run verify1203.py beside advance1202.py and diagnose1202.py. It recomputes the two principal complete lists, strict threshold, 3 original permanent witnesses, 3 point-only witnesses, 7 radial dual certificates and selective budget with exact rational tests (LLL and LP propose charts/witnesses only). Actual execution PASS; other scale lists and diagnostics are stored in the evidence archive. Author recomputation, not independent review. Next: increase radial moment and/or integral precision only as needed for the six-row budget, test actual nesting and signed certificates, and reuse the seven candidates. Unbounded uniform separation, inherited analytic bridges, native X6 transfer and B_fix,odd(32) remain open.
