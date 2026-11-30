# EC49 — Branch activation seeds remove the exception-count parameter at bounded activation depth

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External finite directed-cut observer; no native physical/X6 transfer claimed. Predecessor 9c085d9212d86957ab814a53ad696fbae6b63ed7:research_notes/portable_direct/EC49_MONOTONE_HIDDEN_STAR_RECTANGULAR_VERIFIER.md (blob 83905e093b3ff96ec455836da914e057bf8ff6cd), actual read. Reuse its global lower cut-flow primitive (184aafaf7a5ea604f519364ef9f080970ef34d26) and corrected two-block anchor theorem (573a15238515c96787ca1adb545380de26eb9d7d). Frozen science seed 20261128, 350 models, 1002 positions and capacity trajectories unchanged; no replay. Independent supplemental generator seed 2026113013. Native BRC16943 archive remains unverified this round, historical 25<=M14<=27 and structure 2046 unchanged.

Canonical entry pair verified immutable global main 67bfbcb03e5f6d53aa371b860483b299cce25882 (entry blobs 25ae05640c7920104820dba91a1df5e9fafca25e / 108cd58e0458070b5f1a8171d2f66c8c3d0aa613). Global P000 V4, ACTIVE worldview, informed research, math policy and journal read. Normative EM main e0026fe8766bf7449a110859a814579d2cdbe434: continuation, portable, P000 V5, Heartbeat, joint observer, residual-first and research method read. Owner receipt r4-20261130-1330Z-leased SUCCEEDED, fixed Source e0026fe8766bf7449a110859a814579d2cdbe434, snapshot 2026-11-30T13:31:51.908451Z, total 552, LEASED empty. Exact topic r4-20261130-1330Z-ec49as SUCCEEDED / NO_CANONICAL_PUBLICATION_DIRECTORY at 13:31:18.237839Z, same Source. Backend read authorization is not an authenticated own session or CLAIM. Identity unconfirmed / TASK_RESEARCH; independent non-overwriting portable research, no shared mutation or substitute identity. Activity association and canonical integration pending.

## 1. Model and new coordinates

Let h and K be globally normalized projected cuts of integer reference and rational candidate finite directed networks, with common free ports and fixed source/sink, r a nonnegative integer. Retain the predecessor global lower test: K>=h on h<=r and K>r on h>r. No rounding or altered observer. For a supplied visible separator S of size s and each fixed assignment sigma, assume true reference h=c+sum_i g_i on disjoint nonempty port blocks, with g_i=min(H_i0,H_i1), H_i0=c_i0+sum a_ip x_p, H_i1=c_i1+sum b_ip x_p, a_ip>=b_ip; all reference coefficients integers. This is exactly the predecessor hidden-star structure, arbitrary unary terms and biases, possibly after exact two-terminal elimination. All costs here retain the globally normalized observer; local branch constants can be arbitrary. No assumption of zero extremes.

Consider one block, branch z. Set A_z to its modular minimizer, choosing ties x=0 for z=0, x=1 for z=1. Define D_z=H_z-H_(1-z), deviation costs c_p=|slope_z(p)|. Write a deviation from A_z as two disjoint sets F and E. F consists of removals for z=0 and additions for z=1; E is the opposite direction. Flipping p in F reduces D_z by delta_p=a_p-b_p>=0, while flipping p in E increases D_z by delta_p>=0. Every F deviation has strictly positive INTEGER cost (by tie choice); E can have zero cost. Thus D_z(A_z xor F xor E)=D_z(A_z)-sum_F delta_p+sum_E delta_p and H_z=H_z(A_z)+sum_(F union E)c_p. Branch optimality is D_z<=0, including ties.

Let m_sigma be true conditional cell minimum; skip m_sigma>r. Let m_i=min g_i and set local allowance R=m_i+r-m_sigma, exactly the maximum allowed factor value with all other factors at their conditional minima. For this branch let B=R-H_z(A_z). Skip B<0. Restrict F/E to individual costs <=B (no feasible target uses others). Define
G=max(0,D_z(A_z), max_{p in E} D_z(A_z xor {p})).
Let d_1<=...<=d_l be the sorted strictly positive gains delta_p among feasible F. Let q0 be the smallest j with sum_{i<=j}d_i>=G, or l if no such j exists (j=0 allowed). Set q=min(q0,B). Equivalently a simpler safe upper bound is min(B,l,ceil(G/min positive gain)) when l>0, else zero. q may be zero. Compute by sorting and integer arithmetic; no exponential optimization or candidate queries. q is a certified activation-depth bound, NOT a count of all exceptional leaves.

