# R284LL — Fixed-gap modular primitivity through j=8 and rank-one counterexamples

2026-11-29. Author exact symbolic calculation and proof using frozen LH observer, NOT_REVIEWED. Auxiliary arithmetic only, not native X6 attribution. Own existing research activity EM-DIRECT-0C386E / TASK_RESEARCH / MCP-8cd6c4fa26b9459d923ff73ba0082220 / RA-B82240E8488EF5A1DA5186C4. Original registration r1-20261124-0256-r284gd-session-v1 SUCCEEDED; r1-20261129-1900-recover returned original own registration metadata and no RUN. LEASED query r1-20261129-1900-owners SUCCEEDED, 550 tasks, empty LEASED filter, as_of 2026-11-29T10:59:28.842673Z, snapshot INV-f8800df853ed434458dc9a96b4edbec2, Source 315ac54fbf444f909df2eedfb828c68d0b1909a8. No shared task or protected execution mutation. Global main 4093bb7bfe0d466f1d497014022ba2dab31f4ad6 entries checked; P000 V4 projection matches canonical blob, Source V5, ACTIVE worldview, joint observer, residual, portable and current research method read. Frozen scientific inputs: LK bf544e7790aaf7d5a0b3148ed82a58151b95a766; LJ 076cf1bae13d18d33261cbb29ffa2528724c6efe; LH 425f7d99a96f3b1f8e164ec66618f8c0a8ab6413 (exact prefix and observer); LD fd82f610a40ba5249e5d5d5da05d6e58ba6bae99 (jet, local obstruction, rough-prime mass). Their source paths are in their notes and the existing Activity; frozen pins unchanged. This note reconstructs and preserves the preceding unsaved j=2 conclusion and determinant observation from the pinned LH formulas, then extends them; it does not assert recovery of unavailable previous execution artifacts. No rerun of positive-budget d<=5000 bridge.

## 1. Fixed-gap modular primitivity theorem

For every integer m>=0, 2<=j<=8, put d=3m+2j, r=m+j, Y=2d+2=6m+4j+2. For every prime p>Y, the full LH quadratic S_{d,r}(X) is not the zero polynomial in F_p[X]. Consequently the corresponding observer allows at most two residue classes of the shared initial coordinate X0, because the LI/LJ exact transport between X and X0 is a unit coordinate change at p. This is nonzero as a polynomial, not nonzero at its actual factorial coordinate.

Proof. Use exact LH prefix formula with full endpoint E: W=A+E, Z=-r A+Q+V,
S=-3r(5m+2j+1)^2 W Q+32(j-1) Z^2. In the symbolic computation write S=N(m,X)/D(m), N=A2(m)X^2+A1(m)X+A0(m), with integer polynomial coefficients. The frozen LH unsimplified formula has only p-unit denominators for p>Y; the displayed simplified denominators below also have this property. Divide the coefficient triple by its polynomial gcd g in Z[m]. For j=2 g=1; for j=3,...,8 g=m+1. Both are p-units for every admissible m,p. Write the quotients a,b,c.

Define R as the absolute gcd of the six integer resultants Res(a,b), Res(a,c), Res(b,c), Res(a,b+c), Res(b,a+c), Res(c,a+b). If all three coefficients vanish at m modulo p, all six resultants are divisible by p (the Sylvester determinant or its Bezout identity vanishes at a common root, including when degrees drop modulo p). Hence p must occur in the exact factorization of R. Since p>6m+4j+2, p>4j+2 and m<p. For each prime divisor p>4j+2 compute h=gcd(a,b,c) in F_p[m] and all its linear roots in [0,p). Check p>6m+4j+2 at each root. The computed table has no admissible root. This proves the theorem for the entire unbounded m range, not merely samples. The code below preserves all labels and the full observer, and reproduces the factorization/gcd/root test.

