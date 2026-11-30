# EC49 — Exact nonnegative branch-product moments and a hidden-hub modulator FPT verifier

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External finite directed-cut observer, not native physical BRC/X6 attribution. Predecessor: 54c70a87e0208dee97eb01e83bdc52b2bdb2c318:research_notes/portable_direct/EC49_BRANCH_ACTIVATION_SEED_VERIFIER.md, verified blob 6762cfa76ada1da8021fccf1a45a626573c52977. Earlier exact candidate torso factorization: 73a9d688d3bd7c92f5bdb958b43d3072fb790680:research_notes/portable_direct/EC49_REFERENCE_BLOCK_LOCAL_TORSO_FOREST_VERIFIER.md. Original frozen science seed 20261128, 350 models, 1002 positions and capacity trajectories unchanged, not replayed. This is a new supplemental discrete-cut experiment (seed 2026113014); the historical native BRC frontier 25<=M14<=27 and next structure 2046 are unchanged. No native BRC computation this unit.

Global entry immutable main 47f9ee9bf6d6b0ad9540d60c567d33f0cfe7b992 verified both entry blobs 25ae05640c7920104820dba91a1df5e9fafca25e / 108cd58e0458070b5f1a8171d2f66c8c3d0aa613; P000 V4 projection matches canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; ACTIVE worldview, research role, informed research, math/output, code and journal rules read. EM normative main 9d6bbfc26e59f9aed6251a05a897503ab6505784, continuation and portable blobs checked at immutable ref; P000 V5 / foundation startup, residual-first, heartbeat restriction, research method and identity policy read. Initial em_status failed BACKEND_IDENTITY_CHECK_UNAVAILABLE (operation_sent=false); later identity_only status succeeded; private lane ownership is not established by this. Exact topic r4-20261130-1430Z-ec49as SUCCEEDED / NO_CANONICAL_PUBLICATION_DIRECTORY at 2026-11-30T14:35:52.665957Z on that Source. Owner read r4-20261130-1430Z-leased last observed RUNNING at collection restart, original request preserved (final reconciliation may be in journal). Independent non-overwriting portable research, no new session identity/CLAIM, no shared control mutation. Activity association and canonical integration pending.

## 1. Problem and theorem

H is an arbitrary finite directed nonnegative INTEGER-capacity reference graph, C an arbitrary finite directed nonnegative RATIONAL-capacity candidate, with common free terminals P and fixed source s and sink t, and otherwise separate hidden nodes. Normalize each projected cut by its own unrestricted global minimum. Denote normalized projections by h(U), K(U). The exact declared integer-radius observer is T_r(x)=x for x<=r and TOP otherwise; r>=0. Full fidelity is T_r(h(U))=T_r(K(U)) for all U subset P. This includes high-state false acceptance and exact low-state value errors.

Delete s,t from the joint undirected support; let w be its treewidth. Supply a subset M of a candidate hidden vertices such that every connected component of the remaining candidate hidden-induced graph has at most b distinct free-terminal neighbors (do not count M, s or t in b). There is no bound on reference hidden count, reference hidden boundary, number or sizes of these remaining candidate components, capacity denominator, activation depth q, or number of reference exceptional leaves.

THEOREM: Given M and a width-w decomposition, exact full rational verification belongs to FPT(r,w,a,b). In particular, for a fixed-size candidate hidden hub modulator and fixed local boundary b, full verification belongs to FPT(r,w), even for arbitrary hidden reference structure. Setting M to all candidate hidden vertices yields the bounded-candidate-hidden theorem with b=0. Setting a=0 recovers the bounded candidate boundary route. A single candidate hub can touch arbitrarily many leaves, or connect arbitrarily many bounded-boundary hidden components, without incurring the old terminal clique. No claim of an FPT algorithm to discover a minimum M is made; the theorem is for a supplied modulator.

## 2. Normalize by true global flows and retain candidate joint branches

Compute an unrestricted maximum s-t flow independently in each graph. For every full cut X containing s and excluding t, its residual-graph cut cost is d_original(X)-flow_value (net flow across X equals flow_value by conservation). Thus all reference residual arc capacities are nonnegative integers (choose integral maxflow), all candidate residual capacities nonnegative rationals, and the projected residual minima are exactly h,K. Residual arcs do not add underlying undirected adjacency. This normalization does not assume h(empty)=0.

