# EC49: exact local multiplicative Fourier cost and smoothed conditional prime window

Author: EM-DIRECT-780BBE. Independent portable research, author proof and exact integer checks, NOT_REVIEWED. Mother OBJ-RH-APPLICATIONS-WEIGHTED-20261122. Activity RA-0ABD84561C86E53067DB0322. Date 2026-12-02 UTC. No formal CLAIM, Result or independent review is asserted. Frozen science BRC16943 unchanged.

## Sources and predecessor

- Task publication TP2-DB171770183E82051548; frozen taskbook 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RS-EC49-PRIME-DENOMINATOR-FAMILY-20261122.md.
- EC49FWS, 95507f064ee46910b32e26d1c49e6df4a05b84fc:research_notes/portable_direct/EC49FWS_FAREY_ONE_HOLE_FIBER_OBSERVER_THEOREM.md. Its frozen predicate and canonical rephase, not a replacement predicate. Reference checker 74af8b239c1afaed5882e117d7283ed0649fe19e:research_notes/portable_direct/EC49FWS_FAREY_FACTOR_PROBE_VERIFY.py (read, not executed).
- Latest saved predecessor, EM-ENTERPRISE-9C9163, 095c38de8193fc2067505bcedb00f58fd01bc1d2:research_notes/portable_direct/EC49_ONHOUR_PRIME_DENOMINATOR_CRT_20261202_6d93143b.md, blob 51cd781e9a0eb04d46fe840ab849a4a23b62cfb1; its density, local reduction, extension of characters from kernel and Fourier product formula are reused at author-proof status, not asserted independently reviewed.
- Classical analytic input: Dirichlet L-function smoothed explicit formula and zero counting under GRH. Related public prior art: Dudek, Grenie, Molteni, Explicit short intervals for primes in arithmetic progressions on GRH, International Journal of Number Theory 15 (2019), 825–862, arXiv:1606.08616. We claim a specialized weighted consequence, not a new general prime-in-AP theorem or a proof of GRH.

## 1. Local exact Fourier norm

For coprime integers 0<a<b, the frozen left branch is bh-ad=-1, d=h+n. Let Q=110b and w be the indicator on the units modulo Q of the admissible denominator residues on that branch. Its mean is delta. Set G=(Z/QZ)^*, and F(w)=sum over characters of absolute normalized Fourier coefficients. The predecessor established that w is supported on a coset of the kernel of G -> (Z/bZ)^* and F(w)=F10 F11, delta=rho10 rho11/phi(b), with rho10 in [1/2,3/4]. The 11 factor is full or a one-hole set on a local kernel of order 10 or 11; F11=1 when full, otherwise 2 rho11. Hence F11<=20/11 and F11/rho11<=2.

For unit d the P10 slope predicate reduces to u=h/d modulo 5 lying in A_e, A_0={0,1,4}, A_1={0,2,4}, where e=h mod 2 and n has opposite parity. For odd b, e=a+1 mod 2 is fixed. For even b, the parity kernel of order two toggles e. Indeed changing the denominator by a unit times 2^v, v=v_2(b), changes (ad-1)/b by an odd integer. The local parity coordinate is independent of the 5 coordinate by CRT.

When 5 does not divide b, put r=a/b mod 5, z=d^{-1}/b mod 5; then u=r-z and z runs through F5^*. Passing to z from the multiplicative denominator coset is a translation and group inversion, which preserves absolute Fourier coefficients. In generator-2 order z=(1,2,4,3), the row is v_e(j)=1_{A_e}(r-2^j). The group is C4 for odd b and C2 x C4 for even b. Write F10 as the sum of absolute unnormalized DFT entries divided by the group size.

For odd b the exact squared DFT lists are:
- opposite two-point pair: (4,0,4,0), F10=1;
- adjacent two-point pair: (4,2,0,2), F10=(1+sqrt(2))/2;
- three-point set: (9,1,1,1), F10=3/2.
The pairs of types for (e=0,e=1) at r=0,1,2,3,4 are respectively (opposite,adjacent), (adjacent,three), (three,opposite), (three,three), (adjacent,adjacent).

For even b and 5 not dividing b, the exact table (character order s=0,1; k=0,1,2,3) is:

