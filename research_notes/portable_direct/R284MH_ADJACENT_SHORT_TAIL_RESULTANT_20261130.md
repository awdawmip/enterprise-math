# R284MH — Adjacent short-tail resultant obstruction
2026-11-30. Author calculation, NOT_REVIEWED. Auxiliary arithmetic of the existing R284 observer, no new physical/native attribution. Historical own registration r1-20261124-0256-r284gd-session-v1 was read as SUCCEEDED, EM-DIRECT-0C386E / TASK_RESEARCH, RA-B82240E8488EF5A1DA5186C4. Current owner inventory r1-20261130-1755-leased-read observed RUNNING; no shared claim or owner mutation. Current global bootstrap and manual, Source continuation, portable, P000, joint and Heartbeat contracts read. No assertion of a current RUN.
Frozen inputs: MG 15f6d09e47fc0e546fa433973912d1e2ec77ab60:research_notes/portable_direct/R284MG_LOCAL_ADJACENT_ROOT_BRACKETS_20261130.md (blob 57dcba9ed370ba5422474b5d1342345c0ca65e90); LZ 2d92c3805412d63635991104d36d6591fad7b2cd; MF 26d7e3e6c95cea88b5b6763ecc8df157598e20c7. KC and KA read at MG pins; JT and JZ read at KA pins. JT already provides the first correction and JZ a finite-jet sparsity theorem; do not count these as new. 

## New local joint obstruction
For fixed legal d,p suppose budget q activates h=1 and budget q+1 activates h=2 at the same p, with both fibers legal. Since h=(q+2d+2) mod p and r=2d+2-p-h, the two fibers differ by one. Write the exact mod-p normalized short-tail rational functions using D=d and r=2D+2-h, u=D-r, m=D-2r in the auxiliary integer rational carrier. MG's recurrence starts R=M=1, Mprev=0 and accumulates
a_s=(D-s+1)(s+1)R_s M_s, b_s=(D-s+1)s R_s M_(s-1),
V=sum a_s, Q=sum b_s, A=sum [(u-D+s)(u+D-s+2)/(2u(2u+1))](a_s+b_s).
R_(s+1)=R_s(h-s)/(s+1-r), M_(s+1)=M_s(m-s)/(m+s+3).
E=-r(2D+3)(m+2)/(2(2u+1)(4m+2)), Z=-r A+Q+V.
F_h=-3r(3D-4r+1)^2(A+E)Q-32(D-3r+1)Z^2.
All recurrence denominators are units at legal labels (MG/LY); cancellation preserves that property, so vanishing is equivalent to numerator vanishing. The exact rational calculation gives
F_0=160(D+1)^3,
F_1=A1/[8(3D-1)^2],
A1=1350D^6+46125D^5-14442D^4-53890D^3-454D^2+17781D+4554,
F_2=A2/[(D-1)^2(2D-1)^2(3D-4)^2(6D-1)],
A2=2(5D-1)(810D^10+23787D^9-196056D^8+579513D^7-775044D^6+382794D^5+66068D^4-60672D^3+2432D^2+2304D-256).
The exact integer resultant absolute value is
35928588757499024881649528651882097262611893584328454740540794132433385553920000
=2^35*3^22*5^4*29^2*859*284783*259142992220865650861655339168147883244632603.
The two numerators are coprime over Q. Thus simultaneous vanishing at a common d modulo p forces p to divide this resultant; this follows from the Sylvester determinant even if degree drops modulo p. Legal p>d and p>5; p=29,859,284783 are excluded as follows. Exact finite-field gcds are respectively D-6, D-172, D+47980. Since 0<d<p, the only possible d are respectively 6,172,236803. Substitution into r=2d+1-p gives r=-16,-514,188824, all outside [ceil((d+2)/3),floor(d/2)]. Hence simultaneous legal h=1,2 anomalies require p | T, where T=259142992220865650861655339168147883244632603. T is not assumed prime or fully factored. In particular, for p not dividing T, at least one of these adjacent budget observations is nonzero. This is a joint local obstruction, NOT a pointwise theorem that both budgets have witnesses, and does not exclude a root at the other budget. No new mother certification range; 3<=d<=5100 remains MG's author-checked range.

## Exact reproducible calculation (Python/SymPy)
```python
import sympy as S
D=S.symbols('D')
def poly(h):
 r=2*D+2-h; u=D-r; m=D-2*r
 R=M=S.Integer(1); prev=0; V=Q=A=0
 for s in range(h+1):
  a=(D-s+1)*(s+1)*R*M; b=(D-s+1)*s*R*prev
  V+=a; Q+=b; A+=(u-D+s)*(u+D-s+2)/(2*u*(2*u+1))*(a+b)
  if s<h:
   old=M; R=S.cancel(R*(h-s)/(s+1-r)); M=S.cancel(M*(m-s)/(m+s+3)); prev=old
 V,Q,A=map(S.cancel,(V,Q,A))
 E=-r*(2*D+3)*(m+2)/(2*(2*u+1)*(4*m+2)); Z=-r*A+Q+V
 n,den=S.fraction(S.cancel(-3*r*(3*D-4*r+1)**2*(A+E)*Q-32*(D-3*r+1)*Z**2))
 return S.Poly(n,D),S.Poly(den,D)
ps=[poly(h) for h in range(3)]
for h,(p,b) in enumerate(ps): print(h,S.factor(p.as_expr()),S.factor(b.as_expr()))
a,b=ps[1][0],ps[2][0]
assert S.gcd(a,b).degree()==0
R=abs(int(S.resultant(a,b)))
T=259142992220865650861655339168147883244632603
assert R==2**35*3**22*5**4*29**2*859*284783*T
for p in [29,859,284783]:
 print(p,S.gcd(S.Poly(a.as_expr(),D,modulus=p),S.Poly(b.as_expr(),D,modulus=p)).as_expr())
```
Actual outputs: h=0,1,2 degrees 3,6,11; gcd over Q=1; resultant bit length 265; finite-field gcds as above. Initial attempt to symbolically expand through h=8 timed out; no certificate for h>=3 obtained. The reduced h<=2 computation completed; partial factorization and finite-field gcds actually computed. 

## Next
Extend the adjacent-gap resultant method using efficient rational recurrence and primitive polynomial cancellations, and test whether a common-factor-free block yields a useful pointwise root-neighborhood exclusion after combining multiple active primes. Preserve both budget coordinates and exceptional cofactor; do not treat sparse simultaneous anomalies as individual nonvanishing. No independent review or formal Result.