Executed SymPy exact output; primes p<=4j+2 are automatically excluded. R factorizations (p^e, omitted exponent=1):
- j=2: 2^132 3^72 5^25 7^6 41 1811.
- j=3: 2^256 3^119 5^45 7^3 11^2 23^2 193 211 499 33377.
- j=4: 2^356 3^190 5^50 7^34 11^5 13^8 23 29 67 149 173 3863 2966351.
- j=5: 2^558 3^274 5^112 7^37 11^3 13^7 17^6 23 43^2 107 5227 7253 12007 28859 1487917.
- j=6: 2^609 3^301 5^159 7^61 11^35 13^9 17 19^2 37 67 103 227 419 421 1483 3299 11927 55631347.
- j=7: 2^1030 3^449 5^228 7^103 11^26 13^39 17^9 19^5 43^4 157 193 277 367^3 1229 2687 8053 14887^2 292081 9756979 871231 52366871.
- j=8: 2^1034 3^495 5^237 7^153 11^67 13^30 17^13 19^16 23 29^7 61 97 113 199 571^2 1013 1487 1901 66467 9733 9391 458719 45271823 10162553.

The earlier unsaved j=2 resultant summary used a different resultant collection or normalization; the current explicitly defined six-resultant computation gives exponents 132,72,25,6 on 2,3,5,7, with identical exceptional prime support 41 and 1811. Use this exact current computation rather than silently identifying the integers.

All large-prime common-root lists (p:m residues; each row has no residue satisfying p>6m+4j+2):
- j=2: 41:33; 1811:1206.
- j=3: 23:21; 193:94; 211:103; 499:331; 33377:5561.
- j=4: 23:13; 29:17; 67:54; 149:23; 173:85; 3863:3861; 2966351:2471957.
- j=5: 23:5; 43:39; 107:104; 5227:2612; 7253:6042; 12007:8002; 28859:19237; 1487917:1239928.
- j=6: 37:34; 67:42; 103:83; 227:148; 419:67; 421:418; 1483:1233; 3299:1097; 11927:5962; 55631347:9271888.
- j=7: 43:40 (double root); 157:101; 193:95; 277:273; 367:361,182; 1229:406; 2687:445; 8053:1339; 14887:14881; 292081:48677; 9756979:8130812; 871231:435613; 52366871:34911244.
- j=8: 61:47; 97:13; 113:55; 199:62; 571:564; 1013:334; 1487:741; 1901:630; 66467:11074; 9733:4865; 9391:9387; 458719:229357; 45271823:37726515; 10162553:6775032.

59 distinct (j,p) tests and 60 distinct (j,p,m) residues, zero admissible. All these prime factors are small enough for elementary trial-division primality verification (largest 55,631,347). Primitive coefficient degrees for j=2..8: (14,14,13),(19,18,17),(25,24,23),(29,28,27),(31,30,29),(39,38,37),(41,40,39).

Scope: at fixed d the j congruence is j=2d mod 3, so this gives only 2 or 3 early fibers, not linear many. The LD total rough prime mass on all I_d cannot be assigned to these fixed gaps without additional evidence. LK global good-prime mass condition and unbounded isolated-root exclusion remain open.

## 2. Rank criterion and exact counterexamples to the stronger route

For any admissible m,j,p, both scalar factors alpha=-3r(5m+2j+1)^2 and beta=32(j-1) are units modulo p. Regard Q,W,Z as homogeneous linear forms in two formal coordinates (constant term times T and coefficient times X); their dehomogenization at T=1 is the exact LH observer. If alpha WQ+beta Z^2 is the zero binary quadratic, the row rank of the three linear forms is at most one. Indeed if Q=0 then Z=0 and W arbitrary. Otherwise a linear form Q divides Z^2 in F_p[T,X], hence Q divides Z, Z=zQ for some z, and then W=-(beta/alpha)z^2 Q. In particular rank two is sufficient for nonzero S. Conversely rank one is NOT sufficient for zero S: if W=wL,Q=qL,Z=zL, the exact remaining scalar obstruction is alpha wq+beta z^2. Rank zero gives zero S. This gives the full rank-one criterion, valid for any field of admissible odd characteristic.

