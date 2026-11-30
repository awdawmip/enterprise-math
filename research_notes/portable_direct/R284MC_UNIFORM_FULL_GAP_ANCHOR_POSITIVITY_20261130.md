# R284MC — Uniform full-gap opposite-pole positivity and valuation capacity

2026-11-30. Author proof, exact rational author computation, NOT_REVIEWED. Informed independent arithmetic continuation (not native geometry/BRC execution). No formal Task binding or RUN; own existing registration recovered via r1-20261130-1200-recovery-read (MCP-8cd6c4fa26b9459d923ff73ba0082220, RA-B82240E8488EF5A1DA5186C4, EM-DIRECT-0C386E). Owner query r1-20261130-1200-leased-read last observed WAITING_RESOURCE / EVENT_READ_CONTROL_BUSY, same read-only ID, not authority. No claim or owner mutation. Global canonical entry blobs verified at 815f9f98fdc8dbbe78c5f5e56e838a7d30004b59; P000 V4, ACTIVE worldview, Source foundation projection, portable research and current method consulted. Keep frozen science pins: MB 0eeb9d5de556a13c4e940675accb3057449a71cd:research_notes/portable_direct/R284MB_OPPOSITE_POLE_ANCHOR_AND_STREAMING_JETS_20261130.md; MA 4466d2d4d207a9e28c5df5c28a3a57cd06d2dbcd:research_notes/portable_direct/R284MA_POINTWISE_SHORT_TAIL_CAPACITY_AND_SINGULAR_JETS_20261130.md; LZ 2d92c3805412d63635991104d36d6591fad7b2cd, LY 6d9a455c60662f43b08232e3c07a1ace8ce1da04 as linked there. Inherited author-level evidence, not independent acceptance.

## 1. Theorem
For integers d>=16000, 1<=h<=floor(d/2), the exact auxiliary rational F_h(d) of MA is strictly positive, and 0<|P_h(d)|<=(100d)^(4h+11), with P_h=B_h^2 F_h as in LZ. Thus the MB opposite-pole anchor and fixed-(d,h) valuation-weighted capacity extend from h<=d/100 to the entire legal subrough band (h<r<=d/2) for d>=16000. The statement at h=d/2 concerns the auxiliary value only. No mother-root exclusion is claimed.

Define R=2d+2-h, U=R-d, M=2R-d, t=h/d, a=2-t, b=1-t, x=t/a, rho=3/5. The short-tail ratios T_0=N_0=1, N_-1=0 are T_(s+1)/T_s=-(h-s)/(R-1-s), N_(s+1)/N_s=(M+s)/(M-s-3) for s<h (zero T beyond h). Let
  a_s=(d-s+1)(s+1)T_s N_s,
  b_s=(d-s+1)s T_s N_(s-1),
  w_s=-(R-s)(h-s)/(2U(2U-1)).
Then V=sum a_s, Q=sum b_s, A=sum w_s(a_s+b_s), E=R(2d+3)(M-2)/(2(2U-1)(4M-2)). All sums s=0..h. This is precisely MA's rational auxiliary evaluation, not an assignment of the legal r to R.

## 2. Uniform signed convolution estimate
For d>=100, 0<=j<h, alpha_j=(h-j)/(R-1-j)<=1/3 and beta_j=(M+j)/(M-j-3)<= (2.5d+4)/(1.5d+1)<1.69. The second inequality follows by monotonicity in M and j, using M>=2d+4, j<=d/2. Hence alpha_j beta_j<rho. Set alpha_j and alpha_j beta_j to zero for j>=h; no beta beyond h is needed. For j<h, R-1-j>=d, M-j-3>=1.5d+1; direct subtraction gives |alpha_j-x|<=2(j+1)/d, |beta_j-1|<=2(j+1)/d, whence |alpha_j beta_j-x|<=3(j+1)/d. For j>=h the extended zero factors satisfy the same bound since x<=h/d<=j/d.

