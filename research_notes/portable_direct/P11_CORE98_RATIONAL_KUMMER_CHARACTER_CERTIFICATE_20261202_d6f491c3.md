# P11 core (9,8): rational Kummer-character certificate for a degree-four map to the frozen U3 cover

Author: ChatGPT, independent informed portable TASK_RESEARCH; native Researcher-ID and Activity association unconfirmed. Mother OBJ-P000-SIX-AXIS-ARITHMETIC-TROPICAL-INTEGRATION. Status AUTHOR_ANALYTIC_PROOF / AUTHOR_EXACT_COEFFICIENT_CHECK / NOT_REVIEWED. This is an alternative verifier of the covering type, not an execution of the original one-shot mixed-bit task. All curves, function fields and Picard groups are external classical algebraic types, not native X6 states or BRC propagation. No point search, higher descent, Magma POST, replacement evaluator, stopped233 revival, or actual new four-lift selected.

## Source pins and exact scope

- Previous portable frontier (read in full): a57a5c3b54b7b6ce80f1e10d059caebc18d167bd:research_notes/portable_direct/P11_CORE98_LABELLED_COVER_DECK_CERTIFICATES_20261202_c3457c42.md, blob ad294c3b273e29e94f5418fcb16a4a00bfc5b465. Reuse its labelled C_b->E binding and degree-four deck group theorem; prior note was author-proved, not independent review.
- Frozen taskbook 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/P11_CORE98_EXISTING_MAGMA_MIXED_BIT_20261016.md, blob fa5a7f27a939eeb2bd25260e318b0b0fc8b553b0. Exact publication TP2-6BF7197457B000A68E78, same E and root order. Exact current read r3-d6f491c3-p11-exact-read SUCCEEDED: publication ACTIVE, task READY/NEEDS_DISPATCH, owner taskbook/unassigned, claim_id=null, execution_authorized=false. Read is not execution authority.
- e98bf97fb3773523e307d6b6d8160b5e65101f3d:research_notes/owner_goal_20261016/p11_magma_exact_input_bridge/P11_EXISTING_MAGMA_MIXED_PAIRING_EXACT_INPUT_BRIDGE_AND_GAPS.md, blob 640c0a3c467fe996641e08608065407d4138136c; actual exporter output, model/maps and final audited runtime remain separate gaps.
- a29ad230bfd4a94e305b9cdb4d3b046d7dcb88e6:research_notes/owner_goal_20261016/p11_mixed_higher_pairing/P11_CORE98_MIXED_HIGHER_PAIRING_ONE_BIT_CERTIFICATE_PAPER.md, blob dc70bbfa3c70d38b7c832c73e4bf205d9c7dff35, for inherited conditional bit and rank statement, not re-proved.
- Global P000 V4 canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc matches startup projection; ACTIVE worldview human and machine read. Current normative continuation and portable protocol blobs 05ff28ede6d47054e3fcf07eb0b35ca3d60a6a16 and 15c4b2a909baa5042adf95818751a99a4dca84bc. No scientific pin changed.

Frozen P=161, Q=127, b=3, D=P^2-Q^2=9792, S=P^2+Q^2=42050. E: y^2=x(x-25921)(x-16129), with ordered roots (0,25921,16129). U3=(1,3,3). The reviewed binary quartic and its labelled map reused through the preceding frontier are
  C: r^2=F(z)=b z^4+2S z^2+D^2/b,
  x=r^2/(4z^2), y=r(D^2-b^2 z^4)/(8b z^3).
The actual mixed bit e, actual selected everywhere locally soluble four-cover and rank remain UNKNOWN.

## 1. Three rational functions and their exact joint squareclass relation

Work over any characteristic-zero field k, P,Q,b in k, with PQbD nonzero. Put A=P+Q, B=P-Q, D=AB. The quartic F has four distinct nonzero roots over the algebraic closure, since
  f_1 f_3=bF,  f_1=b z^2+A^2, f_3=b z^2+B^2,
