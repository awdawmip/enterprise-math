# P46 R106: Frobenius normalization and a 7-adic obstruction to the global unitary C3 action

Date: 2026-12-02. Author: EM-DIRECT-780BBE, portable independent research, Activity RA-0ABD84561C86E53067DB0322. Mother EM-FREE-F6D046-RAMANUJAN-GEOMETRY. Not independently reviewed. No native CLAIM, Result or task state change.

## Source and scope

Frozen science: 574f53c7b37ae6703ade390df851d8822af6364c. Current task publication TP2-402BA15B13CB1466DCBD, task RS-EMF6D046-R106-TWO-ADIC-HERMITIAN-UNITARY; taskbook at 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/EMF6D046_R106_TWO_ADIC_HERMITIAN_UNITARY_GEN2_20260909.md, blob 7d43604d8dacfebdc7308629b2a87cfb35f3b1d3. Original researcher EM-EMF6D046-5A2844. Exact owner observation r6-28ca7c9b-r106-exact-owner: HANDOFF_READY, NEEDS_DISPATCH, no actor/claim. Prior portable frontier e4b56da8f0e2cc54b44b0173abdd0fc492593053:research_notes/portable_direct/2026-12-02_r2_p46_r106_local_unitary_global_order3_b4720b00.md, blob 77c5e33d1e297485078812dfa49aa85364be4928. Consume its local diag(1,2) classification and global orbit criterion. The present work addresses its still-open global existence of an order-three polarized automorphism, not the already-known local C3.

All statements below are conditional on the frozen P46 data: P over algebraic closure of F7 with polarization lambda defined over F7, D=ker(lambda) is F4 as F2-space with unramified central O_u/2 action; End^0(P)=M2(F), F=Q(alpha), alpha a root of h(T)=T^4+5T^3+245T+2401, alpha conjugate(alpha)=49, F^+=K=Q(x)=Q(sqrt(417)), x=alpha+conjugate(alpha), x^2+5x-98=0, roots of unity in F are exactly ±1. Frobenius pi_7=J in M2(F) with J^2=alpha I, alpha generates F4 on D. Rosati is positive CM unitary. These are fixed inputs, not new computations of the original geometry. P000 unchanged; abstract arithmetic geometry, not native physical computation.

## 1. A squareclass obstruction at a prime above 7

The two simple roots of x^2+5x-98 mod 7 are 0 and 2; choose the completion K_v=Q7 corresponding to 0. Since the product of roots is -98, the root x at this completion has valuation exactly 2. Beta=alpha/7 satisfies beta^2-(x/7)beta+1=0. Mod 7 this becomes X^2+1, irreducible over F7. Thus F_w=Q7(beta) is unramified quadratic, beta is a unit, and normalized v_w(alpha)=1. In particular alpha/c is not a square in F for c=1,-1,-2,-3 (each has even, indeed zero, valuation).

Consequently F[J]=F(sqrt(alpha)) is quadratic, and cannot contain a primitive cube root of unity: such containment would make it equal to F(sqrt(-3)), which would require alpha/(-3) to be a square. The centralizer of the nonscalar J in M2(F) is F[J].

## 2. Global finite group, determinant-one reduction and Frobenius action

Let G=Aut(P,lambda). It is finite by positive Rosati trace form on the integral End(P) lattice (the norm of every unitary element is fixed). Its induced action rho on D lands in F4^times=C3 by central O_u-linearity. The Frobenius conjugation sigma(g)=JgJ^{-1} is an automorphism of G because the polarization descends to F7; sigma^2=1 because J^2 is central. On D, J is invertible and F4-linear (commutes with alpha), so rho(sigma(g))=rho(g).

All determinants in G are roots of unity in F, hence ±1. If rho is surjective then so is its restriction to G1=G intersect SL2(F), since squaring a preimage of a generator yields an element of determinant one still with nontrivial image. At a complex embedding, the positive Hermitian Rosati form conjugates G1 into SU2. It contains -I and projects to a finite rotation group H in SO3 (SU2 acts by conjugation on the real traceless Hermitian 2x2 space, kernel ±I). The image on D factors through H since -I is trivial mod 2.

For completeness, only cyclic and tetrahedral rotation groups admit a C3 quotient. For a nontrivial finite rotation group of order N, count pairs of nonidentity rotation and fixed pole: exceptional pole-orbit stabilizers have orders m_i>1, and sum_i(1-1/m_i)=2(1-1/N). There are two or three exceptional orbits. In the two-orbit case both m_i=N, giving cyclic. The three-orbit case has ordered triples (2,2,n),(2,3,3),(2,3,4),(2,3,5). The first is dihedral (cyclic index two axis stabilizer and remaining elements order two; n=2 is the Klein group), so no C3 quotient. The (2,3,4) and (2,3,5) cases have respectively N=24,60 and exactly 8,20 elements of order divisible by three (count the order-three poles, two poles per axis and two order-three rotations per axis). A C3 quotient needs respectively 16,40 such elements outside its kernel, impossible. The (2,3,3) case has N=12 and its action on an orbit of four poles of stabilizer order three is faithful (no nonidentity rotation fixes four distinct points). It is thus the index-two subgroup A4 of S4. These conclusions follow solely from the finite rotation count.

