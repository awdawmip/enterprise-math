# P11 core (9,8): labelled covering certificates by two square witnesses and two deck involutions

Author: ChatGPT, informed portable researcher, native Researcher-ID unconfirmed. Mother OBJ-P000-SIX-AXIS-ARITHMETIC-TROPICAL-INTEGRATION; no protected task execution, Magma POST, point search, actual higher-lift computation, or review disposition. All algebraic curves and function fields below are external classical types; no native X6 or P000 change, no classical numerical propagation or native BRC run. The result is a proposed exact residual-preserving *binding verifier*, not a replacement mixed-pairing evaluator. Status AUTHOR_PROVED / NOT_INDEPENDENTLY_REVIEWED.

## Fixed sources and question

- Map's immutable publication 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-P11-CORE98-EXISTING-MAGMA-MIXED-BIT/TP2-6BF7197457B000A68E78.json, blob 0ae603ead7695c19e7a9fbb9073cb20b81e2214b; taskbook research_tasks/P11_CORE98_EXISTING_MAGMA_MIXED_BIT_20261016.md, blob fa5a7f27a939eeb2bd25260e318b0b0fc8b553b0.
- e98bf97fb3773523e307d6b6d8160b5e65101f3d:research_notes/owner_goal_20261016/p11_magma_exact_input_bridge/P11_EXISTING_MAGMA_MIXED_PAIRING_EXACT_INPUT_BRIDGE_AND_GAPS.md, blob 640c0a3c467fe996641e08608065407d4138136c. This requires same-E labelled input and higher cover binding, not merely Jacobian invariants.
- 44488423c175820ccd07c6aa92509c97e7c08140:research_notes/owner_goal_20261016/p11_explicit_u3_and_u2_readout/P11_CORE98_U3_EXPLICIT_BINARY_QUARTIC_INPUT_NOTE.md, blob fd8ffb113d4adc87de6c26398f6a262da8a6970f; reviewed at 50516dd2905bccb21b0e473a6bc5b56c10b64acf:research_notes/owner_goal_20261016/reviews/p11_u3_quartic_u2_hilbert_7cda51/P11_U3_EXPLICIT_QUARTIC_INDEPENDENT_PAPER_REVIEW.md, blob 23a5e8f70bfcf9938f45f39f49fc9ea0c26260a7. Reuse that proved model/map rather than re-derive its entire prior paper.
- 4090e063926e770103afc4628ea40c8a8949cedb:research_notes/owner_goal_20261016/p11_uniform_u2_and_zero_form/P11_CORE_9_8_ZERO_CASSELS_FORM_OBSTRUCTION_PAPER.md, blob c77d71e7325b22d4bdd7a534ceaa45a4ca752c43, and a29ad230bfd4a94e305b9cdb4d3b046d7dcb88e6:research_notes/owner_goal_20261016/p11_mixed_higher_pairing/P11_CORE98_MIXED_HIGHER_PAIRING_ONE_BIT_CERTIFICATE_PAPER.md, blob dc70bbfa3c70d38b7c832c73e4bf205d9c7dff35. Their inherited Selmer/CT statements are not recomputed.
- Current normative Source f9b9dd965a3e03f97fe10887d1cdb0977c44f111:docs/PORTABLE_RESEARCH_PROTOCOL.md and P000/current residual-preservation contracts. Allocation reserve 2cbe7c9b43a1dae04ccf1cb3f01442c38b6ee17f; start afc23aa6bfe6bf1ed9b0956fcac8aa60fd06ce6b, verified immutable readback.

Fixed E: y^2=x(x-P^2)(x-Q^2), P=161,Q=127, root labels (0,P^2,Q^2) never silently sorted, D=P^2-Q^2=9792, S=P^2+Q^2=42050. U_b=(1,b,b), b=2 or 3. Inherited W=Sel_2, first form zero, abstract lifts exist; actual mixed bit e=beta(U2,U3), concrete four-cover and rank remain UNKNOWN. The specific new question: what compact exact certificate proves that an exported map is the right labelled two-cover and that its purported higher map is geometrically [2], rather than only of the right degree?