and A,B are nonzero with A^2-B^2=4PQ nonzero. Let C denote its smooth projective genus-one model. Define
  f_P=r-2Pz, f_Q=r-2Qz, f_1=bz^2+A^2.
Three exact identities in k(C):
  b(r-2Pz)(r+2Pz)=(bz^2-D)^2,
  b(r-2Qz)(r+2Qz)=(bz^2+D)^2,
  f_1 f_P f_Q=(z f_1-A r)^2.                         (1)
The first two follow from F and S. For the last, the r-coefficient on both sides is -2A z f_1; the rational parts agree because
  F+4PQ z^2 = b z^4+2A^2 z^2+D^2/b
             = z^2 f_1 + (A^2/b) f_3
and f_1 f_3=bF. Consequently [f_P][f_Q]=[f_1] in k(C)^*/k(C)^{*2}, exactly, including constant squareclasses. No quadratic constant-field extension is needed in these formulas.

## 2. The three classes are geometrically nontrivial and exhaustive

Let kbar be an algebraic closure. Let I=I_++I_- be the two distinct points at infinity on the smooth quartic. At each, z has a simple pole and r a double pole. All three functions have double poles at both infinities.

For f_P the zeros occur at z^2=D/b, r=2Pz, two distinct points with different z. Each zero has multiplicity exactly two: z is a local parameter (r is nonzero), bz^2-D has a simple zero, and the other factor r+2Pz is nonzero there. For f_Q use z^2=-D/b and r=2Qz in the same way. For f_1 the zeros are the two distinct branch points with z^2=-A^2/b; each has multiplicity two because z-z0 has a double zero at a simple branch point. In all cases div(f)=2(T-I) where T is the sum of two points with different z.

If f were a square over kbar(C), its root would have divisor T-I. The genus-one Riemann-Roch theorem gives dim L(I)=2, and 1,z are independent elements of L(I), hence a basis. A nonconstant function in L(I) is linear in z and has its zeros in a single fiber of z. This cannot be T. Thus each f is nonsquare. The three even divisors define nonzero 2-torsion classes in Pic^0(Cbar); the squareclass relation (1) makes the first two independent, with the third their sum. Since the geometric 2-torsion of a genus-one Jacobian has dimension two over F2, these are exactly its three nonzero elements. In particular the compositum kbar(C)(sqrt(f_P),sqrt(f_Q)) has degree four and Galois group V4.

## 3. A second, rational-function-only multiplication-type test

Let H/k be smooth projective geometrically integral of genus one and g:H->C a nonconstant k-morphism of degree four. A correct geometric [2] map means that after a choice of origins over kbar and the unique compatible Jacobian identification, g is multiplication by 2. The following are equivalent:

(i) g is geometrically [2].
(ii) Both g^* f_P and g^* f_Q are squares in kbar(H).
(iii) There exist nonzero constants c_P,c_Q in k and t_P,t_Q in k(H)^* satisfying
       t_P^2=c_P g^* f_P,  t_Q^2=c_Q g^* f_Q.

Proof (ii)->(i): the two independent square roots embed their degree-four compositum into kbar(H). Because [kbar(H):kbar(C)]=4, this is the entire extension. Thus the deck group is V4; apply the preceding frontier's degree-four kernel theorem (or identify the finite deck translations with the kernel of the pointed isogeny). The resulting identification of Jacobians descends uniquely to k because g_* factors uniquely as i composed with [2], and both g_* and [2] are over k. More generally, for any nonconstant g, (ii) implies 4 divides deg(g).
Proof (i)->(ii): the pullback of degree-zero divisor classes under [2] is multiplication by 2 on Pic^0, after the chosen identification; hence the two classes T-I are killed. Their pulled-back half-divisors are principal. The quotient of a pulled-back f by the square of the corresponding rational function is a nonzero constant, itself a square over kbar. This proves (ii).
Proof (ii)<->(iii): if a rational function h in k(H)^* has a square root s in kbar(H), then the constant-field Galois group acts on s by a sign character. The character is continuous and factors through an at most quadratic extension (the root has finitely many algebraic coefficients). Choose a nonzero algebraic constant a with the same character, a^2 in k (a=1 for the trivial character). Then s/a is Galois invariant, so lies in k(H), and its square is h/a^2. This gives (iii), with c=1/a^2. Conversely any c in k^* is a square over kbar. Geometric integrality ensures the constant field is k and base extension/descent here is legitimate. QED.

