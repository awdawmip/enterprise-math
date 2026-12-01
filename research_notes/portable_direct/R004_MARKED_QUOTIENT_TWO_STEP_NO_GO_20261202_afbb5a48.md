# R004: marked quotient calculus and sharp two-step residual collision

Status: AUTHOR_ANALYTIC_PROOF / AUTHOR_EXACT_FINITE_CHECK / NOT_REVIEWED. Independent portable informed research, not a formal Task claim, Result, review, or Foundation promotion. Author: ChatGPT, TASK_RESEARCH worker 6aca19ad73b48191855f3936035e18f4, native researcher identity unconfirmed. Platform run afbb5a48-4a0c-8320-8b68-6ad8eacab582. Budget mother OBJ-EARLY-BOTTLENECK-REVISIT-20260930; reserve 452f1899df7129d7ffe4033729690b274a2094d1, start 642bd8a272ac8dccfd251dd1fc93332ce2a09286. Owner inventory request equal-share-afbb5a48-owner-inventory SUCCEEDED, INV-f39a7ce9d92a5931b3cf1cfc77b3e365, as of 2026-12-01T19:27:04.427241Z: 552 tasks, no RUNNING entries in the returned projection. No protected execution adopted.

## Frozen inputs and comparison

- Original R004 scientific definition: awdawmip/chatgpt-global-knowledge@8c863c7ec308cfc74dc325af21e41da24d0f10a7:journal/enterprise-math/2026-08-10/20260810T233000+0800-r004-padic-structural-target-defect.md, blob 26f45d4267e192614943d3c93c765161c01802b2.
- Exact taskbook 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RS-R004-PADIC-TARGET-DEFECT-RESIDUAL-PROFILE-20260930.md, blob 0e100305f7c4f964e205d17093e21c1c12430cdc, publication TP2-2F73D1BB1AAA29EF4FCD.
- Author B74C91 checkpoint 2f4fbc7f7ff52b64c4e573ce45d1a03ed2c183b5:research_notes/early_bottleneck_revisit/20260930_EM_DIRECT_B74C91.md, blob 74f7fa8a1bf2f7ba20adca484ba4c48145002e1e. Current early_bottleneck_revisit directory contains this checkpoint only at the inspected listing; search for R004 returned no code excerpts, not proof of global novelty.
- Residual-fidelity contract ff1e5a5862eba2eb7cd0c6d9159a7191aa2f8fec:definitions/RESIDUAL_FAITHFUL_DISCRETE_RELATIONAL_SYSTEM.json, blob de980f972de840c55d2535dbf4e40be7e03659ed; BRC transport extract at same commit research_notes/BRC_TRANSPORT_RESIDUAL_EXTRACTED_RESULT_20260919.md, blob c9e799cc62603b3594a84b56a72c583cdeb64d0e. Reuse observer-scoped preservation and association principle, not the positive-mass affine implementation in this additive finite-module setting. Classical finite-ring algebra is an external auxiliary, not a new X6 coordinate or native BRC experiment. P000 frozen, not reinterpreted.
- Known result (not new): layer profile c_j(D)=dim_Fp(p^(j-1)D/p^jD) is coordinatewise monotone under surjective restriction and reconstructs the invariant factors; scalar Delta=sum c_j already known neither generally submodular nor supermodular.

## 1. Exact composition theorem for marked quotient

Let R=Z/p^K, p prime, K>=1, I finite, V=R^I in row convention. A and B are fixed observation and target matrices with I columns, and b is the number of target rows. Let Q=V/Row(A), q_i=[e_i], f:R^b -> Q, u -> [uB]. Write D=im f, and for S subset I let L_S=sum_{i in S} R q_i. A hidden-set reduction removes the coordinates S=I\H (retaining hidden set H). The natural projection V -> R^H has kernel span(e_i:i in S). Its induced quotient isomorphism is

Q/L_S ~= R^H/Row(A_H).

Consequently the exact missing-target module and labeled target query kernel are

D_H ~= (D+L_S)/L_S ~= D/(D intersect L_S),
K_S=f^{-1}(L_S) subset R^b,
D_H ~= R^b/K_S.

Proof: quotienting V by Row(A)+span(e_i:i in S) and applying the first isomorphism theorem gives the first isomorphism. Under it f maps to u -> [uB_H]. Its image is precisely the given R004 D_H. The two image/quotient formulas follow from the first/second isomorphism theorems. This holds including H=empty, A/B zero, arbitrary nonfree submodules, and all K.

