# R004 — exact exterior-context equivalence and optimal separator-state information

Status: AUTHOR_PROVED / AUTHOR_EXACT_FINITE_CHECK / NOT_REVIEWED. Informed portable Driver EM-DVR-DEBB5E, own existing activity RA-F4BCAF5C06964965C91555CF. Budget mother OBJ-EARLY-BOTTLENECK-REVISIT-20260930; actual platform run 3f7551c2-01c8-8324-93aa-479854f92fd7. Reserve be70b290ad16a7b997925aeaca4f830b54cc39a5, start bf9ad8743a09c27520b5d819495181c4179ce011, both exact immutable ledger readback. No formal task CLAIM, no independent decisive review, no new native BRC execution.

## Frozen input and actual scope

Read the complete prior note c2d560c9b23b1c9d2486f9ef77fe796802808e00:research_notes/portable_direct/R004_SEPARATOR_RELATION_DYNAMIC_DEFECT_20261202_3f38023f.md (blob 942ea3811e635e85ed5ca87d3b3d83fa42d592b2), authored by the informed TASK_RESEARCH worker 6aca19ad73b48191855f3936035e18f4, native researcher ID unconfirmed in that source. Its exact separator-relation theorem retains the globally labeled target coefficients u and boundary observation-row coefficients x; previous source contains fixed taskbook and upstream provenance, which remain unchanged. We address its explicit open frontier on minimum boundary/label cost, not its already-completed separator join. This is ordinary finite-ring algebra on the declared auxiliary module, not a transfer to native heartbeat dynamics. No novelty beyond this scoped continuation claimed.

Let R=Z/p^K, p prime, K>=1, q=p^K. Let b>=1 be the number of target coefficient labels and w>=0 the number of separator coefficient labels, d=b+w. At a fixed cut, the exact inside relation M is a submodule of R^b direct sum R^w. A lawful outside homogeneous linear context gives another submodule N on exactly these shared labels by existential elimination of outside internal coefficients. The joined root's labeled target membership relation is
F_N(M)=pi_u(M intersect N) in R^b.
Equality of this root relation includes every labeled membership query and hence the root defect quotient and its layer profiles. The class of contexts here is ALL finite homogeneous linear equation contexts over R, with no fixed bound on the number of outside columns; an arbitrary fixed exterior or a fixed original matrix family can admit further compression. The state under study must stand in for the inside relation without reading its original equations again. This is an interface-information result, not a lower bound on the runtime of incremental Smith reduction or on a representation which can access the full frozen input.

## 1. Realizability

Every submodule M of R^d is the kernel of a homogeneous matrix over R: use modular Smith elimination on its generating columns (the operation justified in the cited source). In some invertible coordinates it is the direct sum of ideals p^e_i R, 0<=e_i<=K, including the zero ideals e_i=K. The condition on coordinate i is p^(K-e_i) v_i=0, where exponent K is zero as a ring coefficient. Transform these equations back by the invertible coordinate change.

Each such equation is realized as one inside or outside coordinate equation x A_i = u B_i (move terms to opposite sides). To ensure every named boundary row touches both sides even when an equation happens to omit it, on each side append a separate dummy coordinate x_j-y_j=0 with a fresh internal observation coefficient y_j supported on just that coordinate. This is an existential tautology and does not restrict (u,x). The boundary consists exactly of the w named shared rows. Use the cut as a binary tree split; internally only the w named rows can cross any further cut, since the added internal rows have singleton support. Thus the construction has observation separator width at most w (exactly w at the distinguished cut if w>0). This realizes any M and any exterior N including every cyclic submodule.

## 2. Exact universal-context equivalence theorem

