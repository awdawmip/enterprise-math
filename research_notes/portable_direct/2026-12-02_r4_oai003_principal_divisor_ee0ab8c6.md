# OAI003 — exact divisor of the principal Euler correction and unavoidable contour poles

2026-12-02. Author: ChatGPT informed independent PORTABLE researcher, worker 6aca1a0cb1208191aec55f332c71ea1c, platform run ee0ab8c6-506c-832e-b6cc-0bd4361eff19. Native researcher identity unconfirmed; no Task CLAIM, Result or independent review. Mother MP-OAI003-QUASI-RIEMANN. Status AUTHOR_PROVED_CONDITIONAL_ON_FROZEN_LOCAL_IDENTITY_AND_CLASSICAL_HECKE_THEORY / EXACT_SUPPLEMENTARY_CHECKS / NOT_INDEPENDENTLY_REVIEWED. This is an external analytic arithmetic proof, not a native BRC computation or P000 modification.

## Frozen sources and reuse

Frozen task and publication: awdawmip/enterprise-math@fe914a301adc21584b87676f66564dfc725bf004:research_tasks/RS-OAI7-003-A-20261007-6F2A81.md (blob 890ef1ebc3973a77754ebf4bf7207c1b9b9c0987), research_task_records/RS-OAI7-003-A-20261007-6F2A81/TP2-0CB17104C1E8768229DA.json (blob 5de01a8c2da8d2a5bcd075201cf7c2ebf86170cc). This independent unit addresses the mother, not completion of that exact task.
Frozen external manuscript: openai/math@adc7f1241b42e322a6451854ab7e4b4c146bf78a:preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex, blob 268c4e3206d460c617d3d2129742a72b831b3def. Read lines 560–620 (F, primary generators, S), 3847–3916 (local parameters), 3970–4200 (local Euler formula), 5501–5556 (principal residue H_eta).
Prior portable proof: awdawmip/enterprise-math@81690fe9877109947a6f8d1cd5ece0a835947e3e:research_notes/portable_direct/2026-12-02_r1_oai003_euler_necklace_9449fdde.md, blob c614e2d35aea3d7f4645c0c98027e0b332cc4208, read in full. Preserve its author EM-DIRECT-0C386E and result. Reuse its E2 extraction, not a new independent proof of the entire manuscript. New question: locate zeros and poles of H_eta in the extracted analytic region, distinguish actual poles from possible cancellation, and pay the contour cost explicitly.

Classical analytic input: primitive unitary Hecke L-functions with nonzero complex angular index m and no norm twist have entire order-one completions A^s Gamma(s+|m|/2)L(s,chi), with A>0 and contragredient functional equation. See C. S. Rajan, Distribution of values of Hecke characters of infinite order, Acta Arithmetica 85 (1998), 279–291, section 1, DOI https://doi.org/10.4064/aa-85-3-279-291 (public HTML transcription https://studylib.net/doc/7950937/distribution-of-values-of-hecke-characters-of-infinite-order); compare the angular completion in https://github.com/openai/math/blob/main/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/angular.tex (public search excerpt, not a replacement manuscript pin). No zero locations or GRH are assumed.

## 1. Exact two-channel decomposition and nonzero residual

F=Q(sqrt(-3)); eta is any fixed finite-order character allowed by the manuscript; S is its fixed finite excluded-prime set including primes above 6. For a good prime ideal of norm Q>=7, h=1/Q, d=eta(p)Q^(-x), psi(p)=conj(alpha(p))^6 eta(p)^6, R=psi(p)Q^(3-6x), y=hR, X=1-(1-h)d-y. Here alpha(p) is the unit phase of a primary generator. At u=1,w=1,z=1/6 direct substitution in the manuscript gives P*=(1+h)(R-d)/(1-R), P=(1+h)X/((1-h)(1-R)), H_p=(1-h^2)X/((1-d)(1-R)).
Put E_p=(1-dh)X/((1-d)(1-y)(1-dy)). The prior identity, independently checked as an exact formal polynomial this run, is

