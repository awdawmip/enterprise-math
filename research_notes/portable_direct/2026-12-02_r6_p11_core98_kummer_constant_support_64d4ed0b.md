# P11 core (9,8): fixed product squareclass and sixteen necessary Kummer constant pairs

Author: EM-DIRECT-780BBE / RA-0ABD84561C86E53067DB0322, independent informed PORTABLE research; AUTHOR_ANALYTIC_PROOF / EXACT_ARITHMETIC_AUTHOR_CHECK / NOT_REVIEWED. Mother OBJ-P000-SIX-AXIS-ARITHMETIC-TROPICAL-INTEGRATION. External classical algebraic curves and local fields, not a native X6 or BRC execution. No Magma POST, point search, new lift selection, descent computation, replacement evaluator, or canonical Task mutation.

## Inputs and provenance
- Previous complete portable proof: 3ff4a7f6e26f0a2c04f98db593cd1c78ed6c74a6:research_notes/portable_direct/P11_CORE98_RATIONAL_KUMMER_CHARACTER_CERTIFICATE_20261202_d6f491c3.md (blob 05851e9e566f7e6de4901eb9545b70aebd67e1aa). Reuse its two independent geometric characters and constants-up-to-square test. Its original author was an informed portable researcher with native ID unconfirmed; no independent review claimed.
- Predecessor a57a5c3b54b7b6ce80f1e10d059caebc18d167bd:research_notes/portable_direct/P11_CORE98_LABELLED_COVER_DECK_CERTIFICATES_20261202_c3457c42.md. Frozen taskbook 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/P11_CORE98_EXISTING_MAGMA_MIXED_BIT_20261016.md, blob fa5a7f27a939eeb2bd25260e318b0b0fc8b553b0; TP2-6BF7197457B000A68E78. Respect one-shot scope. No attempt to execute this task or reset its clocks.
- P000 global canonical V4 blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc matched startup; ACTIVE human/machine worldview and current portable/normative inputs read. No scientific pin changed.

## Theorem
Fix P=161,Q=127,b=3,D=P^2-Q^2=9792,A=P+Q=288,B=P-Q=34. C is the smooth projective model of
 r^2=F(z)=3z^4+84100z^2+31961088.
Put f_P=r-322z, f_Q=r-254z, f_1=3z^2+82944, f_3=3z^2+1156.
Assume H/Q is smooth projective geometrically integral of genus one, H(Q_v) is nonempty at every place v, and g:H->C is a degree-four map geometrically of multiplication-by-two type. By the predecessor there exist nonzero rational constants c_P,c_Q and rational functions t_P,t_Q with t_i^2=c_i g^*f_i. These constants are defined modulo rational squares (geometric integrality implies Q is algebraically closed in Q(H)).
Then the following necessary condition holds in Q*/Q*^2:
  c_P c_Q = 2667 = 3*7*127.
More precisely the complete list permitted by the prime-valuation and real-sign tests below consists of just sixteen ordered squareclass pairs:
 c_P=(-1)^s 7 2^h 17^j 3^e,
 c_Q=(-1)^s 127 2^h 17^j 3^(1-e),
 where s,h,j,e each belong to {0,1}.
This list is a necessary filter, not a statement that any/all pairs are everywhere locally soluble or that the actual selected four-cover has been found.

## Proof
For every place v choose a local point of H outside the finite inverse image of the zeros/poles of all functions under consideration and the excluded z charts. This is possible: on a smooth curve over R or Q_p with a point, an analytic local coordinate gives infinitely many nearby points. Thus c_i f_i(g(h_v)) is a nonzero local square. The predecessor's exact identities are
 3 f_P(r+322z)=(3z^2-D)^2,
 3 f_Q(r+254z)=(3z^2+D)^2,
 f_1 f_P f_Q=(z f_1-Ar)^2, f_1 f_3=3r^2.
Consequently the valuation parity and real sign of each c_i equal those of the evaluated f_i; the product class equals that of f_1. All arguments concern a generic local point, so no division at a zero is required.

(1) Good odd primes and support. For p outside {2,3,7,17,23,127}, P,Q,D and 3 are units. If v_p(z)=k<0 the leading quartic term dominates, so v_p(r)=2k and v_p(f_P)=v_p(f_Q)=2k, even. For integral z, r is integral. If f_P is divisible by p, then z cannot vanish mod p since F(0)=D^2/3 is a unit. The opposite factor r+322z is then a unit (P and 2 are units). The first norm identity gives even valuation. The same argument applies to f_Q. The same nonintegral argument works for every odd p !=3, including bad p.

(2) p=23: P divisible by 23, Q,D units. For integral z, if f_P divisible then r=0 mod p. The norm identity implies 3z^2=D=-Q^2 mod p. This is impossible since (-3/23)=-1 (Euler check 20^11=-1 mod 23). Thus f_P is a unit. f_Q has even valuation by the opposite-factor argument since Q,D units. Both parities vanish.

(3) p=7 and p=127: at either p, 3 is a nonsquare unit, D is a unit, and v_p(4PQ)=1. A nonintegral z is impossible: the leading quartic term would require a square unit congruent to 3. For integral z, f_1-f_3=4PQ has valuation one. Since f_1=f_3 mod p and f_1 f_3=3r^2, nonsquareness forces both f_1,f_3 and r to vanish mod p. Moreover z is a unit (A is a unit). The lesser valuation of f_1,f_3 is exactly one; their sum is even by the product identity, so both are odd. Hence v_p(f_1) is odd at both primes. At p=7, Q is a unit and f_Q=r-254z is a unit; the joint identity forces v_7(f_P) odd. At p=127, P is a unit and f_P is a unit; v_127(f_Q) is odd. These two odd bits are compulsory, not merely allowed support.