For all M,M' <= R^d,
[F_N(M)=F_N(M') for every submodule N] iff
[M=M' or pi_u(M)=pi_u(M')={0}].
In fact cyclic N alone suffice to distinguish all distinct nonzero-projection classes. No ambient field assumption and no cancellation by a nonunit are used.

Proof. Identical M are clearly equivalent. If both projections are zero, every exterior root membership set is {0}, since all equations are homogeneous and the zero vector is in every submodule.

Conversely suppose a point z=(u,x) with u != 0 belongs to M but not M' (or interchange them). Take N=Rz. The root accepts u for M. If the other root accepts the same labeled u, some a z in M' has a u=u. Choose a nonzero target coordinate u_i; write u_i=p^t c with t<K and unit c. Then (a-1)p^t=0 mod p^K, hence a=1 mod p^(K-t), in particular a is a unit. Multiplying a z by a^{-1} within M' gives z in M', contradiction. This cyclic context is realized by the preceding construction. This argument works for a nonprimitive u as well.

It remains to see that distinct M,M' with at least one nonzero projection differ on a point with nonzero u. If their nonzero-u points are identical, choose one such common point z0. For any vertical v=(0,x) in M, z0+v has the same nonzero target label, hence belongs to M'. Subtract z0 in M' to obtain v in M'. Interchange the roles for the reverse vertical inclusion. All points then agree, so M=M'. If only one projection is nonzero, a nonzero-u point differs immediately. This proves both directions. Zero-projection modules are therefore the only exact quotient of the full relation at this universal homogeneous exterior interface.

## 3. Sharp information-order consequence

Write S_q(j) for the number of submodules of R^j, including zero. There are exactly S_q(d)-S_q(w)+1 universally distinguishable states: all nonvertical modules are singleton classes; all vertical modules correspond to the S_q(w) submodules of R^w and collapse to one class. An abstract optimal fixed-length encoding needs exactly ceil(log2(S_q(d)-S_q(w)+1)) bits; this existence statement does not provide efficient indexing or decoding. Retaining the separator module with a single canonical zero-projection flag is sufficient.

For d>=2 choose k=floor(d/2), split the d coordinates into k free and d-k dependent coordinates, and include the first target coordinate in the free block. For each (d-k) by k matrix L over R take the graph M_L={(v,Lv): v in R^k}. Its target projection is nonzero (the first target coordinate is free); distinct L have distinct graphs. There are q^(k(d-k)) such modules. By section 2 they require pairwise distinct interface states. Any exact universal compositional fixed-length state therefore requires at least
floor(d^2/4) log2(q) bits
in the worst case (round up for integer bit length). A generator matrix of at most d generators has O(d^2 log q) bits by the prior modular Smith theorem; with implicit fixed labels its ring-coordinate payload is information-order optimal for this interface. This is a worst-case bound on interface state cardinality, not on every individual M, row-label overhead, arbitrary variable-length compression, CPU, or update operations. For d=1 the exact class count is K+1 (w=0); for b=0 all labeled target membership queries are trivial, so the nonzero-target lower bound does not apply.

A useful constructive adversarial test is provided by the cyclic context Rz: any discarded nonzero-target point can be made visible by a lawful homogeneous exterior, even over a nonfield ring. In particular preserving only layer profiles or residue-field rank cannot in general certify exact contextual equivalence.

## 4. Executed finite crosscheck

The checker below independently enumerates every submodule of the indicated small rings by adjoining cyclic spans, and for each one computes the root relation for every cyclic exterior by direct finite-set intersection, not by Smith elimination. It also checks the graph family cardinality and the exact class-count formula. The actual nine cases are listed as (q,b,w,submodules,vertical,cyclic contexts,classes,graph family,root observations):
(2,1,1,5,2,4,4,2,20);
(2,1,2,16,5,8,12,4,128);
(2,2,1,16,2,8,15,4,128);
(2,1,3,67,16,16,52,16,1072);
(3,1,2,28,6,14,23,9,392);
(4,1,1,15,3,10,13,4,150);
(4,1,2,129,15,36,115,16,4644);
(4,2,1,129,3,36,127,16,4644);
(8,1,1,37,4,22,34,8,814).
Total 442 submodules and 11992 root observations. Zero unexpected collisions. This is an exact finite crosscheck only; the universal theorem is the proof above. All finite arithmetic is exact at these sizes, with BigInt bitsets; no claimed native execution.

```js
function audit(q,b,w){
 const d=b+w,N=q**d,U=q**b,vs=Array.from({length:N},(_,i)=>Array.from({length:d},(_,j)=>Math.floor(i/q**j)%q));
 const enc=v=>v.reduce((s,x,i)=>s+x*q**i,0), add=(a,c)=>enc(vs[a].map((x,i)=>(x+vs[c][i])%q)),mul=(a,c)=>enc(vs[a].map(x=>x*c%q)),bit=i=>1n<<BigInt(i),members=M=>Array.from({length:N},(_,i)=>i).filter(i=>(M&bit(i))!==0n);
 const cyc=Array.from({length:N},(_,i)=>Array.from({length:q},(_,a)=>mul(i,a)).reduce((s,x)=>s|bit(x),0n));
 const distinctC=[...new Set(cyc)],sub=[1n],seen=new Set(sub);for(let at=0;at<sub.length;at++){const M=sub[at],ms=members(M);for(let x=0;x<N;x++)if(!(M&bit(x))){let S=0n;for(const v of ms)for(const y of members(cyc[x]))S|=bit(add(v,y));if(!seen.has(S)){seen.add(S);sub.push(S)}}}
 const obs=M=>members(M).reduce((s,i)=>s|bit(i%U),0n),sig=M=>distinctC.map(C=>obs(M&C).toString(16)).join(":");
 const signatures=new Map;let zero=0;for(const M of sub){const s=sig(M),vertical=obs(M)===1n;if(vertical)zero++;if(signatures.has(s)&&!(vertical&&obs(signatures.get(s))===1n))throw Error("unexpected collision");signatures.set(s,M);}
 const k=Math.floor(d/2),graphS=new Set;for(let m=0;m<q**(k*(d-k));m++){let G=0n;for(let u=0;u<q**k;u++){let v=vs[u].slice();for(let i=k;i<d;i++){let sum=0;for(let j=0;j<k;j++)sum+=Math.floor(m/q**((i-k)*k+j))%q*v[j];v[i]=sum%q}G|=bit(enc(v));}if(!seen.has(G))throw Error("graph not submodule");graphS.add(sig(G));}if(graphS.size!==q**(k*(d-k)))throw Error("graph collision");
 if(signatures.size!==sub.length-zero+1)throw Error("wrong class count");return {q,b,w,submodules:sub.length,vertical:zero,cyclic_contexts:distinctC.length,classes:signatures.size,graph_family:graphS.size,root_observations:sub.length*distinctC.length};
}
return [[2,1,1],[2,1,2],[2,2,1],[2,1,3],[3,1,2],[4,1,1],[4,1,2],[4,2,1],[8,1,1]].map(a=>audit(...a));
```

## 5. Boundary and next action

This closes the universal-context separator information-order question for homogeneous R004 target-membership semantics, including the single invisible vertical class. The original dynamic fixed-A,B implementation may have a much smaller reachable class count, and the optimal update cost, width minimization, and actual incremental Smith comparison remain open. A future useful bounded unit is to characterize equivalence for the actually reachable family of exterior contexts in a fixed sparse presentation, rather than equating universal and fixed-input lower bounds. No task completion or formal Result admission; mother remains OPEN. Preserve the source author's contribution and our separate context theorem. Do not claim independent review of the same lane's new theorem.