For sequential removals S and T, the second quotient sends the surviving coordinate generators and target map to their images. The final quotient is exactly Q/L_(S union T) by the third isomorphism theorem. If additionally new observation rows are supplied as labeled coefficient vectors v in R^I (and then restricted to remaining coordinates), quotient by their images sum v_i q_i. This commutes with coordinate deletion after projecting these rows. Thus the marked carrier (Q,(q_i),f), not the abstract defect module D alone, supports all finite sequences of deletion and additive observation refinement and all labeled linear target-preservation queries. For deletion only it is enough to keep the marked cyclic submodules R q_i. For reintroducing removed coordinates or removing a previously added observation constraint, do not use the already-quotiented current state as if invertible: retain a marked parent presentation plus the active set of deletion/refinement operations. This is an exact sufficient carrier, not a claim of lower asymptotic computation cost.

For deletion-only and fixed target-row coefficients, the family (K_S) indexed by all subsets S is an exact minimal *observational equivalence invariant*: two states with same I and b are indistinguishable for every future deletion S and every labeled query u iff K_S agree for every S. Necessity: any distinct kernels contain a coefficient vector in their symmetric difference, producing different Boolean preservation queries. Sufficiency: membership u in K_S determines all such queries, and R^b/K_S gives the full layer profile. This states the coarsest equivalence, not a minimal bit encoding. Storing all kernels may cost exponentially many entries. No global compression/speedup is claimed.

## 2. Strong same-profile collision, even all one-step labeled maps agree

For any p,K and 0<=t<K, put a=p^t, d=K-t, I={1,2,3}. Keep B=(a,a,a) fixed. Compare A_X=(1,0,0) and A_Y=(0,1,0). At full I, and at each of the three labeled two-element H, at least one coordinate of B remains outside the unit-coordinate row span of A. The image of the target coefficient s then vanishes exactly when s a=0, i.e. s in p^d R. Both have D_H ~= R/p^d R, layer vector d initial ones then zeros. All immediate labeled restriction maps are the identity on the common coefficient quotient R/p^d R. Their kernels inside D are zero, so knowing every single-coordinate deletion kernel, their sums, and all one-step profiles still fails to determine two-step behavior.

After deleting coordinates 2 and 3, H={1}. In X, A_H=(1) and D_H=0. In Y, A_H=(0) and D_H=(a)~=R/p^d R. Hence the target query for coefficient 1, the defect, and every active layer differ. This also gives explicit failure of K_{S union T}=K_S+K_T for the corresponding coefficient kernels in X: K_{ {2} }=K_{ {3} }=p^d R but K_{ {2,3} }=R. In Q the correct operation is intersection with the sum of ambient marked cyclic modules, not sum of intersections.

Minimal coordinate count for a discrepancy *strictly beyond* all labeled one-step kernels and profiles in this deletion-only language: n=3. For n<=2 all subsets are full, immediate deletions, or empty (the empty defect is always zero and every coefficient query vanishes). The example is valid already over F_p and uses a single observation row and target row; for the frozen higher-depth cases K>=2 it gives the same sharp count. This is not a claim of minimal coefficients for all other languages.

Adding hidden coordinates: even a complete current labeled target module at H={1} cannot generally reconstruct a larger hidden set without parent data. For example A=0, B_X=(0,0), B_Y=(0,1); at H={1} both have zero target and identical observations, while H={1,2} differs. This proves a separate extension-language information loss.

## 3. Every active p-adic layer fails both submodularity and supermodularity

For fixed p,K and any 1<=j<=K choose 0<=t<=K-j, a=p^t. For two coordinates and A=(1,1), B=(0,a), both singleton defects vanish and the full quotient has cyclic exponent K-t (subtract the first coordinate using A, leaving the target generator in the second). Thus c_j({1})+c_j({2})-c_j({1,2})-c_j(empty)=-1: violates submodularity. With A=(0,0), B=(a,a), both singletons and full set have the same exponent K-t, empty zero, so the same gap is +1: violates supermodularity. This also disproves either property for every nonempty prefix sum of layers, since the gaps then equal minus or plus min(prefix length,K-t). These examples preserve coordinate monotonicity. No one-element ground set can violate either modularity inequality (all pairs are nested), so two coordinates are minimal. This is a layer-by-layer strengthening of the older scalar negative result, not a new proof of the scalar result.