(1-dh)X-(1-d)(1-y)(1-dy)
=h(1-h)d^2+dy(h-d-y+dy).

For sigma=Re x>5/13 the five groups of monomials on the right have bounds Q^(-1-2sigma), Q^(1-7sigma), Q^(2-8sigma), Q^(4-13sigma), Q^(4-14sigma). All powers are less than -1, locally uniformly in the half-plane. The denominator is bounded away from zero on each closed sub-half-plane. The ideal count O(T) in the frozen source proves absolute normal convergence of E=prod E_p. Each factor is nonzero: at sigma>=5/13, |X-1| <= (1-1/Q)Q^(-5/13)+Q^(-4/13), decreasing for Q>=7; at Q=7 it is strictly less than (6/7)(1/2)+4/7=1, by the integer inequalities 7^5>2^13 and 7^9<4^13. All other local factors in E_p are nonzero. Therefore E is holomorphic and nonzero on sigma>5/13 (for this fixed S; no enlargement necessary).

Set chi2=eta psi. Both psi and chi2 are genuine unitary Hecke characters, nontrivial angular index of absolute value 6, since the sixth power of alpha is invariant under units, and finite order eta does not change the angular index. With the fixed S convention, the exact factorization on the original convergence domain sigma>2/3 is

H_eta(x) = E(x) L^S(x+1,eta) L^S(6x-3,psi) /
            [ zeta_F^S(2) L^S(6x-2,psi) L^S(7x-2,chi2) ].

The right side represents its unique meromorphic continuation to sigma>5/13. The earlier arbitrary necklace extraction continues further to sigma>1/3; no claim of the full divisor is made in the added band (1/3,5/13].

## 2. Analytic nonvanishing facts and removed Euler factors

Write L(s,chi) for the complete finite primitive L-function. L^S(s,chi)=L(s,chi) times the finite product of (1-chi(p)Q^(-s)) at omitted unramified primes. These factors are nonzero for Re s != 0 and may vanish on Re s=0 only. Both angular characters above and their squares are nontrivial and have entire completed L-functions, with gamma shift 3 for psi and chi2. They have no zeros for Re s>1 by the Euler product. On Re s=1 nonvanishing follows directly: for sigma>1 and real t the product zeta_F(sigma)^3 |L(sigma+it,chi)|^4 |L(sigma+2it,chi^2)| is at least 1, by taking logarithms primewise and 3+4cos(v)+cos(2v)=2(1+cos(v))^2>=0 (ramified factors contribute nonnegative zeta terms). A zero at 1+it would force the product to tend to zero, since the pole of zeta_F at 1 has order 1 and L(s,chi^2) is entire. Contradiction. The functional equation gives nonvanishing of the completed function in Re s<=0. Since Gamma(s+3) has no poles or zeros when -1<Re s<=0, the finite primitive L has no zeros there either. For the deleted L^S, this assertion is valid on -1<Re s<0; at Re s=0 the removed Euler factors must be retained explicitly.

## 3. Exact divisor theorem in the two open strips (new)

For a holomorphic nonidentically-zero function let m_chi(s) be the nonnegative zero order of primitive L(s,chi), zero when nonzero. Let ord_x H be positive at zeros and negative at poles. Then:

(A) For 5/13<sigma<1/2, H_eta has no zeros, and
ord_x H_eta = -m_psi(6x-2)-m_chi2(7x-2).
Indeed the numerator L^S(6x-3,psi) lies in -9/13<Re s<0, where it is nonzero by section 2. The other numerator and residual are nonzero. Both denominator arguments have positive real part, so removed factors contribute no zeros. Their zeros can add pole orders but cannot cancel each other.

(B) For sigma>1/2, H_eta is holomorphic and
ord_x H_eta = m_psi(6x-3).
Both denominator arguments have real part >1; every other factor is holomorphic nonzero. In particular H_eta has no zeros for sigma>=2/3 (line 1 nonvanishing included). At sigma=1/2 the denominators are also nonzero, so H_eta is holomorphic; any zero there comes precisely from the finitely removed unramified Euler factors at 6x-3 on Re s=0. This boundary exception matters.