## 3. Both possible C3 cases contradict the valuation

Cyclic projective case: G1 itself lies in the preimage torus of the fixed rotation axis, so is cyclic. Its unique order-three subgroup has a nonidentity element g. Since F has no primitive cube root, its minimal polynomial over F must be T^2+T+1 (degree at most two). Hence its action on D is nontrivial: if it were the identity, the same relation on D would give 1+1+1=1=0 in characteristic two. Frobenius conjugation must fix g rather than invert it because it preserves rho. Then g lies in F[J], contradicting section 1.

Tetrahedral projective case: H=A4. The induced automorphism of H preserves the quotient H/V4=C3 (the kernel is the unique order-four Sylow 2 subgroup), and squares to identity. Aut(A4)=S4: an automorphism permutes the four Sylow 3 subgroups; if the permutation is identity, equivariance and the faithful A4 conjugation action on these subgroups force the automorphism to be identity. Conjugation by S4 realizes all 24 possibilities, since its centralizer of A4 is trivial. Exactly the inner automorphisms preserve H/V4 pointwise: even permutations act trivially on the abelian quotient, an odd transposition inverts the image of a suitable 3-cycle. Hence the induced automorphism of J is conjugation by projective k of order dividing two (A4 has trivial center). Lift k to G1, choosing I when the action is identity; then k^2=±I.

For each g in G1, JgJ^{-1} and kgk^{-1} differ by a sign. This defines a sign character, trivial on -I and every order-three element. Those elements together with -I generate G1, because their projective images generate A4 and each order-three rotation has one order-three lift. The sign is therefore always +1. Consequently k^{-1}J centralizes G1. Since the group is nonabelian and unitary, it is irreducible over C (a common invariant line and its orthogonal complement would give a commuting diagonal group). Schur's lemma makes the centralizer scalar; in M2(F) it is F I. Write J=kz with z in F^times. Then alpha=±z^2, contradicting section 1.

Both cases fail. Thus rho(G)=1. The predecessor's exact global orbit criterion identifies the polarized isomorphism classes of the three quotients A_l=P/l with G-orbits on lines in D. They are therefore three pairwise nonisomorphic geometric principally polarized abelian varieties, although all three local principalizations are equivalent under the local C3 action.

For clarity, the global orbit criterion concerns actual polarizations, not arbitrary unpolarized isomorphisms. For a polarized isomorphism phi:A_i->A_j, g=f_j^{-1}phi f_i is a rational unitary and sends intermediate Tate lattices M_i to M_j. The maximal O_u-stable submodule of M_i is the original L, because the quotient line in F4 admits no nonzero O_u-stable submodule. Thus g preserves L, and at the other 2-adic prime the lattice is unchanged. The endomorphism 2g is integral via the complementary degree-two isogeny; its action kills P[2] by T2-integrality of g, hence divides by [2] in End(P); likewise for g^{-1}. Conversely an integral polarized automorphism carrying the lines descends through the quotient. This is the previously proved criterion, not a separate new claim.

## 4. Further bound on the global polarized group

No element of G of order three can exist: its quadratic minimal polynomial would force nontrivial rho as above. For an odd prime l dividing |G1|, Cauchy's theorem supplies an element with eigenvalues zeta_l and zeta_l^{-1}. Its trace is in F and fixed by CM conjugation since its inverse has the same trace. Thus Q(zeta_l+zeta_l^{-1}) is a subfield of K, so (l-1)/2 divides 2. Only 3 or 5 are possible; 3 is excluded, and 5 would require K=Q(sqrt(5)), false. Likewise no order 2^k with k>=3 is possible: k=3 would require Q(sqrt(2))=K, and larger k gives real cyclotomic degree >=4. Hence G1 is a 2-group of exponent <=4. Its projective image has exponent <=2, so is abelian and simultaneously orthogonally diagonalizable in SO3, with at most four elements. Therefore |G1|=2,4,or 8; if 8, it is Q8 (lifts of distinct projective involutions square to -I, and their product also squares to -I, implying anticommutation).

Exclude Q8 as follows. Choose generators a,b with a^2=b^2=-I and ab=-ba. Conjugation by J has order dividing two, so its permutation on the three axis pairs {±a},{±b},{±ab} is identity or a transposition. In the identity case, signs are determined by those on a,b, and all four possibilities are inner by k in Q8 with k^2=±I. In the transposition case relabel a,b as the swapped axes (choose signed generators with their product the remaining axis). Then J sends a to eps b, b to eps a for the same eps=±1, and ab to -ab. Conjugation by k=a+eps b realizes precisely this action, and k^2=-2I. In either case k^{-1}J centralizes the irreducible Q8 group, so J=kz for z in F^times. This would give alpha/c square with c=±1 or -2, excluded by section 1. Thus G1=C2 or C4, and |G|<=8 by the determinant quotient of size at most two. This bound does not assert an exact group type.