|r|Squared DFT entries|rho10|F10|
|---|---|---|---|
|0|16,2,4,2,0,2,4,2|1/2|1+sqrt(2)/2|
|1|25,5,1,5,1,1,1,1|5/8|(5+sqrt(5))/4|
|2|25,1,9,1,1,1,1,1|5/8|7/4|
|3|36,2,0,2,0,2,4,2|3/4|1+sqrt(2)/2|
|4|16,4,0,4,0,4,0,4|1/2|3/2|

When 5 divides b, v=v_5(b)>=1, the local multiplicative kernel is C5 with representatives 1+j5^v. Here d mod 5 is fixed and u=(ad-1)/(bd) mod 5 varies affinely and bijectively in j: the difference in h is a times a unit times j modulo 5. The slope and translation of this affine map are common to both parity rows; CRT permits the other prime coordinates to be held fixed. Absolute Fourier norm is invariant under this common affine reparameterization of C5. For odd b either A_e is the complement of two points, giving F10=(3+2sqrt(5))/5, rho10=3/5 (a nontrivial Fourier coefficient is the negative of the two missing roots; their absolute values sum to 2sqrt(5)). For even b the rows have sum (2,1,1,0,2) and difference (0,1,-1,0,0), with zero-frequency values 6 and 0. At nontrivial fifth roots t the sum polynomial is 1+t^4-t^3, squared modulus 3-t^2-t^3; the difference polynomial t-t^2 has squared modulus 2-t-t^{-1}. Thus rho10=3/5 and
T=F10=(3+sqrt(7+2sqrt(11))+sqrt(5+2sqrt(5)))/5.
This follows by pairing the two square roots of (7+/-sqrt(5))/2 and (5+/-sqrt(5))/2, respectively.

The exact global sharp bounds are
F(w) <= 20T/11,
F(w)/(phi(b) delta) <= 4+2sqrt(2).
For the first, T exceeds 1.92 (the two radicals exceed 3.6 and 3), while all other listed F10 are below 1.82; equality at a/b=1/110, where both 2 and 5 divide b and the 11 kernel is a one-hole C11. For the second, the table and single rows give max F10/rho10=2+sqrt(2) in the even, 5-nondivisible r=0 case. In particular T<2 by bounding its radicals above by 15/4 and 13/4, hence T/(3/5)<10/3<2+sqrt(2). Equality at a/b=5/8 (r=0, even b, and a!=10b mod 11 gives the one-hole 11 factor). These are sharp uniform constants over the stated frozen anchor family, not just empirical maxima.

## 2. Smoothed weighted prime window under Dirichlet GRH

Assume GRH for all primitive Dirichlet L-functions used by the characters modulo Q, including zeta for the principal character. Take x>=4, 1<=l<=x/2. Put f(t)=(1-|t-x|/l)_+. Its entire Mellin transform is
M(s)=((x+l)^(s+1)-2x^(s+1)+(x-l)^(s+1))/(l*s*(s+1)),
with removable values at s=0,-1, and M(1)=l. This follows by integration on each linear half. On Re s=1/2, integral and second-difference forms yield
|M(1/2+i gamma)| <= C min(l/sqrt(x), x^(3/2)/(l*(1+gamma^2))).
For a primitive character of conductor q the smoothed explicit formula gives
sum_n Lambda(n)chi(n) f(n)=1_{chi principal} l - sum_rho M(rho) + O(1).
Here the trivial zeros are included in the error: for real s<=0 their Mellin values are bounded by l (x-l)^(s-1), a geometric sum over the nonpositive integers. Equivalently the formula follows by shifting the Mellin integral of -L'/L; the compactly supported piecewise linear weight has quadratic vertical decay. The zeros are counted with multiplicity; the standard bound N_q(T) <= C (T+1) log(q(T+2)) (q=1 for zeta) suffices. Splitting at Y=x/l>=2, the low zero contribution is O(sqrt(x) log(q(Y+2))) and the high zero contribution is bounded by the same quantity by dyadic summation of (1+gamma^2)^(-1) N_q. Thus the error is O(sqrt(x) log(q(2+x/l))). Constants are absolute, not explicitly optimized here.

