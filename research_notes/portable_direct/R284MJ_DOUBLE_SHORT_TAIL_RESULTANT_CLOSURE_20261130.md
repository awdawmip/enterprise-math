# R284MJ — Closure of the h=1,2 double short-tail exception

2026-11-30. Author computation, NOT_REVIEWED. Existing informed auxiliary arithmetic lane EM-DIRECT-0C386E / TASK_RESEARCH, RA-B82240E8488EF5A1DA5186C4, original registration r1-20261124-0256-r284gd-session-v1 read SUCCEEDED. No shared CLAIM or Result. Prior owner read r1-20261130-1902-owner-readonly SUCCEEDED, as of 11:04:53 UTC no LEASED entries among 552. Current owner query r1-20261130-1956-owner-readonly initially QUEUED; no ownership mutation.

Frozen source: MI d266ed9a05fdadcb7d0bb7b2cad917d448ad94f2:research_notes/portable_direct/R284MI_TRIPLE_SHORT_TAIL_RESULTANT_CERTIFICATE_20261130.md, blob c7eea596848d9ac7556d4ae6da8c1471d5bac5ac; MH 220cf61aaeec54dae36ad4aa75f6f24de9ad7f5c:research_notes/portable_direct/R284MH_ADJACENT_SHORT_TAIL_RESULTANT_20261130.md and inherited LY/MG observer pins unchanged. Global entry blobs matched immutable main 608f1ea11b2bd132db8e8e1a952799b738e2d9f9; P000 and ACTIVE worldview read. This is ordinary auxiliary integer-polynomial arithmetic, not a native physical experiment.

## Proposition
For every integer d>=4 and prime p>d, p>5, if both labels j=1,2 are legal (r_j=2d+2-p-j, ceil((d+2)/3)<=r_j<=floor(d/2), 0<=j<r_j, and inherited observer/unit-denominator conditions), then F_1(d) and F_2(d) cannot both vanish modulo p. Thus for two adjacent budgets activating these same-p labels, at least one budget is excluded by the inherited nonzero witness. No upper bound on d is imposed.

## Proof and exact evidence
Use MI's reduced numerator/denominator polynomials and resultant. Exact recomputation gives
R=35928588757499024881649528651882097262611893584328454740540794132433385553920000
 =2^35*3^22*5^4*29^2*859*284783*29094331003*8906992643829640658524384602367201.
MH's formerly unsplit T is exactly the product of the last two primes. Their primality is established by the recursive Lucas certificate below, not by probable-prime tests. A common root implies p divides R by the Sylvester identity. The factors 2,3,5 are outside scope. In each of the other five finite fields the monic gcd is linear; because d<p the representative in [0,p-1] is the only possible d. The complete table is:

p | d | r1 | r2 | L | U
29 | 6 | -16 | -17 | 3 | 3
859 | 172 | -514 | -515 | 58 | 86
284783 | 236803 | 188824 | 188823 | 78935 | 118401
29094331003 | 27231362784 | 25368394566 | 25368394565 | 9077120929 | 13615681392
8906992643829640658524384602367201 | 7758377997581905496990371423946308 | 6609763351334170335456358245525416 | 6609763351334170335456358245525415 | 2586125999193968498996790474648770 | 3879188998790952748495185711973154

In the first two rows r1<L; in the other three r1>U. In every case the first label is illegal. This proves the proposition. All denominator residues were also nonzero in the five rows (respectively [21,28], [70,616], [127141,127346], [22180346985,21211578374], [8725208327036315418848156346288840,6107096861463124241511172183404867]).

## Reproduction
Python/SymPy. The generator is identical to MI; the factorization was discovered locally using factorint and GNU factor. The exact Lucas witness conditions were checked for every node using integer modular powers and gcd. For a node n>2, if the already certified primes multiply (with multiplicity) to n-1 and a^(n-1)=1 mod n with gcd(a^((n-1)/q)-1,n)=1 for every distinct q|n-1, then for any prime divisor ell of n the order of a mod ell is n-1; hence ell>=n, so n is prime. The following self-contained checker does not require GNU factor or a primality oracle.