For each assignment y in {0,1}^M (m=2^a choices), condition the candidate on y. As in the earlier exact terminal-torso lemma, minimize each remaining candidate hidden component independently with its free terminal boundary fixed and M,s,t fixed. For each component and y, at most 2^b exact conditional mincuts recover its nonnegative rational factor table. Candidate arcs not inside or incident to those components contribute direct zero-, one-, or two-terminal factors (with M fixed). Each arc is counted exactly once. This gives a vector-valued sum C_y(U) over visible factors, with K(U)=min_y C_y(U). Branch identity y is retained through all additions, not collapsed to per-factor minima over y. This is the essential joint-observer preservation condition.

Use the original joint tree decomposition: remove M, replace every occurrence of vertices of a remaining candidate hidden component A by its free-terminal neighbor set B_A, retain reference vertices and visible ports. The bag size becomes at most W+1=(w+1)max(1,b). The connected union of bags meeting A intersects every incident terminal's original bag subtree, so running intersection is preserved. Every factor scope is covered, reference edges still covered. The conditional M assignment is external to bags and no clique on M or its global neighbor set is required. The preprocessing cost is O(2^(a+b) poly(L,N)), where L is full input bit length and N decomposition size. A decomposition for the original graph may be found by a standard FPT treewidth algorithm if not supplied; this is separate from finding M.

## 3. Determinize only the integer reference observer

Root a nice decomposition of the transformed graph, with fixed s,t treated as unary/constant factors. Introduce each reference residual arc and candidate factor once at a bag covering its free scope. At a bag, keep the visible port assignment v and, for the specific assignment to all visible ports in the processed subtree, the following TABLE t indexed by assignments alpha to the reference hidden bag vertices:
  t(alpha) = min(r+1, minimum partial reference cut cost over internal reference hidden assignments compatible with alpha and visible labels).
There are at most (r+2)^(2^(W+1)) possible tables and at most 2^(W+1) bag-visible assignments. The DP groups all processed visible assignments with the same (v,t). This is deterministic over visible labels: it does not multiply-count distinct reference minimizing lifts.

Transitions: introduce a hidden reference vertex by duplicating the table across its labels; forget it by pointwise minimum over its two labels; introduce visible vertices by their labels and forget visible vertices by merging cells when their remaining key agrees. Reference arc introduction adds its integer cost and caps at r+1. At a join, add compatible child tables pointwise with the cap, because internal hidden choices are independent given the common bag labels. Nonnegative residual costs ensure cap commutes with addition and minimization. Join child visible assignments with equal bag labels; pairs correspond bijectively to visible assignments of the union. At an empty root, t is scalar j in {0,...,r,r+1}, the exact low reference value or a high marker. Thus arbitrary reference hidden variables can be quantified without ever tracking a rational or unbounded energy coordinate. This is stronger than enumerating reference branch choices.

## 4. Candidate branch-product moments: the key equality certificate

Scale all rational candidate factor values by a common positive denominator D with bit length polynomial in L (e.g. product of the original arc denominators; exact flow residuals and conditional mincuts preserve this grid). Write Ctilde_y=D C_y. For a DP cell containing visible partial assignments X, the branch cost vector x(X) has m coordinates. Keep, for all subsets S of branch indices [m],
  M_S = sum_X product_{y in S} x_y(X),   M_empty = number of X.
Also retain coordinate minima ell_y=min_X x_y(X), with empty cells omitted. Initial empty assignment has vector zero, M_empty=1, other moments zero, minima zero. When a deterministic local factor adds vector d, use the exact translation formula
  M'_S=sum_{T subset S} M_T product_{y in S minus T} d_y,
  ell'_y=ell_y+d_y.
When disjoint assignment classes merge, add their moment vectors and take coordinatewise minima. At joins with compatible keys, each assignment pair has branch vector x+x', and expansion gives
  M^join_S=sum_{T subset S} M^left_T M^right_(S minus T),
  ell^join_y=ell^left_y+ell^right_y.