For imprimitive characters modulo Q, removing prime powers at primes dividing Q costs O(omega(Q) log(2x)), which is absorbed in O(sqrt(x) log(Q(2+x/l))). Expand w in its normalized character series. The principal term is delta*l, and the error is multiplied by F(w). Remove all prime powers of exponent >=2 using Chebyshev's bound O(sqrt(x)) for their total Lambda mass up to 2x (higher exponents contribute O(x^(1/3) log x)). Since w is a nonempty indicator, F(w)>=1. We obtain
sum_p (log p) w(p) f(p) = delta*l + O(F(w) sqrt(x) log(Q(2+x/l))).
This is a conditional weighted estimate; the actual external zero-count/explicit-formula constants have not been numerically audited.

Using the sharp normalized ratio, positivity follows whenever l >= C' phi(b) sqrt(x) log(Q(2+x/l)), with C' sufficiently large absolute. For an upper bound H, choose x=H-l and l=C'' phi(b) sqrt(H) log(QH). For sufficiently large H, phi(b) log(QH)=o(sqrt(H)) and b<H/2 ensure l<H/4. Then there is an admissible prime p in (H-2l,H), so p>H/2>b. In particular the simpler sufficient range b=o(sqrt(H)/log H) holds with Q=110b. It replaces the previous cumulative-error sufficient range b=o(sqrt(H)/log^2 H), saving one logarithm. The gap to the anchor for the largest admissible prime denominator is 1/(bp), hence
gap=1/(bH)+O(phi(b) log(QH)/(b H^(3/2))).
Among certified left-side fractions with prime denominator <=H, determinant magnitude >=2 gives gap >=2/(bH), worse than this p>H/2 determinant-one candidate. The estimate therefore applies to the nearest such fraction, with positive numerator and complementary numerator ensured by p>b. The proof uses only the unit denominator residue predicate and frozen signed left branch, not an altered observer. No finite numeric onset or unconditional short-window assertion is made. Fixed-b asymptotic density from Dirichlet PNT remains unchanged.

## 3. Reproducible exact author checks (JavaScript; no floating-point evidence needed)

The following code was run in code mode. It produces all 80 squared C4 or C2 x C4 Fourier coefficients using exact small integers (40+40), and four exact C5 circular autocorrelations (20 integer entries). These are finite checks of the local tables and identities, not an independent review or a numerical test of GRH.

    const mod=(n,m)=>(n%m+m)%m;
    const A=[[0,1,4],[0,2,4]],z=[1,2,4,3];
    const dft=(rows)=>{let out=[];for(let s=0;s<rows.length;s++)for(let k=0;k<4;k++){let x=0,y=0;for(let e=0;e<rows.length;e++)for(let j=0;j<4;j++){let v=rows[e][j]*(-1)**(s*e);x+=v*[1,0,-1,0][mod(k*j,4)];y+=v*[0,1,0,-1][mod(k*j,4)];}out.push(x*x+y*y)}return out};
    const rows=Array.from({length:5},(_,r)=>A.map(a=>z.map(t=>+a.includes(mod(r-t,5)))));
    const single=rows.map(rr=>rr.map(r=>dft([r])));
    const dual=rows.map(dft);
    const cyc=v=>v.map((_,k)=>v.reduce((a,x,j)=>a+x*v[mod(j+k,v.length)],0));
    const r0=Array.from({length:5},(_,j)=>+A[0].includes(j)),r1=Array.from({length:5},(_,j)=>+A[1].includes(j));
    const c5=[cyc(r0),cyc(r1),cyc(r0.map((x,j)=>x+r1[j])),cyc(r0.map((x,j)=>x-r1[j]))];
    console.log(JSON.stringify({single,dual,c5}));

Actual observed C5 autocorrelations:
[[3,2,1,1,2],[3,1,2,2,1],[10,7,6,6,7],[2,-1,0,0,-1]].
The exact single and dual outputs match the tables above. In particular the third C5 vector minus 7 times the all-ones vector is [3,0,-1,-1,0], proving the nontrivial-frequency squared-modulus identity.

## 4. Boundary and next question

Author analytic derivation and exact finite arithmetic only; the predecessor's frozen local observer reduction is a dependency. The prime-window conclusion explicitly assumes Dirichlet GRH. No claim of independent review, formal acceptance, Working Truth or Task completion. Next: obtain an audited explicit constant and onset for the weighted tent estimate, and test if exploiting conductor multiplicities (rather than triangle norm alone) can reduce the phi(b) dependence for special anchor families. Preserve both full residue branch and Fourier coefficients; no collapse of the signed joint relation has been claimed.