## 2. Activation-seed theorem (one block)

For each branch enumerate all states from A_z with at most q+1 F deviations and at most one E deviation, retaining H_z<=R; union the two branch families. When other blocks are fixed, compare true h and K only at globally low states in this family. Suppose their equality is known and the global lower test holds. Then every globally low state of this block at those fixed other labels has equality. (The other labels need not be the anchor.)

Proof: take any such target U, choose a branch z optimal there, and its actual deviations F*,E*. Since H_z(U)=g(U)<=R, all deviations are individually feasible. Fix e empty or one element of E*. Set v=A_z xor e. Need D_z(v)<=0 after activating a subset T of F*. If D_z(v)<=0 choose T empty. Otherwise the total positive gains in F* cover D_z(v) because D_z(U)<=0 and e is a sub-deviation of E*. Greedily use positive-gain coordinates until D_z(v xor T)<=0. If q0 is defined by the prefix reaching G, every q0 distinct positive gains have sum>=G>=D_z(v), or fewer target gains already suffice. If prefix never reaches G, all l is a safe bound. Also |T|<=|F*|<=B by strictly positive integer costs. Hence |T|<=q. Both v xor T and every one-coordinate extension by F* minus T belong to the tested family and have H_z no larger than H_z(U); all these and all intermediate unions stay in the same optimal branch because F gains never increase D_z. They are globally low since all other blocks are fixed and their factor value is <=g(U).

On that subcube K-h is nonnegative by global lower and submodular in the remaining F deviations, because h is modular there and the F deviations all have the same orientation (complementing all varying coordinates preserves submodularity). The zero anchor and one-coordinate zero differences imply zero everywhere by repeated submodular union: Fdiff(X union Y)<=Fdiff(X)+Fdiff(Y)-Fdiff(X intersection Y). Thus equality holds at A_z xor F* xor e for every e empty/single in E*. Now keep F* fixed. Every subset of E* stays branch-optimal (D_z no larger than at target) and low (H_z no larger). Apply the same same-orientation submodular argument in the E direction to get equality at U. All intermediate states use true h; no conditional branch is assumed to be a global lower bound. Necessity is immediate since tested low states belong to original observer.

This is a generation rule on sets of queries, not a deletion of physical/port joint relations. If another block has been fixed at a lower-cost sub-deviation of its own target, the identical proof works; all source states used in the proof have factor value <= their target's value.

## 3. Multiple factors, complexity and scope

Reuse corrected two-block theorem: after fixing sigma and computing a true minimizing anchor, equality on all low states deviating in at most two blocks implies equality on the entire cell, under global lower. For each active block pair, test the product of their activation-seed families with other blocks at the anchor; skip globally high states. For an arbitrary low two-block target, prove equality first for all source queries in the first block required by its proof above with second block at target, using the second block generation rule at those fixed source states. Those source states have factor cost <= first target, so every needed product source state is low. Then apply first-block generation to conclude equality at both targets. This also covers one block. Testing only low members is necessary and sufficient; the anchor is checked separately. All proof steps use globally valid lower and true projection, not a conditional hidden assignment. No need to enumerate exceptional labels.

With maximum q across feasible branches/cells, one factor with k_i ports requires at most 2(k_i+1) sum_{j=0}^{min(q+1,k_i)} binom(k_i,j) <= 2(k_i+1)^(q+2) candidate pinned mincuts (duplicate queries can be removed). Sum over pairs is O((k+1)^(2q+4)); summation over 2^s visible separator states gives upper time O(2^s (k+1)^(2q+4) poly(L)). For a single block it is O((k+1)^(q+2) poly(L)). Preprocessing branch coordinates, minima and q sorting is polynomial per assignment; rational bit complexity is polynomial in encoded input L per mincut. Branch family construction enumerates only listed small subsets, not the full powerset. Thus for any FIXED constant q, upper verification is polynomial with no dependence on d (the number of cheap same-sign exceptions), even if d grows without bound. Together with the predecessor global lower cut-flow DP on supplied joint width w, full verification is FPT(r,w,s) on any fixed-q class (and FPT(r,w) if s also fixed). For variable q the bound is XP in q and is NOT FPT in q or r; q<=r is always true, but does not solve the general problem. This is an alternate useful parameter to the predecessor 2^d route, not a uniform improvement for every d,q. For q=0 single block quadratic; q=1 cubic. For sign-straddling leaves the predecessor linear bound is still better. Separator discovery and large-instance performance not claimed.