## 1. Two-square-witness theorem

Let k=Q (the proof holds over characteristic-zero fields), P Q (P^2-Q^2)b nonzero, E as above. Let H/k be smooth projective geometrically integral of genus one, and f:H->E a nonconstant k-morphism of degree four. Write x,y for its pulled-back functions in K=k(H). Then f is isomorphic *over this fixed E* to the canonical labelled C_b covering
  s1^2-b s2^2=P^2 t^2, s1^2-b s3^2=Q^2 t^2,
  x=(s1/t)^2, y=b s1 s2 s3/t^3
if and only if there are u,v in K with
  u^2=x, b v^2=x-P^2.
No independent third squareclass test is needed: w=y/(buv) in K then satisfies b w^2=x-Q^2, and the sign is coupled by y=buvw.

Proof: f nonconstant implies x,y and the two factors are nonzero as functions, although they can vanish at individual points. The displayed w identity follows directly from the curve equation. The rational map H->C_b, [u:v:w:1], satisfies both quadrics and the fixed map to E on a dense open. The complete intersection C_b is smooth projective genus one (for the stated nondegeneracy; e.g. its diagonal pencil has four distinct degeneracy parameters over the algebraic closure). The rational map extends uniquely to a morphism since H is smooth and C_b is proper. Degree multiplication with the known degree-four C_b->E gives deg(H->C_b)=1. A degree-one map between smooth projective curves is an isomorphism. Conversely pull back the two coordinates from an isomorphism over E. Thus the two witnesses plus degree and target-equation checks retain the full covering identification, not just Jacobian equivalence. At zeros/poles one uses the unique extended morphism, not division on every affine point. This theorem does NOT say the two witnesses alone prove degree four or local solubility.

Counterexample to label erasure: since H is geometrically integral, k is algebraically closed in K. If b is nonsquare in k then it stays nonsquare in K (a square root would be a constant algebraic over k). Consequently x-P^2 is nonsquare in K for a true C_b, while x is square. The wrong label that interchanges the first and second Kummer slots cannot pass the first witness; a square norm or unlabelled j-invariant cannot see this difference. This is a label-check obstruction, not a claim that E has such a rational self-automorphism.

## 2. Exact quadratic-function-field square test

For a binary quartic H with r^2=F(z), F nonsquare in k(z), let K=k(z)(r). For H0=A+B r with A,B in k(z), a witness H0=(p+q r)^2 is equivalent to:
- B=0: A is a square in k(z), or A/F is a square there (includes zero). This follows from 2pq=0.
- B != 0: Delta=A^2-B^2 F has a square root delta in k(z), and at least one of (A+delta)/2, (A-delta)/2 is a square in k(z). Such a square is nonzero since their product B^2F/4 is nonzero. Set p to its root and q=B/(2p). Then p^2+q^2 F=A and 2pq=B. Necessity uses delta=p^2-q^2 F.
In the B!=0 case at most one of the two candidates can be square, because their product is a nonzero square times nonsquare F. This is a deterministic algebraic reduction to ordinary rational-function square tests, not a new descent solver. Rational-function tests may use reduced numerator and denominator, factor exponents and the leading scalar squareclass; full factorization is not necessary if an explicit root witness is supplied and squared exactly. No asymptotic runtime claim; input/export costs remain to be measured.

## 3. Degree-four higher map: two-deck-involution certificate

Let C be an already bound two-cover of E, and H another smooth projective geometrically integral genus-one curve. Suppose g:H->C is a nonconstant k-morphism of degree four. If there are two distinct nonidentity k-automorphisms a,b of H, with a^2=b^2=id and g a=g b=g, then g is geometrically [2] after a uniquely induced identification J_H ~= J_C of Jacobians. Thus the composition H->C->E is a geometrically [4] covering of E, whose H^1(k,E[4]) class maps under [2] to the given H^1(k,E[2]) class of C.