```python
import sympy as S
from sympy.polys.fields import field
from math import gcd, prod
K,D=field('D',S.QQ)
def poly(h):
 r=2*D+2-h; u=D-r; m=D-2*r
 R=M=K.one; prev=K.zero; V=Q=A=K.zero
 for s in range(h+1):
  a=(D-s+1)*(s+1)*R*M; b=(D-s+1)*s*R*prev
  V+=a; Q+=b; A+=(u-D+s)*(u+D-s+2)/(2*u*(2*u+1))*(a+b)
  if s<h:
   old=M; R=R*(h-s)/(s+1-r); M=M*(m-s)/(m+s+3); prev=old
 E=-r*(2*D+3)*(m+2)/(2*(2*u+1)*(4*m+2)); Z=-r*A+Q+V
 f=-3*r*(3*D-4*r+1)**2*(A+E)*Q-32*(D-3*r+1)*Z**2
 n,den=map(lambda p:S.Poly(p.as_expr(),S.Symbol('D')), (f.numer,f.denom))
 l=S.ilcm(n.clear_denoms()[0],den.clear_denoms()[0]);n=n.mul_ground(l);den=den.mul_ground(l)
 c=S.igcd(n.content(),den.content())
 return n.quo_ground(c),den.quo_ground(c)

cert=[(2,([],1)),(3,([2],2)),(5,([2,2],2)),(7,([2,3],3)),(11,([2,5],2)),(13,([2,2,3],2)),(17,([2,2,2,2],3)),(19,([2,3,3],2)),(29,([2,2,7],2)),(37,([2,2,3,3],2)),(43,([2,3,7],3)),(53,([2,2,13],2)),(127,([2,3,3,7],3)),(137,([2,2,2,17],3)),(199,([2,3,3,11],3)),(419,([2,11,19],2)),(491,([2,5,7,7],2)),(797,([2,2,199],2)),(859,([2,3,11,13],2)),(1291,([2,3,5,43],2)),(9461,([2,2,5,11,43],3)),(15619,([2,3,19,137],7)),(23911,([2,3,5,797],6)),(76961,([2,2,2,2,2,5,13,37],3)),(142391,([2,5,29,491],7)),(284783,([2,142391],5)),(19073377,([2,2,2,2,2,3,3,7,9461],5)),(440823197,([2,2,11,419,23911],3)),(6880929089,([2,2,2,2,2,2,11,127,76961],3)),(29094331003,([2,3,11,440823197],2)),(13374061218631,([2,3,3,3,5,7,7,53,19073377],7)),(277495883580896963,([2,1291,15619,6880929089],2)),(8906992643829640658524384602367201,([2,2,2,2,2,3,5,5,13374061218631,277495883580896963],7))]
proved=set()
for n,(fs,a) in cert:
 if n!=2:
  assert set(fs)<=proved and prod(fs)==n-1
  assert pow(a,n-1,n)==1
  assert all(gcd(pow(a,(n-1)//q,n)-1,n)==1 for q in set(fs))
 proved.add(n)
A,B=poly(1),poly(2)
R=abs(int(S.resultant(A[0],B[0])))
factors={2:35,3:22,5:4,29:2,859:1,284783:1,29094331003:1,8906992643829640658524384602367201:1}
assert set(factors)<=proved and prod(p**e for p,e in factors.items())==R
assert 29094331003*8906992643829640658524384602367201==259142992220865650861655339168147883244632603
for p in factors:
 if p<=5:continue
 G=S.gcd(A[0].set_modulus(p),B[0].set_modulus(p))
 assert G.degree()==1
 a,b=map(int,G.all_coeffs());d=(-b*pow(a,-1,p))%p;r=2*d+1-p
 assert int(A[0].eval(d))%p==int(B[0].eval(d))%p==0
 assert all(int(x[1].eval(d))%p for x in [A,B])
 L,U=(d+4)//3,d//2
 assert not (L<=r<=U)
 print(p,d,r,r-1,L,U)
```

Actual local computation reconstructed both polynomials, the complete resultant, the five linear gcds, residues and legality failures. The recursive generator verified all 33 Lucas nodes. The finite certificate covers unbounded d by elimination, not by scanning a bounded d interval.

## Remaining
No new mother-equation finite scan. The inherited author-checked range 3<=d<=5100 remains unchanged. Next: for other adjacent pairs, remove factors proven irrelevant by legality, or derive uniform common-root exclusion using the recurrence; ultimately use multiple primes at the SAME budget. Adjacent-budget nonzero disjunction is not a single-budget proof.