## 4. Exact executed verification

The following no-IO JS body was executed via new Function. It explicitly enumerates every scalar multiple of each observation row and every target coefficient; no floating approximation, randomized search, or unverified primality is used. The coefficient quotient is cyclic here, so the order determines its profile. q<=625, multiplication stays within exact JS integer range. The checked families use p=2,3,5, K=2,3,4 and every 0<=t<K. 27 parameter cases, 648 profile/kernel evaluations, 999 profile/kernel and one-step equality assertions (counted per comparison block), 27 two-step collisions, 57 submodular and 57 supermodular layer violations. All assertions passed. This is a regression of the explicit family, not an exhaustive search of all matrices; the minimal dimension and universal p,K results follow from the proofs.

```js
function profile(q,p,K,A,B,H){
 const restrict=v=>H.map(i=>v[i]);
 const a=restrict(A), b=restrict(B);
 const row=new Set(Array.from({length:q},(_,s)=>a.map(x=>s*x%q).join(",")));
 const kernel=[];
 for(let s=0;s<q;s++) if(row.has(b.map(x=>s*x%q).join(","))) kernel.push(s);
 let e=0,order=q/kernel.length;while(order>1){if(order%p)throw Error("nonprimary");order/=p;e++}
 return {kernel,profile:Array.from({length:K},(_,j)=>+(j<e))};
}
function run(){
 let cases=0,profiles=0,comparisons=0,submod=0,supermod=0,collision=0;
 for(const p of [2,3,5])for(const K of [2,3,4]){
 const q=p**K;
 for(let t=0;t<K;t++){
  const b=p**t, B=[b,b,b], A1=[1,0,0], A2=[0,1,0], all=[0,1,2];
  for(const H of [all,[0,1],[0,2],[1,2],[0],[1],[2],[]]){
   const x=profile(q,p,K,A1,B,H),y=profile(q,p,K,A2,B,H);profiles+=2;
   const expected=(A,H)=>H.some(i=>A[i]===0)?K-t:0;
   for(const [z,A] of [[x,A1],[y,A2]]){const e=expected(A,H); if(z.profile.some((v,j)=>v!==+(j<e)))throw Error("profile");if(z.kernel.length!==p**(K-e)||z.kernel.some(s=>s%p**e))throw Error("kernel");comparisons+=2}
   if(H.length>=2||H.length===0){if(JSON.stringify(x)!==JSON.stringify(y))throw Error("one-step");comparisons++}
   if(H.length===1&&H[0]===0){if(x.profile[0]!==0||y.profile[0]!==1)throw Error("two-step");collision++}
  }
  for(const [A,B,kind] of [[[1,1],[0,b],"sub"],[[0,0],[b,b],"super"]]){
   const c=[[0],[1],[0,1],[]].map(H=>profile(q,p,K,A,B,H).profile);profiles+=4;
   for(let j=0;j<K-t;j++){let gap=c[0][j]+c[1][j]-c[2][j]-c[3][j];if(gap!==(kind==="sub"?-1:1))throw Error("modularity");if(kind==="sub")submod++;else supermod++}
  }
  cases++;
 }
 }
 return {cases,profiles,comparisons,collision,submod,supermod}
}
return run();
```

Observed output: {"cases":27,"profiles":648,"comparisons":999,"collision":27,"submod":57,"supermod":57}.

## 5. Cost and remaining question

The profile has K entries <= min(b,|I|), or at most K ceil(log2(min(b,|I|)+1)) bits in a fixed-width encoding. A straightforward marked presentation keeps A and B (at most (r+b)|I| ceil(log2(p^K)) bits for r observation rows, ignoring fixed shape metadata), and an active-set bit vector plus any added observation rows. A reduced Q presentation with each marked coordinate/target image can be smaller in some instances, but its construction and update require exact normal form and map transport; no cost saving is established. Storing all kernels K_S is an exact conceptual invariant, with up to 2^|I| submodules, and is not recommended as a generic efficient encoding. Next: isolate classes of presentations with bounded interaction width for the intersections D intersect L_S; test a compact exact representation that preserves all marked query kernels, account for construction and update, and investigate whether higher-order deletion collisions require increasing width. Do not repeat scalar/layer monotonicity or the explicit three-coordinate no-go. The original Task and parent remain open; independent review, Activity association, and general resource advantage pending.