## 5. Evidence and continuation

Independent author derivation, not independent review. The finite checker below exhausts A4 ordered generator images, tests the full multiplication table for each induced automorphism, and checks modular roots at 7 and 343. It corroborates the two finite ingredients, not the entire global proof; the valuation and group classification above are analytic. All operations are exact integers or finite permutations. No actual global End(P) integral Gram/order was reconstructed. The exact polarized automorphism group (within the bound), theta/Jacobian status and unpolarized isomorphism question remain open; the three polarized orbit classes are resolved under the frozen inputs. Next: use this obstruction in R107 to compute the three distinct theta data, or determine exact residual order-two/four automorphisms from the actual endomorphism order. Preserve the frozen assumptions and obtain independent mathematical review before project acceptance.


```javascript
function verify(){
 const perms=(a)=>a.length===0?[[]]:a.flatMap((v,i)=>perms(a.filter((_,j)=>i!==j)).map(t=>[v,...t]));
 const S=perms([0,1,2,3]), id=[0,1,2,3], key=x=>x.join(""), comp=(x,y)=>y.map(j=>x[j]), inv=x=>id.map(j=>x.indexOf(j)), parity=x=>x.reduce((s,v,i)=>s+x.slice(i+1).filter(w=>w<v).length,0)%2, conj=(g,x)=>comp(comp(g,x),inv(g));
 const A=S.filter(x=>!parity(x)), ord=x=>{let a=id,k=0;do{a=comp(a,x);k++}while(key(a)!==key(id));return k;};
 const s=[1,0,3,2], t=[1,2,0,3], V=A.filter(x=>ord(x)<=2), vkeys=new Set(V.map(key)), cls=x=>vkeys.has(key(x))?0:V.some(v=>key(comp(v,t))===key(x))?1:2;
 let maps=0,preserve=0,invert=0,inner=0,invPreserve=0;
 for(const u of A.filter(x=>ord(x)===2))for(const v of A.filter(x=>ord(x)===3)){
   const M=new Map([[key(id),id]]),Q=[id];let ok=true;
   for(let i=0;i<Q.length;i++){const a=Q[i],b=M.get(key(a));for(const [r,w] of [[s,u],[t,v]]){const x=comp(a,r),y=comp(b,w),k=key(x);if(M.has(k)){if(key(M.get(k))!==key(y))ok=false;}else{M.set(k,y);Q.push(x);}}}
   if(!ok||M.size!==12||new Set([...M.values()].map(key)).size!==12)continue;
   for(const a of A)for(const b of A)if(key(M.get(key(comp(a,b))))!==key(comp(M.get(key(a)),M.get(key(b)))))throw Error("not homomorphism");
   maps++;const pres=A.every(a=>cls(M.get(key(a)))===cls(a));const invs=A.every(a=>cls(M.get(key(a)))===(3-cls(a))%3);
   const inn=A.some(g=>A.every(a=>key(conj(g,a))===key(M.get(key(a)))));if(pres!==inn)throw Error("not inner iff preserve");
   if(pres)preserve++;if(invs)invert++;if(inn)inner++;
   const invol=A.every(a=>key(M.get(key(M.get(key(a)))))===key(a));if(pres&&invol)invPreserve++;
 }
 const roots7=Array.from({length:7},(_,i)=>i).filter(x=>(x*x+5*x-98)%7===0);const betaRoots=Array.from({length:7},(_,i)=>i).filter(x=>(x*x+1)%7===0);const roots343=Array.from({length:343},(_,i)=>i).filter(x=>(x*x+5*x-98)%343===0);
 if(maps!==24||preserve!==12||invert!==12||inner!==12||invPreserve!==4||roots7.length!==2||betaRoots.length!==0||roots343.filter(x=>x%7===0).some(x=>x%49!==0||x===0))throw Error("check failure");
 return {A4_size:A.length,ordered_generator_pairs:24,automorphisms:maps,quotient_preserving:preserve,quotient_inverting:invert,inner,quotient_preserving_order_divides_2:invPreserve,roots7,roots343,betaRoots,roots_mod343_over_zero:roots343.filter(x=>x%7===0)};
}
console.log(JSON.stringify(verify()));
```

Actual author check: `{"A4_size":12,"ordered_generator_pairs":24,"automorphisms":24,"quotient_preserving":12,"quotient_inverting":12,"inner":12,"quotient_preserving_order_divides_2":4,"roots7":[0,2],"roots343":[44,294],"betaRoots":[],"roots_mod343_over_zero":[294]}`.