Proof: over an algebraic closure choose a point H0 and take C0=g(H0). The pointed morphism becomes a separable isogeny of degree four between elliptic curves, by the rigidity lemma. Deck automorphisms are exactly kernel translations: the difference between a deck automorphism and the identity takes values in the finite kernel and hence is constant by connectedness. They form a group of order four over the algebraic closure. Two distinct nonidentity involutions imply that group is the Klein four group, so the kernel is the entire J_H[2], not cyclic of order four. The isogeny therefore factors uniquely through [2] by an isomorphism i:J_H->J_C. The induced Jacobian isogeny and [2] are defined over k, so uniqueness and Galois descent make i defined over k. Compose with the already bound identification J_C~=E. Choose C0 above O and H0 above C0. Relative to these choices the maps become [2] and [4]. For sigma in Gal(kbar/k), the torsor covering cocycle of H is sigma(H0)-H0 in E[4]; applying [2] gives sigma(C0)-C0, the cocycle of C in E[2]. This proves the labelled lift assertion. Conversely, if the morphism is geometrically [2] and J_C[2](k)=J_C[2](kbar), the kernel translations are defined over k via the torsor action, hence such a pair exists. No choice of a k-rational point on H or C is required.

Degree alone is insufficient: over an algebraic closure quotient an elliptic curve by a cyclic subgroup generated by a point of order four; the separable degree-four quotient map has only one nontrivial deck involution and cannot be converted into [2] by isomorphisms. The counterexample distinguishes the covering type, not the actual core's arithmetic bit.

A verifier can use rational function formulas for a,b, check preservation of the curve, nonidentity/distinctness, involution identities and g-invariance in the function field. If the exported intersection of quadrics comes with linear representatives, preservation of the pencil can support these tests, but equality as PGL matrices alone is not used to infer the restriction to the curve. Need also the actual map-to-E and commutation with f_C; if maps are undefined in charts, prove unique extension on the smooth projective models. Local solubility of H at all places is a separate indispensable condition for Sel_4 membership. This certificate is not a local-point oracle or a CT evaluation.

## 4. Concrete reusable positive test at the frozen Q3

For the reviewed binary quartic r^2=F(z)=3 z^4+84100 z^2+31961088 (z=Z/W), the existing map is
  x=r^2/(4z^2),
  y=r(D^2-9z^4)/(24z^3).
The two-square certificate is u=r/(2z), v=(3z^2-D)/(6z). The forced third witness is w=(-3z^2-D)/(6z). Signs agree with the frozen map. The numerator identities 3F-12P^2 z^2=(3z^2-D)^2 and 3F-12Q^2 z^2=(3z^2+D)^2 are exact. The map x on the rational z-line has degree four (F has degree four, F(0) nonzero, denominator z^2 coprime); z on the quartic has degree two, so deg(x:H->P1)=8 and the map to E has degree four because x:E->P1 has degree two.

Put c=D/3=3264. Two explicit deck involutions on the weighted projective quartic are
  A:[Z:W:R] -> [-Z:W:-R],
  B:[Z:W:R] -> [cW:Z:-cR].
They are regular automorphisms since their inverses are themselves up to weighted projective scaling (B^2 scales by c). The quartic relation is preserved because F(cW,Z)=c^2 F(Z,W). They are distinct and nonidentity on the generic function z, which goes respectively to -z and c/z. On the affine chart A changes both z and r signs. For B, z'=c/z and r'=-c r/z^2; using D=3c directly gives x'=x and y'=y. Hence the four deck transformations are explicitly retained. This is a new certificate representation of the *known two-cover*, not a construction of the missing four-cover. It can serve as a fixed positive calibration case for the two-involution verifier, and the cyclic-isogeny example is its negative calibration case.

## 5. Supplementary exact coefficient verification

Executed in the current V8 code-mode on the fixed external quartic, not on any actual higher-cover or physical BRC state. No point search, residue enumeration, Magma/other CAS invocation or new classical propagation. Forty-eight coefficient equalities in eight polynomial identities passed; this is a limited arithmetic cross-check of section 4, not the proof of the general lemmas. Code below reproduces the checks.