The following exact examples disprove uniform rank two (and hence the stronger universal Q,Z independence strategy); coefficients are (constant,linear), S=(constant,linear,quadratic), all modulo p. Every example satisfies p>2d+2. Every full quadratic and its actual evaluation remain nonzero:
m,j,p | d,r | Q | W | Z | S | actual X | S(actual X)
189,4,1153 | 575,193 | (535,602) | (1129,751) | (1029,229) | (632,418,330) | 413 | 932
72,6,607 | 228,78 | (239,587) | (101,276) | (232,39) | (232,78,365) | 434 | 605
6,7,67 | 32,13 | (34,52) | (19,33) | (49,4) | (2,14,58) | 43 | 43
40,7,271 | 134,47 | (229,175) | (121,83) | (67,37) | (36,242,83) | 38 | 88
All three pairwise determinants vanish in each case (direct integer modular check); Q nonzero. The first example is even compatible with a legal rough-coordinate condition: q=264997 satisfies 4d^2/5<=q<=4d^2/3 and q+r=230*1153. It is not a counterexample to nonzero S or to the integer exclusion theorem; it refutes the intermediate proposed rank-two proof route. No assertion that this q is an actual root-adjacent candidate. For j=2 the preceding determinant formula is also reconstructed:
det(Q,Z)=-(m+2)^2(270m^5+2121m^4+7195m^3+12704m^2+11337m+4025)/[12(3m+4)(3m+5)(4m+5)(6m+7)].
It is nonzero over Q for m>=0; rational nonzero does not guarantee modular independence. The determinant-only approach must retain the rank-one scalar residual, as required by BRC joint-observer fidelity.

## 3. Reproduction

The first part below is extracted verbatim from frozen LH (its independent product derivative cross-check is in that source); the new part performs the resultant classification and rank counterexample checks. The exact resultant/gcd runs for j=2..8 and the four concrete rank counterexamples were executed in this turn. The extra certificate assertions (trial division of factors and multiplication) are included for convenient independent rerun. No independent reviewer or theorem admission is claimed.