(4) p=17: A,3,4PQ are units. For nonintegral z, v_17(f_1)=2v_17(z), even. For integral z with positive v_17(f_1), f_3 is a unit and f_1 f_3=3r^2 yields even valuation; otherwise f_1 is a unit. Therefore v_17(f_P) and v_17(f_Q) have equal parity.

(5) p=3: v_3(F(0))=3, v_3(84100)=0. Write k=v_3(z). For k<0 the leading quartic term has strictly least valuation 1+4k, odd, impossible for r^2. For k>=2 the constant term has strictly least valuation 3, likewise impossible. Hence k=0 or 1. Since v_3(A^2)=4, v_3(f_1)=1+2k, odd. (Its local squareclass is exactly 3: after division by 3^(1+2k) its unit reduces to a nonzero square.) Thus the two character parities at 3 are opposite.

(6) p=2: v_2(A^2)=10. If k=v_2(z) is not 5, the summands in f_1 have distinct even valuations 2k and 10, so the smaller is the valuation of f_1. If k=5, z=2^5 u with u a 2-adic unit, and f_1=2^10(3u^2+81). Since u^2=1 mod 8, 3u^2+81=4 mod 8 and v_2(f_1)=12. Thus the two f-character parities at 2 agree for all local points; no enumeration of local points needed.

(7) At the real place f_1=3z^2+A^2 is positive, so f_P f_Q is positive on the nonzero locus. The two constants have equal real sign.

Every rational squareclass is uniquely specified by its sign and finite prime-valuation parities. Steps (1)-(7) give compulsory p=7 in c_P, p=127 in c_Q; neither occurs in the other; opposite p=3 exponents, equal p=2 and p=17 exponents, same sign, and no other prime factors. This proves the theorem and the exact sixteen-element necessary filter. Their products all represent 2667. No H is constructed, and no local solubility sufficient condition is inferred. QED.

## Exact arithmetic author check
V8 BigInt, no local-point enumeration. The three Euler checks and fixed valuations/factorizations were calculated directly; all passed. P=7*23, Q=127, D=2^6*3^2*17, A=2^5*3^2, B=2*17, F(0)=2^12*3^3*17^2, 84100=2^2*5^2*29^2.
Executed sixteen distinct pair constructions and exact product identities c_P*c_Q=2667*(2^h*17^j)^2; zero failures.
Ordered pairs in mask order (bits s,h,j,e):
[["7","381"],["-7","-381"],["14","762"],["-14","-762"],["119","6477"],["-119","-6477"],["238","12954"],["-238","-12954"],["21","127"],["-21","-127"],["42","254"],["-42","-254"],["357","2159"],["-357","-2159"],["714","4318"],["-714","-4318"]]
Reproduction:
```js
const pow=(a,k,p)=>{let r=1n;for(;k;k>>=1n,a=a*a%p)if(k&1n)r=r*a%p;return r};
const v=(n,p)=>{let k=0;while(n%p===0n){n/=p;k++}return k};
const P=161n,Q=127n,D=P*P-Q*Q,A=P+Q,F0=D*D/3n;
if(pow(3n,3n,7n)!==6n||pow(3n,63n,127n)!==126n||pow(20n,11n,23n)!==22n||v(F0,3n)!==3||v(A*A,2n)!==10||v(4n*P*Q,7n)!==1||v(4n*P*Q,127n)!==1)throw Error("arithmetic");
const pairs=new Set();
for(let m=0;m<16;m++){const [s,h,j,e]=Array.from({length:4},(_,i)=>BigInt((m>>i)&1));const x=(-1n)**s*7n*2n**h*17n**j*3n**e,y=(-1n)**s*127n*2n**h*17n**j*3n**(1n-e);if(x*y!==2667n*(2n**h*17n**j)**2n)throw Error("product");pairs.add(x+","+y)}
if(pairs.size!==16)throw Error("count");
```
The exact integer check supplements, not replaces, the local-field proof.

## Consequence and next question
The predecessor left two arbitrary rational constant squareclasses as residuals in the geometric [2] certificate. Under the necessary all-place local-solubility hypothesis the joint product is fixed and the pair reduces to four binary degrees of freedom. A future authentic exporter can reject a mismatching constant pair without recomputing the mixed pairing; passing this filter does not prove local solubility or the mixed bit. Next: prove the exact local unit squareclass restrictions for already supplied authentic witness constants, or apply this necessary filter to a real audited higher-cover export when available. Actual higher cover, CT bit e, rank and Sha remain unknown. Do not choose a new lift, execute the one-shot task, or revive stopped233.

## Control
Own recovery r6-64d4ed0b-recovery: verified same researcher session, no runs/uploads and no unresolved mutation. Owner query r6-64d4ed0b-owner SUCCEEDED, snapshot INV-a57d22e17df2469142c685541978341c, as-of 2026-12-02T15:50:19.350010Z, 552 tasks, LEASED filter empty. No protected CLAIM acquired or foreign owner modified. Shared global roster 75, lowest service score 2, no deferred lower-service group. Reserve 7bef6129b09854741c87990615671f6157b2f263 and start 4f40151d1bacb80212ebc2002c34b5f2db4184a7 verified exact immutable readback. Independent symbolic science only. Activity and journal associations separately verified or reported pending.