This is a certificate, not a solver. The two square identities, checked in the function field of the actual exported model, can substitute for two explicitly exported rational deck involutions when the target is the frozen quartic C and actual degree and morphism have already been proved. The constants are retained, not silently set to one. No locally soluble lift or value of CT follows merely from these two identities.

## 4. A precise three-character diagnostic and the constant residual

In a valid degree-four genus-one map over characteristic zero, the geometric function-field extension is an isogeny cover with deck translations and group either C4 or V4. A cyclic C4 extension has exactly one quadratic subextension. Every quadratic unramified extension over kbar(C) comes from a nontrivial squareclass with an even divisor: halving that divisor gives a nonzero 2-torsion Picard class, and two representatives of the same class differ by a square up to a constant (a square over kbar). By section 2 the only three such classes are f_P,f_Q,f_1. Therefore exactly one of the three characters is killed by a cyclic degree-four map, whereas all three are killed by a geometrically [2] map. The three tests can be made over k(H) using constants as in (iii). With valid independent checks and actual degree four, a pattern of zero or two killed characters is inconsistent. The identity (1) also provides a positive consistency test between witness constants: if t_P^2=c_P g^*f_P and t_Q^2=c_Q g^*f_Q, then the rational function (t_P t_Q)/(g^*(z f_1-A r)/g^*f_1) squares to c_P c_Q g^*f_1. This uses the generic function field, not division at every point; the numerator z f_1-A r is nonzero as a function.

Why the constant qualification matters: in general, not as an actual selected lift of the fixed core, for arbitrary a_P,a_Q in k^* the function field k(C)(sqrt(a_P f_P),sqrt(a_Q f_Q)) is geometrically connected of degree four because the classes are independent geometrically. Its smooth projective normalization is a genus-one curve, since the extension is geometrically unramified (all relevant valuations even, characteristic zero) and Riemann-Hurwitz applies. Its map to C is geometrically [2]. On this curve f_P is an actual square over k if and only if a_P is a square in k: a root of f_P together with sqrt(a_P f_P) would give a constant sqrt(a_P), which geometric integrality excludes if a_P is nonsquare. Thus requiring c_P=c_Q=1 would reject valid geometric [2] maps. This argument is only a general type-level calibration; it asserts no local solubility of any twist and does not construct or choose the actual Selmer lift or run a new search.

## 5. Exact coefficient check on the frozen external quartic

For b=3, P=161,Q=127, f_1=3z^2+82944 and f_3=3z^2+1156. f_P=r-322z and f_Q=r-254z. The joint identity is
  (3z^2+82944)(r-322z)(r-254z)
    = (z(3z^2+82944)-288r)^2.
Run in V8 using BigInt polynomial coefficient equality and multiplication in Q[z,r]/(r^2-F); this is an external algebraic identity cross-check, not BRC-native calculation or any local-point check.