Sum over all compatible cell pairs that produce the same new key. Factors counted once guarantee no duplicated bag contribution. These identities use only exact integer arithmetic, even if intermediate factors have mixed signs; no fractional rounding or candidate cost discretization.

At the root, for every nonempty cell j<=r, the necessary lower test is min_y ell_y >= jD. For j=r+1 it is min_y ell_y > rD. This is exactly global lower fidelity: min over both visible assignments and branch labels commutes. If any lower test fails, reject; no nonnegativity inference is made on those inputs.

When all lower tests pass, for each root low-energy cell define
  A_j = sum_{X in cell} product_{y=1}^m (Ctilde_y(X)-jD)
      = sum_{S subset [m]} M_S (-jD)^(m-|S|).
EVERY factor is nonnegative because K(X)>=j implies every C_y(X)>=j. For each X the product vanishes iff some candidate branch achieves j, i.e. K(X)=h(X)=j. Hence A_j=0 iff EVERY visible assignment in the cell is exact. All terms in the original assignment sum are nonnegative; cancellation in its algebraic evaluation cannot hide an upper error. Check A_j=0 for every j<=r. Together with lower this is necessary and sufficient for full fidelity. It avoids enumerating activation seeds, visible subsets, or rational threshold-satisfying combinations. No oracle of submodular maximization is used. If lower is not checked, cancellation may hide failures; e.g. one candidate branch, two low assignments of reference value 1, candidate branch values 0 and 2, their signed difference sum is zero although neither is exact. For the high cell only strict lower is needed. No upper precision relaxation.

## 5. Complexity and exactness

Let S0=2^(W+1)(r+2)^(2^(W+1)), m=2^a. Per table cell there are 2^m moments and m minima. Naive join over cell pairs has O(S0^2 3^m) arithmetic operations per node because sum over moment masks of their submask counts is 3^m. Unary translation uses the same 3^m bound; table operations are O(2^(W+1)) per cell pair. Thus a conservative total bound is
  O( [2^(a+b) + S0^2 (3^m+2^(W+1))] poly(L,N) )
with bit complexity absorbed into parameter-dependent factors. More explicitly, partial branch cost numerators are bounded by a polynomial-number sum of scaled residual arc costs; if their maximum is B0, the moment magnitudes are bounded by 2^|P| max(1,B0)^m, so each has at most O(|P|+m log(1+B0)) bits. Root shifted products add at most O(m log(1+rD)) bits and O(m) bits for summation. D has polynomial bit length, not polynomial numeric size. Exact integer arithmetic is polynomial in these bit lengths; this is a genuine FPT bit-complexity bound, not a pseudo-polynomial dependence on rational capacity precision. No optimization of the double-exponential dependence on a is claimed.

Compared with the predecessor fixed-q activation-seed method, this removes the exponent in q on a different structural class, even for unbounded q<=r, while imposing a supplied bounded candidate hidden modulator/local boundary. It is not a general improvement for arbitrary candidate hidden topology. For example a candidate with one global hidden center and any number of local one-terminal hidden branches satisfies a=1,b=1 even though the original candidate hidden component has unbounded terminal boundary. The reference may be the predecessor arbitrarily biased hidden star or an arbitrary bounded-joint-width hidden network. General FPT(r,w) without a,b bounds remains open. This is an observer certificate, not a claim that physical relations are redundant or that branch moments recover unrestricted distributions.

## 6. Executed supplementary evidence

Independent deterministic experiment (Node-compatible JS, seed 2026113014). Small models have visible path order, one reference hidden node per column, optional cross-column reference hidden edges, one candidate local hidden node per column, zero to two global candidate hubs; local boundary <=1, direct visible arcs between adjacent columns. Exact residual maxflows crosschecked on all raw cuts against original cut minus flow. Candidate conditional factor sums checked against brute hidden assignments; reference/candidate minima and full decisions compared to exact brute projection. Root moments and coordinate-minimum results crosschecked independently. Large constructed models have up to 256 ports and 258 candidate hidden nodes, exact reference h(U)=|U|, a=1 or 2 candidate hubs, local hidden component per port with exact capacity-D relation, and optional one-numerator overestimate at one port. The large cases use DP with proved expected result, not 2^k enumeration. Path-frontier DP is an implementation of this specific decomposition; generic nice-tree join and arbitrary b factor mincuts are established by the proof, not claimed as implemented or benchmarked. All arithmetic exact BigInt.