## 4. Sharp obstruction for this seed rule, and unbounded-d class

For n leaves and t = number of excluded leaves, take H0=q+t,H1=2t, h=min(q+t,2t), with integer q>=1. Realization: s->z of capacity q; s->p and z->p of unit capacity for every leaf p. Both branch slopes strictly negative, so all n are exceptional; all leaves preferred selected. Branch 0 anchor all selected has D0=q, each removal decreases gap by 1 and costs 1. First branch-0-optimal state occurs at exactly q removals. For branch1 there are no favorable deviations. At r=2q+1 and n>=q+1 the computed activation depth of branch0 is q. For q=1 and arbitrarily large n this is an explicit nontrivial fixed-q family with unbounded d (all unit exceptions survive when r>=1). The candidate K=2t is realized by unary capacity 2 from s to each p; global normalization is zero for both. K>=h globally and passes the truncated lower test. It equals h at every t<=q, but at t=q+1 has h=2q+1=r, K=2q+2. Hence if the activation-seed rule were cut down to only q favorable deviations (rather than q+1), while keeping at most one opposing deviation, it would falsely accept. This is a sharp limitation of this query family, NOT a hardness theorem for arbitrary algorithms. It also shows why an absolute constant activation-depth bound cannot follow merely from treewidth 1 and unbounded r.

## 5. Exact supplementary computation

The executable JS below was actually run with deterministic seed 2026113013. Reference and candidate raw cuts independently enumerated over all hidden labels, reference integer and candidate BigInt numerator with D=1,3,or 10^35+19. Six candidate construction modes include copied reference, added rational arcs zero at one reference minimum, hidden path gadget, capacity changes, arbitrary arcs. 180 models with 4..8 leaves, 1..3 hidden stars, 0/1 visible separator, arbitrary unaries and biases; r=0..5. The checker also exhaustively checks every eligible local branch target's constructive seed and seed extension coverage. That proof-checking enumeration is for finite verification only, not used by the stated algorithm. Ten explicit tightness cases q=1..10, n=q+2, all states checked. Lower verification here uses full table, not production treewidth DP. Exact arithmetic, no independent review or native BRC physical run. Output:
```json
{
  "models": 180,
  "huge_denominator_models": 60,
  "separator_models": 90,
  "raw_ref_cuts": 139904,
  "raw_candidate_cuts": 171456,
  "factor_checks": 26816,
  "radius_cases": 1080,
  "lower_pass": 926,
  "full_pass": 472,
  "upper_errors": 454,
  "seed_checks": 13066,
  "seed_extension_checks": 1219,
  "query_checks": 15892,
  "branch_families": 3257,
  "q0_families": 3150,
  "q1_families": 105,
  "max_q": 2,
  "exception_count_gt_q": 1938,
  "tightness_cases": 10,
  "tightness_states": 8184,
  "inconsistencies": 0
}
```