```js
function verify(){
 const P=161n,Q=127n,b=3n,D=P*P-Q*Q,S=P*P+Q*Q,A=P+Q,B=P-Q;
 const F=[D*D/b,0n,2n*S,0n,b], z=[0n,1n],z2=[0n,0n,1n],f1=[A*A,0n,b],f3=[B*B,0n,b],m=[-D,0n,b],n=[D,0n,b];
 const add=(x,y)=>Array.from({length:Math.max(x.length,y.length)},(_,i)=>(x[i]??0n)+(y[i]??0n));
 const mul=(x,y)=>{const r=Array(x.length+y.length-1).fill(0n);for(let i=0;i<x.length;i++)for(let j=0;j<y.length;j++)r[i+j]+=x[i]*y[j];return r;};
 const sc=(x,t)=>x.map(v=>v*t);
 const gm=(x,y)=>[add(mul(x[0],y[0]),mul(F,mul(x[1],y[1]))),add(mul(x[0],y[1]),mul(x[1],y[0]))];
 const gP=[sc(z,-2n*P),[1n]],gQ=[sc(z,-2n*Q),[1n]],rhs=[mul(z,f1),[-A]];
 let checks=0;const results=[];
 const eq=(x,y,label)=>{const len=Math.max(x.length,y.length);for(let i=0;i<len;i++){checks++;if((x[i]??0n)!==(y[i]??0n))throw Error(label+":"+i)}results.push({label,coefficients:len})};
 eq(mul(f1,f3),sc(F,b),"quartic factorization");
 eq(sc(add(F,sc(z2,-4n*P*P)),b),mul(m,m),"P norm");
 eq(sc(add(F,sc(z2,-4n*Q*Q)),b),mul(n,n),"Q norm");
 const l=gm([f1,[0n]],gm(gP,gQ)),r=gm(rhs,rhs);
 eq(l[0],r[0],"joint identity rational part");eq(l[1],r[1],"joint identity r part");
 if(D!==9792n||D%b!==0n||D===0n||A===0n||B===0n)throw Error("input");
 return {P:String(P),Q:String(Q),b:String(b),D:String(D),F:F.map(String),f1:f1.map(String),f3:f3.map(String),checks,results,failures:0};
}
```

Actual output: {"P":"161","Q":"127","b":"3","D":"9792","F":["31961088","0","84100","0","3"],"f1":["82944","0","3"],"f3":["1156","0","3"],"checks":27,"results":[{"label":"quartic factorization","coefficients":5},{"label":"P norm","coefficients":5},{"label":"Q norm","coefficients":5},{"label":"joint identity rational part","coefficients":7},{"label":"joint identity r part","coefficients":5}],"failures":0}. General result is analytic; this finite arithmetic check covers these five coefficient arrays only.

## 6. Handoff and limits

New increment relative to previous frontier: an explicit rational pair of independent unramified characters, their exact joint relation, a necessary-and-sufficient witness criterion up to constants (with proof of the constant residual), and a cyclic vs V4 three-character diagnostic. This avoids dependence on explicit deck-automorphism export in the stated target-model scope. It makes no claim of historical novelty or a total computational speedup: if an actual higher model is an intersection of quadrics, producing rational-function square witnesses can still be difficult, and the earlier quadratic-field square test applies only to the specific compatible field representation.

Next: on a later allocation, if authentic higher-cover equations and map to the frozen C become available, check actual degree and either the earlier deck criterion or the two square-witness identities with constants retained; if the map is only printed as an opaque rule or missing, keep this obligation unresolved. Full all-place local solubility, actual CT formula and support, final audited one-shot runtime, actual e and rank remain UNKNOWN. No permission to use a substitute evaluator, choose another lift or repeat POST.

Control: full global roster 75, shared ledger rev240 at reserve input; one zero-waterline mother PO-X6-SPATIAL-FOUNDATION-CONSISTENCY-20260905 is explicitly deferred without credit due to user role restriction. Lowest executable score 1. Candidate set comprised 71 already durable informed portable fronts across all eligible scores, excluding protected lanes. Reserve CAS 43c9a373efb3a5a005225da52b0622242d57ab0a and start CAS 9f431e66060c338d9c9ea34ef938709a8c9ae00b both exact immutable readback. Current owner-read equal-share-d6f491c3-owner-inventory SUCCEEDED, INV-5fe3a67282b0a82088e768f441740217 as-of 2026-12-02T02:20:54.873661Z, 552 tasks, RUNNING filter empty. Prior read equal-share-be79c710-owner-inventory SUCCEEDED; no unknown own mutation or own native run. No formal Task/CLAIM/Result/review or Activity mutation. Activity association pending; current Sites client status does not verify a native researcher role. Preserve actual original identity and contributions. 