For s>=1 the signed products T_s N_s and T_s N_(s-1) have sign (-1)^s and magnitude <=rho^s; the latter uses alpha_(s-1) in the last factor instead of alpha_(s-1) beta_(s-1). Both products are extended by zero for s>h. Telescoping the product against (-x)^s bounds either absolute difference by
    L_s/d,   L_s=(3/2)s(s+1)rho^(s-1).
At s=0 use T_0 N_0=1 and b_0=0. Keep the signs: the limiting sums are
  V/d -> (1+x)^(-2),
  Q/d -> -x/(1+x)^2,
  (V+Q)/d -> (1-x)/(1+x)^2.
Here and below arrows are uniform errors O(1/d), not fixed-t assumptions. In fact the combined absolute error of V/d and Q/d is <= (S1+S2)/d, where
  S1=sum_(s>=1)(2s+1)L_s=1125/2,
  S2=sum_(s>=0)(2s+1)(s+1)rho^s=175/4,
so S1+S2=2425/4. These follow by differentiating the geometric series. The second sum accounts for (d-s+1)/d versus 1 on nonzero terms. Extension by zero handles h small and the moving upper endpoint.

Set w=-at/(4b^2). For s<=h, |w_s-w|<=20(s+1)/d: write numerator as (a+(2-s)/d)(t-s/d), denominator as 4b^2+14b/d+12/d^2; numerator difference <=3(s+1)/d, denominator difference <=15/d, both denominators >=1, and at<=3/4. Also |w|<=3/4, (d-s+1)/d<=101/100. Therefore
  |A/d - w(1-x)/(1+x)^2|
    <= [(3/4)(2425/4)+(101/100)20(175/4)]/d
    = (21415/16)/d <1340/d.
Simplify the limiting value to -t(2-t)^2/[8(1-t)].

For E/d use three factors (R/d), (2+3/d)/(2(2U/d-1/d)), (M/d-2/d)/(4M/d-2/d). Their limiting expressions are a,1/(2b),1/4, with respective errors <=2/d, <=1.5/d, <=.2/d. Their magnitudes are <=2.02,1,1/4. Telescoping gives |E/d-a/(8b)|<=10/d. Consequently
    |(A+E)/d - (2-t)(1-t)/8| <=1350/d.
The limiting margin is >=3/32 throughout t in [0,1/2]. At d>=16000, the error is <=0.084375 <3/32, so A+E>0.

## 3. Q sign and anchor height
The first nonzero term b_1=-dh/(R-1) is strictly negative. For 1<=s<h the ratio |b_(s+1)/b_s|=(d-s)/(d-s+1)*(s+1)/s*alpha_s*beta_(s-1). For s=1 this is <=2/3*M/(M-3)<1; for s>=2 it is <=(3/2)rho=.9 because beta is increasing in j. Thus alternating decreasing magnitudes give Q<0 (including h=1). MA's exact formula
  F_h(d)=-3R(3d-4R+1)^2(A+E)Q-32(d-3R+1)(-RA+Q+V)^2
has strictly positive first term and nonnegative second (R>=1.5d+2). Hence F_h>0.

Crude geometric bounds for d>=100 give |V|<7d, |Q|<4d, |w_s|<2, |A|<21d, 0<E<d, |-RA+Q+V|<44d^2. Also R<=2.02d and |3d-4R+1|, |d-3R+1|<=5.1d. The triangle bound on F_h is <(100d)^5. Every one of the 2h+3 scalar factors of B_h is bounded by 100d, giving the stated height. All denominators are nonzero. No full-jet body terms are discarded: positivity is at MB's exact opposite-pole anchor only.

By MB's exact identity H(-p)=(U_d^o(-p))^2 F_h(d) and unit denominator/anchor conditions from LZ/MB, each legal p has e_p=v_p(P_h(d)), finite. For each fixed d>=16000 and h in the entire legal band,
   sum_(legal p) e_p <= log |P_h(d)| / log d <= (4h+11)(1+log(100)/log d) <=8h+22.