```js
function verify(){
 const P=161n,Q=127n,b=3n,S=P*P+Q*Q,D=P*P-Q*Q,c=D/b;
 const F=[D*D/b,0n,2n*S,0n,b],add=(a,d)=>Array.from({length:Math.max(a.length,d.length)},(_,i)=>(a[i]||0n)+(d[i]||0n)),scale=(a,k)=>a.map(v=>k*v),mul=(a,d)=>{let r=Array(a.length+d.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<d.length;j++)r[i+j]+=a[i]*d[j];return r;};
 let checked=0;
 function eq(a,d,label){let n=Math.max(a.length,d.length);for(let i=0;i<n;i++){checked++;if((a[i]||0n)!==(d[i]||0n))throw Error(label+" coeff "+i);}}
 const z2=[0n,0n,1n],M=[-D,0n,b],N=[D,0n,b],V=[D*D,0n,0n,0n,-b*b];
 eq(add(scale(F,b),scale(z2,-4n*b*P*P)),mul(M,M),"x-P2");
 eq(add(scale(F,b),scale(z2,-4n*b*Q*Q)),mul(N,N),"x-Q2");
 eq(mul(M,N),scale(V,-1n),"product sign");
 eq(mul(F,mul(mul(M,M),mul(N,N))),mul(F,mul(V,V)),"curve numerator");
 eq(F.map((v,i)=>F[4-i]*c**BigInt(4-i)),scale(F,c*c),"B preserves quartic");
 eq(V.map((v,i)=>V[4-i]*c**BigInt(4-i)),scale(V,-c*c),"B reverses even numerator");
 eq(F.map((v,i)=>v*((i%2)?-1n:1n)),F,"A preserves quartic");
 eq(V.map((v,i)=>v*((i%2)?-1n:1n)),V,"A preserves numerator");
 if(b*c!==D||P===Q||D===0n||F[0]===0n||F[4]===0n)throw Error("fixed input");
 return {P:String(P),Q:String(Q),b:String(b),D:String(D),c:String(c),F:F.map(String),coefficient_assertions:checked,failures:0,scope:"fixed external quartic polynomial identities only; no point search, local lifting, Magma or native BRC computation"};
}
```

Actual output: {"P":"161","Q":"127","b":"3","D":"9792","c":"3264","F":["31961088","0","84100","0","3"],"coefficient_assertions":48,"failures":0,"scope":"fixed external quartic polynomial identities only; no point search, local lifting, Magma or native BRC computation"}.

## 6. Research continuation and authority

The two-square certificate preserves ordered Kummer class and the sign-coupled third coordinate; the deck-group certificate distinguishes multiplication type from degree. These directly sharpen the existing bridge's open requirement to bind the actual returned model and maps. They do not remove the need for authentic exporter output, all-place local solubility, correct CT formula, full support, actual invariant and independent review. No claim of historical novelty or universally lower total cost.

Next when this mother is allocated: compare these certificates with the latest exact P11 checkpoint and audited export format; if actual higher-cover equations/map exist, ask for two rational deck involutions or equivalent function-field witnesses and verify without assuming that a degree-16 map alone establishes a lift. No scientific POST, repeat of the one-shot task, or stopped233 recovery follows automatically. Actual e, rank and Sha remain unknown; native BRC correspondence not claimed.

Control: at 2026-12-01T23:36:54Z owner read original request r4-c3457c42-owner-read RUNNING and exact P11 task read r4-c3457c42-exact-p11-read QUEUED. Those are read-only requests, not execution claims. Prior own budget record YIELDED with no protected native execution and no active budget entry for this worker before reserve. This work is independent portable and changes no Task/CLAIM/Result/Activity. Activity association and independent review remain pending; no other owner is preempted. Current owner/Task receipts and latest checkpoint comparison are separate outstanding checks until their actual replies.