Executable code (Node.js, no dependencies):
```js
function experiment(){
 let seed=2026113013;
 const rng=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
 const O={models:0,huge_denominator_models:0,separator_models:0,raw_ref_cuts:0,raw_candidate_cuts:0,factor_checks:0,radius_cases:0,lower_pass:0,full_pass:0,upper_errors:0,seed_checks:0,seed_extension_checks:0,query_checks:0,branch_families:0,q0_families:0,q1_families:0,max_q:0,exception_count_gt_q:0,tightness_cases:0,tightness_states:0,inconsistencies:0};
 const ck=(p,msg)=>{if(!p){O.inconsistencies++;throw Error(msg)}};
 const lab=(u,p)=>p===-1?1:p===-2?0:(u>>p)&1;
 const cut=(es,u)=>es.reduce((v,[a,b,c])=>v+(lab(u,a)&&!lab(u,b)?c:0n),0n);
 const min=a=>a.reduce((x,y)=>x<y?x:y);
 const max=a=>a.reduce((x,y)=>x>y?x:y);
 const bit=p=>1<<p,mask=ps=>ps.reduce((u,p)=>u|bit(p),0);
 const add=(es,a,b,c)=>{if(c>0)es.push([a,b,BigInt(c)])};
 const project=(es,n,m,key)=>Array.from({length:1<<n},(_,u)=>{let best=null;for(let z=0;z<1<<m;z++){let v=cut(es,u|(z<<n));O[key]++;if(best===null||v<best)best=v}return best});
 function family(B,z,R){
  const b=B.br[z],other=B.br[1-z],A=b.A, budget=R-b.mn;
  if(budget<0n)return null;
  const F=B.ps.filter(p=>(z===0?lab(A,p)===1:lab(A,p)===0)&&b.cost(p)<=budget);
  const E=B.ps.filter(p=>(z===0?lab(A,p)===0:lab(A,p)===1)&&b.cost(p)<=budget);
  const diff=u=>b.val(u)-other.val(u);
  const gain=p=>diff(A)-diff(A^bit(p));
  ck(F.every(p=>b.cost(p)>0n&&gain(p)>=0n)&&E.every(p=>gain(p)<=0n),"direction/cost");
  const G=max([0n,diff(A),...E.map(p=>diff(A^bit(p)))]);
  const gs=F.map(gain).filter(v=>v>0n).sort((a,b)=>a<b?-1:a>b?1:0);
  let q=0,total=0n;while(q<gs.length&&total<G){total+=gs[q++]}
  q=Math.min(q,Number(budget>BigInt(F.length)?BigInt(F.length):budget));
  O.branch_families++;O.max_q=Math.max(O.max_q,q);if(q===0)O.q0_families++;if(q===1)O.q1_families++;
  if(B.exceptions>q)O.exception_count_gt_q++;
  const fam=new Set();
  const generate=(start,depth,u)=>{for(const p of [-1,...E]){const v=p<0?u:u^bit(p);if(b.val(v)<=R)fam.add(v)}if(depth===q+1)return;for(let i=start;i<F.length;i++)generate(i+1,depth+1,u^bit(F[i]))};
  generate(0,0,A);
  // Check constructive proof witness for every low target of this branch.
  for(let u=B.mask;;u=(u-1)&B.mask){
   if(b.val(u)<=R&&diff(u)<=0n){
    const FF=F.filter(p=>lab(A,p)!==lab(u,p)),EE=E.filter(p=>lab(A,p)!==lab(u,p));
    ck((mask(FF)|mask(EE))===(A^u),"target deviations");
    for(const e of [-1,...EE]){
     let v=e<0?A:A^bit(e),used=[];
     for(const p of FF){if(diff(v)<=0n)break;if(gain(p)>0n){v^=bit(p);used.push(p)}}
     ck(diff(v)<=0n&&used.length<=q&&fam.has(v)&&b.val(v)<=b.val(u),"seed coverage");O.seed_checks++;
     for(const p of FF.filter(p=>!used.includes(p))){const w=v^bit(p);ck(diff(w)<=0n&&fam.has(w)&&b.val(w)<=b.val(u),"seed extension");O.seed_extension_checks++}
    }
   }
   if(u===0)break;
  }
  return fam;
 }
 for(let model=0;model<180;model++){
  const k=4+rng(5),s=model%2,n=k+s,m=1+rng(3),groups=Array.from({length:m},()=>[]);
  for(let p=0;p<k;p++)groups[p<m?p:rng(m)].push(p);
  const direct=[],local=groups.map(()=>[]);
  if(s){add(direct,-1,k,rng(6));add(direct,k,-2,rng(6))}
  for(let i=0;i<m;i++){
   const z=n+i,es=local[i];
   add(es,-1,z,rng(8));add(es,z,-2,rng(8));
   if(s){add(es,k,z,rng(4));add(es,z,k,rng(4))}
   for(const p of groups[i]){
    add(es,p,z,rng(5));add(es,z,p,rng(5));
    if(model%4!==0){add(es,-1,p,rng(7));add(es,p,-2,rng(7));if(s){add(es,k,p,rng(4));add(es,p,k,rng(4))}}
   }
  }
  const ref=direct.concat(...local),D=model%3===0?10n**35n+19n:model%3===1?3n:1n;
  O.models++;if(D>3n)O.huge_denominator_models++;if(s)O.separator_models++;
  const raw=project(ref,n,m,"raw_ref_cuts"),base=min(raw),h=raw.map(v=>v-base),A=h.indexOf(0n);
  const cand=ref.map(([p,q,c])=>[p,q,c*D]),vertices=[-1,-2,...Array.from({length:n},(_,i)=>i)];
  let extra=0;
  if(model%6>=1&&model%6<=3){
   const pairs=vertices.flatMap(p=>vertices.filter(q=>p!==q&&!(lab(A,p)&&!lab(A,q))).map(q=>[p,q]));
   for(let j=0;j<3;j++){const [p,q]=pairs[rng(pairs.length)],c=BigInt(1+rng(7));if(model%6===3&&j===0){extra=1;const z=n+m;cand.push([p,z,c],[z,q,c])}else cand.push([p,q,c])}
  }else if(model%6===4){for(let j=0;j<cand.length;j++)if(rng(4)===0)cand[j][2]/=2n}
  else if(model%6===5){for(let j=0;j<3;j++){const p=vertices[rng(vertices.length)],q=vertices[rng(vertices.length)];if(p!==q)cand.push([p,q,BigInt(1+rng(6))*D])}}
  const rawK=project(cand,n,m+extra,"raw_candidate_cuts"),kb=min(rawK),K=rawK.map(v=>v-kb),cells=[];
  for(let sigma=0;sigma<1<<s;sigma++){
   const fixed=sigma<<k,bs=[];let am=fixed,cm=cut(direct,fixed)-base;
   for(let i=0;i<m;i++){
    const ps=groups[i],es=local[i],br=[];
    for(let z=0;z<2;z++){
     const fm=fixed|(z<<(n+i)),c=cut(es,fm),sl=new Map(ps.map(p=>[p,cut(es,fm|bit(p))-c]));
     const a=mask(ps.filter(p=>sl.get(p)<0n||(z===1&&sl.get(p)===0n)));
     const val=u=>ps.reduce((v,p)=>v+(lab(u,p)?sl.get(p):0n),c);
     br.push({A:a,mn:val(a),val,sl,cost:p=>sl.get(p)<0n?-sl.get(p):sl.get(p)});
    }
    ck(ps.every(p=>br[0].sl.get(p)>=br[1].sl.get(p)),"slope order");
    const win=br[0].mn<=br[1].mn?br[0]:br[1];am|=win.A;cm+=win.mn;
    bs.push({ps,mask:mask(ps),br,mn:win.mn,exceptions:ps.filter(p=>br[0].sl.get(p)<0n||br[1].sl.get(p)>0n).length});
   }
   ck(h[am]===cm,"cell anchor");
   for(let u=0;u<1<<k;u++){ck(h[fixed|u]===cut(direct,fixed)-base+bs.reduce((v,B)=>v+min(B.br.map(b=>b.val(u))),0n),"factorization");O.factor_checks++}
   cells.push({bs,am,cm});
  }
  for(let r=0n;r<=5n;r++){
   O.radius_cases++;
   const lower=h.every((v,u)=>v<=r?K[u]>=v*D:K[u]>r*D),full=h.every((v,u)=>v<=r?K[u]===v*D:K[u]>r*D);
   if(!lower){ck(!full,"lower necessity");continue}
   O.lower_pass++;if(full)O.full_pass++;else O.upper_errors++;
   let pass=true;
   const check=u=>{if(h[u]<=r){O.query_checks++;if(K[u]>h[u]*D)pass=false}};
   for(const {bs,am,cm} of cells){
    if(cm>r)continue;check(am);
    const fams=bs.map(B=>{const R=B.mn+r-cm;const f=new Set();for(let z=0;z<2;z++){const g=family(B,z,R);if(g)for(const u of g)f.add(u)}return f});
    for(let i=0;i<bs.length;i++){
     for(const u of fams[i])check((am&~bs[i].mask)|u);
     for(let j=i+1;j<bs.length;j++)for(const u of fams[i])for(const v of fams[j])check((am&~(bs[i].mask|bs[j].mask))|u|v);
    }
   }
   ck(pass===full,"reduced/full mismatch "+model+" "+r);
  }
 }
 // Exact activation-depth and query-family tightness examples: h=min(q+t,2t), K=2t.
 for(let q=1;q<=10;q++){
  const n=q+2,r=2*q+1;
  for(let u=0;u<1<<n;u++){
   let t=0;for(let p=0;p<n;p++)if(!lab(u,p))t++;
   const h=Math.min(q+t,2*t),K=2*t;
   ck(K>=h&&(h<=r||K>r),"tight lower");
   if(t<=q)ck(K===h,"truncated family cannot distinguish");
   if(t===q+1)ck(h===r&&K===r+1,"first error");
   O.tightness_states++;
  }O.tightness_cases++;
 }
 return O;
}
console.log(JSON.stringify(experiment(),null,2));
```

## 6. Next question

Eliminate the exponent in q for variable activation depths, possibly by generating seed consequences using a budgeted threshold inference structure rather than enumerating seed supports. The sharp family above rules out simply omitting the next seed extension; it does not rule out a different FPT proof. The general rational verification problem FPT(r,w) remains open. Continue using original frozen inputs, preserve exact low/high observer and existing global lower theorem. No BRC-native result or formal Result/Review claimed.