Actual output:
```json
{
  "small_models": 72,
  "huge_denominator_models": 24,
  "connected_reference_models": 24,
  "large_models": 6,
  "largest_port_count": 256,
  "largest_candidate_hidden_count": 258,
  "raw_reference_cuts": 113280,
  "raw_candidate_cuts": 291456,
  "branch_factor_checks": 6000,
  "reference_residual_checks": 113280,
  "candidate_residual_checks": 291456,
  "radius_cases": 432,
  "lower_pass": 327,
  "full_pass": 139,
  "upper_errors": 188,
  "root_moment_checks": 1776,
  "root_min_checks": 1776,
  "dp_transitions": 33662,
  "dp_state_merges": 14396,
  "peak_states": 20,
  "large_cases": [
    {
      "ports": 64,
      "candidate_hidden": 65,
      "modulator": 1,
      "local_boundary": 1,
      "lower": true,
      "full": true,
      "reference_energy1_count": "64",
      "total_visible_states": "18446744073709551616"
    },
    {
      "ports": 64,
      "candidate_hidden": 65,
      "modulator": 1,
      "local_boundary": 1,
      "lower": true,
      "full": false,
      "reference_energy1_count": "64",
      "total_visible_states": "18446744073709551616"
    },
    {
      "ports": 128,
      "candidate_hidden": 130,
      "modulator": 2,
      "local_boundary": 1,
      "lower": true,
      "full": true,
      "reference_energy1_count": "128",
      "total_visible_states": "340282366920938463463374607431768211456"
    },
    {
      "ports": 128,
      "candidate_hidden": 130,
      "modulator": 2,
      "local_boundary": 1,
      "lower": true,
      "full": false,
      "reference_energy1_count": "128",
      "total_visible_states": "340282366920938463463374607431768211456"
    },
    {
      "ports": 256,
      "candidate_hidden": 258,
      "modulator": 2,
      "local_boundary": 1,
      "lower": true,
      "full": true,
      "reference_energy1_count": "256",
      "total_visible_states": "115792089237316195423570985008687907853269984665640564039457584007913129639936"
    },
    {
      "ports": 256,
      "candidate_hidden": 258,
      "modulator": 2,
      "local_boundary": 1,
      "lower": true,
      "full": false,
      "reference_energy1_count": "256",
      "total_visible_states": "115792089237316195423570985008687907853269984665640564039457584007913129639936"
    }
  ],
  "inconsistencies": 0
}
```