(C) In 3/7<sigma<1/2 the second denominator is already nonzero, hence the pole multiplicity is exactly m_psi(6x-2). The interval corresponds to 4/7<Re rho<1 for rho a zero of L(s,psi). In the larger lower strip, the second channel can contribute poles only for sigma<3/7. A simple zero rho of L(s,psi) with Re rho>4/7 gives a simple, nonremovable pole at x0=(rho+2)/6 whose residue is explicitly

E(x0)L^S(x0+1,eta)L^S(rho-1,psi) /
[6 zeta_F^S(2) (L^S)'(rho,psi) L^S(7x0-2,chi2)].

Every factor in this expression is finite and nonzero. More generally the displayed formula applies whenever the second denominator is nonzero and x0 is in the lower strip. No hypothetical cancellation is hidden in the contour accounting.

## 4. Unavoidable poles and exact abscissa; auxiliary GRH criteria (new)

For either angular character define Theta(chi)=sup Re rho over primitive nontrivial zeros. The functional equation and complex conjugation imply that rho and 1-conj(rho) are zeros of the same completed function with equal multiplicities. Its zeros are confined to 0<Re rho<1 by section 2. Infinitely many exist: otherwise Hadamard factorization for the entire order-one completed function would give exp(a+bs) times a polynomial, contradicting log|Lambda(s)|=s log s+O(s) along positive real s from Stirling and L(s)->1. Thus infinitely many have Re rho>=1/2, with unbounded |Im rho|, and 1/2<=Theta<=1 (a supremum, not necessarily attained).

For each psi zero rho with Re rho>=1/2, x_minus=(rho+2)/6 has 5/12<=Re x_minus<1/2; hence (A) proves a genuine pole of H, not just a possible denominator zero. Its translated point x_plus=x_minus+1/6=(rho+3)/6 lies in 7/12<=Re x_plus<2/3, and is a zero of H with exactly m_psi(rho). The pole order is at least m_psi(rho), and equal unless the other denominator vanishes there. This gives infinitely many genuine pole-zero pairs, with separation exactly 1/6 and matching imaginary part. They persist even if GRH holds for both auxiliary angular characters.

Define a_pole to be the supremum of real parts of poles of H on its meromorphic domain sigma>1/3. Because of the psi poles above 5/13 and (A)–(B), the unknown lower band cannot alter this supremum. We obtain the exact identity

a_pole = max{(2+Theta(psi))/6, (2+Theta(chi2))/7},  hence 5/12<=a_pole<=1/2.

Explanation: the first term is at least 5/12>5/13, and any second term that exceeds it comes from zeros with corresponding x in the known strip. No poles in sigma>=1/2. There is no requirement that either supremum be attained. Accordingly:

* H is holomorphic on Re x>5/12 iff GRH for primitive L(s,psi) AND Theta(chi2)<=11/12. In particular under GRH for both characters the pole abscissa is exactly 5/12. H cannot have a holomorphic continuation to any half-plane Re x>c with c<5/12, regardless of GRH.
* H has no zeros in Re x>7/12 iff GRH for primitive L(s,psi). Proof by (B), the affine change s=6x-3, and reflection symmetry. This is an auxiliary angular-character reformulation, not a proof of the finite-order target eta zero-free region.
* The exact rightmost zero supremum is (3+Theta(psi))/6, since zeros below sigma=1/2 cannot affect it.

The principal arithmetic quotient H_eta(x)/L^S(x,eta) also cannot cancel the lower-strip poles: L^S(x,eta) is holomorphic there (possible principal pole only at 1), so its reciprocal is either nonzero or has a pole. Additional Mellin weights and other residue rows must be studied separately; their cancellation cannot be asserted or excluded from this argument. Thus the newly available meromorphic continuation is not a free contour shift. If a deformation crosses x_minus, its actual residue must be paid; the original proof on Re x>7/8 is not contradicted by these lower-strip poles.

## 5. Exact supplementary verification and scope

In the current V8 session independently expanded the polynomial identity over Z[h,d,y], checked five exponents at 5/13, two exact integer inequalities at Q=7, and ten rational affine endpoint identities. Output: polynomialIdentity=true; six nonzero monomials with exponent triples (1,2,0):1, (2,2,0):-1, (1,1,1):1, (0,1,2):-1, (0,2,1):-1, (0,2,2):1; rationalAndIntegerChecks=17; totalAssertions=18; no failures. Analytic assertions follow from the written proof and classical Hecke theory, not the finite checks. No numerical Hecke zeros, native BRC or contour-integral computations performed.

Reproducible supplementary JS (run as one function; returns assertion count):

~~~js
function check(){
 const add=(...ps)=>{let m=new Map;for(let p of ps)for(let [k,v]of p)m.set(k,(m.get(k)||0n)+v);return new Map([...m].filter(([k,v])=>v!==0n))};
 const mon=(h,d,y,c=1n)=>new Map([[h+","+d+","+y,c]]);
 const mul=(...ps)=>ps.reduce((a,b)=>{let m=new Map;for(let[k,v]of a)for(let[l,w]of b){let q=k.split(",").map((n,i)=>Number(n)+Number(l.split(",")[i])).join(",");m.set(q,(m.get(q)||0n)+v*w)}return new Map([...m].filter(([k,v])=>v!==0n))},mon(0,0,0));
 const neg=p=>new Map([...p].map(([k,v])=>[k,-v]));
 const one=mon(0,0,0),h=mon(1,0,0),d=mon(0,1,0),y=mon(0,0,1);
 const X=add(one,neg(d),mul(h,d),neg(y));
 const defect=add(mul(add(one,neg(mul(h,d))),X),neg(mul(add(one,neg(d)),add(one,neg(y)),add(one,neg(mul(d,y))))));
 const rhs=add(mul(h,add(one,neg(h)),d,d),mul(d,y,add(h,neg(d),neg(y),mul(d,y))));
 if(add(defect,neg(rhs)).size)throw Error("defect identity");let n=1;
 for(const [a,b] of [[-1,-2],[1,-7],[2,-8],[4,-13],[4,-14]]){if(13*a+5*b> -13)throw Error("exponent");n++}
 if(!(7n**5n>2n**13n&&7n**9n<4n**13n))throw Error("local bounds");n+=2;
 for(const [a,b,p,q,r,s] of [[6,-2,5,13,4,13],[7,-2,5,13,9,13],[6,-3,5,13,-9,13],[6,-2,5,12,1,2],[7,-2,5,12,11,12],[6,-2,3,7,4,7],[7,-2,3,7,1,1],[6,-3,7,12,1,2],[6,-3,2,3,1,1],[6,-2,1,2,1,1]]){if((a*p+b*q)*s!==r*q)throw Error("endpoint");n++}
 return {totalAssertions:n,defectMonomials:[...defect].map(([k,v])=>[k,v.toString()])};
}
~~~

## 6. Control and continuation

Reserve CAS commit d9d9226301133713247bdd25d953d6f280db73cf; start CAS commit 2d0d8e8da2162f92d82fbcb5b0b789994c5f76f2; immutable byte readbacks verified, start 2026-12-02T13:29:17.951Z. Actual 75 source-budget-available groups, lowest score 2, no deferred lower groups. Prior own durable yield confirmed from shared ledger. Original read-only owner query r4-ee0ab8c6-owner-read recovered from transient unknown via same request, SUCCEEDED; fixed inventory INV-3d82ab3a3ca8081518a9b94311e0e900, as-of 13:27:53.758331Z, 552 total, LEASED filtered list empty. No protected native execution or shared Task mutation. Native identity and Activity association pending.

Next when mother is allocated again: quantify residues and possible Mellin-weight cancellation for the actual frozen principal transform; determine whether the paired poles contribute to any attempted below-1/2 contour. Work on off-residue terms separately, retaining fixed character and excluded-prime conventions. Do not reprove the principal channel extraction or mistake this auxiliary GRH criterion for the manuscript's finite-order theorem. Mother OPEN.