```python
import sympy as s
from math import factorial,comb
from fractions import Fraction as F
m,b,X=s.symbols('m b X')
def rf(a,n): return s.prod(a+i for i in range(n))
def ff(a,n): return s.prod(a-i for i in range(n))
def obs(j):
 U=2*m+j+1; M=m+1; u=U-1;r=m+j;d=3*m+2*j;J=2*u*(2*u+1)
 BU=s.cancel(rf(U+1,j-2)/ff(U,j-1))
 def branch(L,K,g,mu,first,weighted):
  T=2*L+2*K+g; z=b-L; w=2*L+K+g-b; t=z if first else w
  poly=z*w*rf(2*L-b+1,g-1)*((U**2-t*t)/J if weighted else 1)
  vals=[s.expand(poly.subs(b,i)) for i in range(g+4 if weighted else g+2)]
  cs=[]
  while vals:
   cs.append(vals[0]/factorial(len(cs)))
   vals=[s.expand(v1-v0) for v0,v1 in zip(vals,vals[1:])]
  def H(B):return s.factor(sum(c*ff(B,k)*(T-B)/(T-k) for k,c in enumerate(cs)))
  upper=H(2*L)/rf(2*K+1,g)
  scale=BU*(-1)**(j+1) if first else X
  if g==j:scale*=(L+j-1)/(L+j-1+2*K+1)
  return s.factor(mu*(-1)**(g-1)*(upper-H(L)*scale/rf(L+1,g-1)))
 def conv(g,w):return s.factor(branch(U,M,g,2,True,w)+branch(M,U,g,1,False,w))
 V=conv(j,False);Q=conv(j-1,False);A=s.factor(conv(j,True)+conv(j-1,True))
 E=s.factor(X*(-1)**j*M/(M+1)*(-r)*(2*d+3)*(m+2)/(2*(2*u+1)*(4*m+2)))
 Z=-r*A+Q+V;S=s.factor(-3*r*(5*m+2*j+1)**2*(A+E)*Q+32*(j-1)*Z**2)
 return V,Q,A,E,S
from math import prod,isqrt
def prime_trial(p):
 return p>=2 and all(p%k for k in range(2,isqrt(p)+1))
def classify(j):
 V,Q,A,E,S=obs(j);num,den=s.fraction(S)
 cs=[s.Poly(c,m,domain=s.ZZ) for c in s.Poly(num,X).all_coeffs()]
 g=s.gcd(s.gcd(cs[0],cs[1]),cs[2])
 assert g.as_expr()==(1 if j==2 else m+1)
 a,b,c=[v.exquo(g) for v in cs]
 R=abs(int(s.gcd_list([s.resultant(a,b),s.resultant(a,c),s.resultant(b,c),s.resultant(a,b+c),s.resultant(b,a+c),s.resultant(c,a+b)])))
 factors=s.factorint(R)
 assert R==prod(int(p)**int(e) for p,e in factors.items())
 assert all(prime_trial(int(p)) for p in factors)
 print('J',j,'den',s.factor(den),'common',g.as_expr(),'degrees',[z.degree() for z in (a,b,c)],'resultant',factors)
 rows=[]
 for p in factors:
  p=int(p)
  if p<=4*j+2: continue
  h=s.gcd(s.gcd(s.Poly(a,m,modulus=p),s.Poly(b,m,modulus=p)),s.Poly(c,m,modulus=p))
  assert not h.is_zero
  roots=[]
  for factor,e in s.factor_list(h)[1]:
   if factor.degree()==1:
    aa,bb=map(int,factor.all_coeffs())
    roots.append((-bb*pow(aa,-1,p))%p)
  good=[n for n in roots if p>6*n+4*j+2]
  assert not good
  rows.append((p,str(h.as_expr()),roots,good))
 print('ROOTS',rows)
 return rows
def rank_examples():
 for n,j,p in [(189,4,1153),(72,6,607),(6,7,67),(40,7,271)]:
  V,Q,A,E,S=obs(j);W=A+E;Z=-(m+j)*A+Q+V;d=3*n+2*j;r=n+j
  assert p>2*d+2 and prime_trial(p)
  def mod(x):
   x=s.Rational(x);return int(x.p)%p*pow(int(x.q),-1,p)%p
  rows={}
  for name,f in [('Q',Q),('W',W),('Z',Z),('S',S)]:
   pol=s.Poly(f.subs(m,n),X);rows[name]=[mod(pol.nth(i)) for i in range(3 if name=='S' else 2)]
  assert any(rows['Q']) and any(rows['S'])
  for u,v in [('Q','W'),('Q','Z'),('W','Z')]:
   assert (rows[u][0]*rows[v][1]-rows[u][1]*rows[v][0])%p==0
  M=n+1;U=2*n+j+1;x=M+j-1;y=2*U+1
  xv=mod(s.Rational((-1)**M*comb(2*M,M),x*comb(x+y-1,x)))
  val=sum(v*xv**i for i,v in enumerate(rows['S']))%p
  assert val
  print(n,j,p,d,r,rows,'X',xv,'eval',val)
if __name__=='__main__':
 rows=[classify(j) for j in range(2,9)]
 assert sum(map(len,rows))==59
 assert sum(len(r[2]) for row in rows for r in row)==60
 rank_examples()
```

## Next
Use rank-two as a sufficient filter but retain the rank-one scalar check. Seek a uniform all-gap primitivity argument (or classify genuine rank-one scalar cancellations), rather than assuming that every labeled prime sees independent forms. Resultant certificates for more fixed gaps alone do not yield the needed linear good-prime population; prioritize a variable-gap proof or exact counterexample. Retain the existing finite positive-budget bridge unchanged. Status: author proof and computation, NOT_REVIEWED.