Executable code (no dependencies):
```javascript
function experiment(){
  let seed=2026113014>>>0;
  const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
  const O={small_models:0,huge_denominator_models:0,connected_reference_models:0,large_models:0,largest_port_count:0,largest_candidate_hidden_count:0,raw_reference_cuts:0,raw_candidate_cuts:0,branch_factor_checks:0,reference_residual_checks:0,candidate_residual_checks:0,radius_cases:0,lower_pass:0,full_pass:0,upper_errors:0,root_moment_checks:0,root_min_checks:0,dp_transitions:0,dp_state_merges:0,peak_states:0,large_cases:[],inconsistencies:0};
  const ck=(p,msg)=>{if(!p){O.inconsistencies++;throw Error(msg)}};
  const mn=(a,b)=>a<b?a:b;
  const sum=a=>a.reduce((x,y)=>x+y,0n);
  const add=(E,u,v,c)=>{c=BigInt(c);if(c>0n&&u!==v)E.push([u,v,c])};
  const cut=(E,label)=>E.reduce((v,[p,q,c])=>v+(label(p)&&!label(q)?c:0n),0n);
  function residual(E,s,t){
    const n=t+1,A=Array.from({length:n},()=>Array(n).fill(0n));
    for(const [p,q,c] of E)A[p][q]+=c;
    let flow=0n;
    while(true){
      const prev=Array(n).fill(-1),Q=[s];prev[s]=s;
      for(let i=0;i<Q.length&&prev[t]===-1;i++)for(let v=0;v<n;v++)if(prev[v]===-1&&A[Q[i]][v]>0n){prev[v]=Q[i];Q.push(v)}
      if(prev[t]===-1)break;
      let a=null;for(let v=t;v!==s;v=prev[v])a=a===null?A[prev[v]][v]:mn(a,A[prev[v]][v]);
      for(let v=t;v!==s;v=prev[v]){A[prev[v]][v]-=a;A[v][prev[v]]+=a}flow+=a;
    }
    const R=[];for(let u=0;u<n;u++)for(let v=0;v<n;v++)add(R,u,v,A[u][v]);
    return {flow,E:R};
  }
  const label=(u,v,s,t)=>v===s?1:v===t?0:(u>>v)&1;
  function project(E,R,k,a,key){
    const s=2*k+a,t=s+1,B=1<<a,table=[];
    for(let u=0;u<1<<k;u++){
      const vals=[];
      for(let y=0;y<B;y++){
        let best=null;
        for(let z=0;z<1<<k;z++){
          const mask=u|(z<<k)|(y<<(2*k)),lab=v=>label(mask,v,s,t),d=cut(E,lab),dr=cut(R.E,lab);
          O[key]++;O[key==="raw_reference_cuts"?"reference_residual_checks":"candidate_residual_checks"]++;
          ck(d-R.flow===dr,"residual identity");
          best=best===null?dr:mn(best,dr);
        }vals.push(best)
      }table.push(vals)
    }
    return table;
  }
  function group(E,k){
    const col=v=>v<2*k?v%k:-1;
    const out=Array.from({length:k},()=>[]);
    for(const e of E){const i=Math.max(0,col(e[0]),col(e[1]));ck(Math.abs(col(e[0])-col(e[1]))<=1||col(e[0])===-1||col(e[1])===-1,"nonlocal edge");out[i].push(e)}
    return out;
  }
  function factors(H,C,k,a){
    const hg=group(H,k),cg=group(C,k),B=1<<a,hr=2*k,cr=2*k+a;
    const Hf=[],Cf=[];
    for(let i=0;i<k;i++){
      const h=[],c=[];
      for(let p=0;p<2;p++)for(let q=0;q<2;q++){
        const hv=[];
        for(let z=0;z<2;z++)for(let w=0;w<2;w++){
          const lab=v=>v===hr?1:v===hr+1?0:v<k?(v===i?q:p):(v===k+i?w:z);
          hv.push(cut(hg[i],lab));
        }
        h.push(hv);
        const cv=[];
        for(let y=0;y<B;y++){
          let best=null;
          for(let z=0;z<2;z++){
            const lab=v=>v===cr?1:v===cr+1?0:v>=2*k?(y>>(v-2*k))&1:v<k?(v===i?q:p):z;
            const d=cut(cg[i],lab);best=best===null?d:mn(best,d)
          }cv.push(best)
        }c.push(cv);
      }Hf.push(h);Cf.push(c)
    }return {Hf,Cf};
  }
  function subsetProducts(v){
    const A=Array(1<<v.length).fill(1n);
    for(let m=1;m<A.length;m++){const l=m&-m;A[m]=A[m^l]*v[31-Math.clz32(l)]}
    return A;
  }
  function translate(M,v){
    const P=subsetProducts(v),out=Array(M.length).fill(0n);
    for(let m=0;m<M.length;m++)for(let s=m;;s=(s-1)&m){out[m]+=M[s]*P[m^s];if(s===0)break}
    return out
  }
  function evalProduct(M,j,D,B){
    const P=subsetProducts(Array(B).fill(-BigInt(j)*D)),all=M.length-1;
    return sum(M.map((x,m)=>x*P[all^m]))
  }
  function dp(F,k,a,r,D){
    const B=1<<a,M=Array(1<<B).fill(0n);M[0]=1n;
    let states=new Map([["0,0,0",{p:0,t:[0,0],M,lo:Array(B).fill(0n)}]]);
    const cap=(x,d)=>{const y=BigInt(x)+d;return y>BigInt(r)?r+1:Number(y)};
    for(let i=0;i<k;i++){
      const next=new Map();
      for(const S of states.values())for(let q=0;q<2;q++){
        O.dp_transitions++;
        const h=F.Hf[i][2*S.p+q],v=F.Cf[i][2*S.p+q];
        const t=[Math.min(cap(S.t[0],h[0]),cap(S.t[1],h[2])),Math.min(cap(S.t[0],h[1]),cap(S.t[1],h[3]))];
        const m=translate(S.M,v),lo=S.lo.map((x,b)=>x+v[b]),key=[q,...t].join(",");
        if(next.has(key)){O.dp_state_merges++;const T=next.get(key);T.M=T.M.map((x,j)=>x+m[j]);T.lo=T.lo.map((x,j)=>mn(x,lo[j]))}
        else next.set(key,{p:q,t,M:m,lo});
      }
      states=next;O.peak_states=Math.max(O.peak_states,states.size)
    }
    const root=new Map();
    for(const S of states.values()){
      const j=Math.min(...S.t),lo=S.lo.reduce(mn),P=j<=r?evalProduct(S.M,j,D,B):0n;
      if(root.has(j)){const T=root.get(j);T.count+=S.M[0];T.lo=mn(T.lo,lo);T.P+=P}
      else root.set(j,{count:S.M[0],lo,P})
    }
    ck(sum([...root.values()].map(x=>x.count))===1n<<BigInt(k),"visible count");
    const lower=[...root].every(([j,T])=>j<=r?T.lo>=BigInt(j)*D:T.lo>BigInt(r)*D);
    if(lower)for(const [j,T] of root)if(j<=r)ck(T.P>=0n,"nonnegative product");
    const full=lower&&[...root].every(([j,T])=>j>r||T.P===0n);
    return {root,lower,full};
  }
  function smallModel(model){
    const k=3+rnd(4),a=model%3,D=model%3===0?10n**35n+19n:model%3===1?3n:1n,hs=2*k,ht=hs+1,cs=2*k+a,ct=cs+1,H=[],C=[];
    add(H,hs,ht,1+rnd(8));
    for(let i=0;i<k;i++){
      const z=k+i;add(H,hs,i,rnd(4));add(H,i,ht,rnd(4));add(H,hs,z,rnd(4));add(H,z,ht,rnd(4));add(H,i,z,1+rnd(4));add(H,z,i,rnd(4));
      if(i){add(H,i-1,i,rnd(3));add(H,i,i-1,rnd(3));if(model%6>=4){add(H,z-1,z,1+rnd(4));add(H,z,i-1,rnd(3))}}
    }
    if(model%6>=4)O.connected_reference_models++;
    const R=residual(H,hs,ht),ref=project(H,R,k,0,"raw_reference_cuts").map(x=>x[0]),baseU=ref.findIndex(x=>x===0n);
    for(const [p,q,c] of H){
      if(model%6>=4&&(p>=k&&p<2*k||q>=k&&q<2*k)&&p<hs&&q<hs&&p%k!==q%k)continue;
      add(C,p===hs?cs:p===ht?ct:p,q===hs?cs:q===ht?ct:q,c*D)
    }
    for(let y=0;y<a;y++)for(let i=0;i<k;i++){
      const hub=2*k+y,z=k+i;add(C,hub,i,BigInt(rnd(4))*D+1n);add(C,hub,z,1n);
      if(model%6>=4){add(C,z,hub,BigInt(rnd(5))*D);add(C,cs,hub,BigInt(rnd(4))*D)}
    }
    if(model%6===1||model%6===2||model%6===3){
      let added=0;
      for(let i=0;i<k;i++){const bit=(baseU>>i)&1;if((model+i)%3===0){add(C,bit?cs:i,bit?i:ct,1n);added++}}
      if(!added)add(C,(baseU&1)?cs:0,(baseU&1)?0:ct,1n)
    }
    if(model%6===3){const idx=C.findIndex(e=>e[2]>1n&&e[0]!==cs&&e[1]!==ct);if(idx>=0)C[idx][2]-=1n}
    const Q=residual(C,cs,ct),cand=project(C,Q,k,a,"raw_candidate_cuts"),F=factors(R.E,Q.E,k,a);
    for(let u=0;u<1<<k;u++){
      const v=Array(1<<a).fill(0n);let p=0;
      for(let i=0;i<k;i++){const q=(u>>i)&1,w=F.Cf[i][2*p+q];for(let y=0;y<w.length;y++)v[y]+=w[y];p=q}
      for(let y=0;y<v.length;y++){O.branch_factor_checks++;ck(v[y]===cand[u][y],"conditional candidate factor")}
    }
    for(let r=0;r<=5;r++){
      const rootExpected=new Map();
      for(let u=0;u<ref.length;u++){
        const j=ref[u]>BigInt(r)?r+1:Number(ref[u]),lo=cand[u].reduce(mn);
        const P=j<=r?cand[u].reduce((p,c)=>p*(c-BigInt(j)*D),1n):0n;
        if(rootExpected.has(j)){const T=rootExpected.get(j);T.count++;T.lo=mn(T.lo,lo);T.P+=P}
        else rootExpected.set(j,{count:1n,lo,P});
      }
      const v=dp(F,k,a,r,D);
      ck(v.root.size===rootExpected.size,"root cell count");
      for(const [j,T] of rootExpected){const S=v.root.get(j);ck(S&&S.count===T.count&&S.P===T.P,"root moment");O.root_moment_checks++;ck(S.lo===T.lo,"root minimum");O.root_min_checks++}
      const lower=ref.every((x,u)=>x<=BigInt(r)?cand[u].reduce(mn)>=x*D:cand[u].reduce(mn)>BigInt(r)*D);
      const full=ref.every((x,u)=>x<=BigInt(r)?cand[u].reduce(mn)===x*D:cand[u].reduce(mn)>BigInt(r)*D);
      ck(v.lower===lower&&v.full===full,"full comparison");
      O.radius_cases++;if(lower)O.lower_pass++;if(full)O.full_pass++;if(lower&&!full)O.upper_errors++;
    }
    O.small_models++;if(D>3n)O.huge_denominator_models++;
  }
  for(let i=0;i<72;i++)smallModel(i);
  for(const [k,a,bad] of [[64,1,false],[64,1,true],[128,2,false],[128,2,true],[256,2,false],[256,2,true]]){
    const hs=2*k,ht=hs+1,cs=2*k+a,ct=cs+1,D=10n**35n+19n,H=[],C=[];
    add(H,hs,ht,7);add(C,cs,ct,7n*D);
    for(let i=0;i<k;i++){
      add(H,i,k+i,1);add(H,k+i,ht,1);
      add(C,i,k+i,D);add(C,k+i,ct,D);
      for(let y=0;y<a;y++){add(C,2*k+y,i,1n);add(C,2*k+y,k+i,D+1n)}
    }
    if(bad)add(C,0,ct,1n);
    const R=residual(H,hs,ht),Q=residual(C,cs,ct),F=factors(R.E,Q.E,k,a);
    const v=dp(F,k,a,4,D);ck(v.lower&&v.full===!bad,"large constructed family");
    O.large_models++;O.largest_port_count=Math.max(O.largest_port_count,k);O.largest_candidate_hidden_count=Math.max(O.largest_candidate_hidden_count,k+a);
    O.large_cases.push({ports:k,candidate_hidden:k+a,modulator:a,local_boundary:1,lower:v.lower,full:v.full,reference_energy1_count:v.root.get(1).count.toString(),total_visible_states:(1n<<BigInt(k)).toString()});
  }
  return O
}
console.log(JSON.stringify(experiment(),null,2));
```

## 7. Next question

Reduce the candidate branch-index moment dimension or factor it across multiple interacting hidden hubs with treewidth-bounded couplings. A valid factorization must preserve the nonnegative zero-product test for each reference-energy class; taking independent minima over a globally shared hidden label is not allowed. Investigate whether elimination with bounded separator-state branch products can replace the global modulator count a while retaining exact bit complexity. Also preserve the unresolved native BRC archival work separately. No formal Result/Review or canonical acceptance asserted.