At precision p^(e_p+1) the MB normalized polynomial has at most e_p legal cofactors; uniform p^(8h+23) gives total unresolved (p,k) incidences <=8h+22. Summing h<=H<=floor(d/2) gives <=4H^2+26H (restrict to legal h; h=0 has LY direct nonzero). The adaptive precision can use the exact anchor valuation; no uniform small-order guarantee for all h is proved. Full legal-band capacity grows quadratically, so this alone does not imply root exclusion. The actual mother certificate d<=5000 is unchanged.

## 4. Exact author computation (new auxiliary domain)
Executed the following Python Fraction script. All sign assertions and error inequalities exact, printed decimals only descriptive. Finite exhaustion d=4..160, 1<=h<=floor(d/2), plus 21 explicit larger sample pairs; not a full scan of d=161..15999. These values are auxiliary anchors, not mother-budget positions. Code exactly as executed:
~~~python
from fractions import Fraction as F

def evaluate(d,h):
    R=2*d+2-h; u=d-R; m=d-2*R
    T=M=F(1); prev=F(0); V=Q=A=F(0)
    for s in range(h+1):
        a=(d-s+1)*(s+1)*T*M; b=(d-s+1)*s*T*prev
        V+=a; Q+=b; A+=F((u-d+s)*(u+d-s+2),2*u*(2*u+1))*(a+b)
        if s<h:
            T*=F(h-s,s+1-R); prev,M=M,M*F(m-s,m+s+3)
    E=F(-R*(2*d+3)*(m+2),2*(2*u+1)*(4*m+2))
    return V,Q,A,E

if __name__=='__main__':
    pairs=[(d,h) for d in range(4,161) for h in range(1,d//2+1)]
    pairs += [(d,h) for d in (256,512,1024) for h in sorted({1,d//100,d//10,d//4,d//3,d//2-1,d//2})]
    min_margin=None; maxerr=F(0)
    for d,h in pairs:
        V,Q,A,E=evaluate(d,h)
        assert Q<0 and A+E>0
        t=F(h,d); a=2-t; b=1-t
        limit=a*b/8
        margin=(A+E)/d
        if min_margin is None or margin<min_margin[0]:min_margin=(margin,d,h)
        maxerr=max(maxerr,abs(margin-limit)*d)
        if d>=100: assert abs(margin-limit)<=F(1350,d)
    print('pairs',len(pairs),'full_d',4,160,'large_samples',21)
    print('minimum margin',float(min_margin[0]),'d,h',min_margin[1:])
    print('max scaled error',float(maxerr),'exact below 1',maxerr<1)
    for d in (100,256,512,1024):
        h=d//2; V,Q,A,E=evaluate(d,h)
        print('half-gap',d,'Q/d',float(Q/d),'(A+E)/d',float((A+E)/d))
~~~
Actual stdout:
~~~
pairs 6419 full_d 4 160 large_samples 21
minimum margin 0.09382057291203268 d,h (1024, 512)
max scaled error 0.12475591895055516 exact below 1 True
half-gap 100 Q/d -0.1875545801945008 (A+E)/d 0.094472729135039
half-gap 256 Q/d -0.18751764779061214 (A+E)/d 0.09403230212799861
half-gap 512 Q/d -0.18750822836559589 (A+E)/d 0.09389114770941627
half-gap 1024 Q/d -0.18750396465617533 (A+E)/d 0.09382057291203268
~~~

## 5. Next
The enlarged anchor range removes the h<=d/100 positivity restriction asymptotically. For a fixed q use actual h=2d-r+2-p and p|q+2d+2-h; seek a localized weighted bound on activated anchor valuations, or complementary observer for q with no suitable prime. Do not substitute global capacity for pointwise activation. An optional refinement is a sharper uniform explicit margin bound to close d=161..15999; no need to repeat old MB higher-jet scans. Preserve independent review pending and P000 scope.
