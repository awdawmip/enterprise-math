# EC49 — Live-label antichain compression and generic nice-tree verification

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External finite directed-cut observer; no native physical attribution. Same informed portable research line, no shared CLAIM. Immutable predecessor: 4883cf9d1d6882f21130084a0d2cdaefed50baed:research_notes/portable_direct/EC49_OPTIMAL_DERIVATION_LANGUAGE_GENERAL_RATIONAL_FPT.md (read in full this turn). Frozen seed 20261128, 350 models, 1002 positions and trajectories unchanged; no replay. Native BRC frontier 25<=M14<=27 and next structure 2046 remain historical, no new native experiment. Supplementary seed 2026120101.

Current normative context: global main entries were read and matched at immutable commit 8e46b490095b7fd58b3707338f5ced7225cba198 (bootstrap blob 25ae05640c7920104820dba91a1df5e9fafca25e, manual blob 108cd58e0458070b5f1a8171d2f66c8c3d0aa613); global V4 P000, ACTIVE worldview, TASK and informed research, math/output/code and journal rules read. EM current Source fa67408e81946e8cf0b629c6dd85593d24ab1911, continuation, portable, Source V5 P000, foundation startup, joint relation/observer, heartbeat and residual observer rules read. em_status transport authenticated but own research identity unconfirmed; exact topic request r4-20261130-1627Z-ec49 succeeded (NO_CANONICAL_PUBLICATION_DIRECTORY at that Source, 2026-11-30T16:27:58.907642Z). Owner query r4-20261130-1627Z-leased last observed RUNNING; preserve original request, no ownership inferred, no claim or formal review. Independent new branch only. Activity/canonical integration pending.

## 1. Audit and scope

Read predecessor's normalization, deterministic reference key, class-conditioned candidate minimum, tight transitions and mask induction. Their local substitution argument is valid under the stated assumptions: changing forgotten visible labels within the same reference key preserves all bag labels and parent reference key; join interiors disjoint and factors charged exactly once. In particular no arithmetic approximation or independent marginalization of joint boundary labels is needed. This is author-side crosschecking with prior exposure, not independent Review. New contribution below reduces the second pass for the same decision/witness observer; does not preserve optimal-language multiplicities or exact per-assignment energies.

## 2. Live-label theorem

Use predecessor notation: q deterministic reference key, L_v(q,beta) exact scaled candidate class optimum, G_v(X) the candidate boundary labels realizing this optimum for fixed visible X. At a tight transition e to (q,beta), each child has a prescribed reference key and candidate label. Include all tight transitions, not merely one optimal witness.

Mark the unique root label live for every attained low reference class j<=r; high classes need only the first-pass lower test. Process nodes top-down: whenever parent (q,beta) is live, mark each child (q_i,beta_i) of every tight transition to it live. Denote live label set for q by J_v(q). A marked label has a tight continuation to a low root: induct upward, combining sibling first-pass witnesses with agreeing bag labels; conversely every tight derivation to a low root uses only marked states. This is precisely coaccessibility in the weighted derivation language with fixed first-pass optima.

For every fixed visible assignment X, the second-pass transition for its projected mask G_v(X) intersect J_v(q) can be computed using only the child projected masks. Indeed, to decide a live parent beta, examine every tight transition with the prescribed child reference keys. All required child labels are live by construction. Therefore replacing child G by G intersect J leaves this existential test unchanged. Induct over the decomposition. A state with no live labels must still retain its attained reference key and an empty mask: it may represent a low root assignment with no tight lift. Do not discard it merely because it cannot participate in an optimal derivation.

## 3. Minimal-mask antichain theorem

For each attained q let A_v(q) be the inclusion-minimal elements of the finite family {G_v(X) intersect J_v(q) : q_v(X)=q}. For every fixed tuple of child keys and local visible bits, the parent mask map F is coordinatewise monotone under inclusion: enlarging a child mask can only add witnesses to an existential tight-transition condition. Thus each full-family parent outcome contains an outcome obtained by substituting inclusion-minimal child masks, with the same child keys and visible bag bits. Substituting actual realizing visible assignments is legitimate because shared bag labels agree and child interiors are disjoint. Every retained outcome is attained. Conversely a minimal full-family outcome must equal one of the generated outcomes it contains. Taking inclusion minima after each transition therefore yields EXACTLY A_v(q) by induction, including empty masks. The theorem applies also to unary introduce, forget and factor operations.

At root a low class passes upper verification iff its first-pass optimum equals D*j and its antichain does not contain the empty mask. If a root antichain contains the empty mask, backtrack an actual realizing child tuple, not an artificial intersection. This gives an original visible counterexample. First-pass lower or class-minimum failures are extracted by standard tight traceback. Thus the combined verifier retains the predecessor's complete decision and polynomial-size counterexample, with no added assumption.

The scope-typed quotient is universal failure-existence under the fixed low-root tight-transition compositions, not counting, weighted multiplicity, physical state erasure, or full per-assignment fidelity values. Keeping only the union of masks loses a real empty-mask witness; keeping only their intersection can invent one. For example H=0 and candidate cost |p-z| with hidden boundary z: after forgetting visible p, the two masks are {z=0} and {z=1}; forgetting z at root accepts both. Their intersection is empty and would falsely reject. Conversely H=0, candidate unary p->t cost 1 gives the root masks {empty-label} and empty, and union would falsely accept at r=0.

## 4. Size and optimality for abstract contexts

Let ell_v(q)=|J_v(q)| and A(ell)=binom(ell,floor(ell/2)), including A(0)=1. By Sperner's theorem the antichain size per key is at most A(ell), instead of 2^B full masks with B=2^(w+1). A direct implementation with O(ell) bitwise comparisons and naive dominance insertion has worst-case second-pass time bounded by O(N Q^2 A(B)^3 B^4 poly(L)); the predecessor's unpruned implementation remains available, so one can choose the smaller bound. The live pass costs at most the first-pass transition enumeration, no additional rational bit-width dependence. More informative output-sensitive work: for each child-key tuple multiply the actually retained antichain sizes, scan tight label transitions and pay actual output-antichain insertion comparisons; memory is proportional to the sum of A(ell_v(q)) or actual antichain sizes plus first-pass tables/transition storage. This is a state-space improvement, not a proof of a uniformly improved worst-case running time for naive insertion.

Abstract optimality of the quotient for arbitrary boundary filter contexts: a family F fails a test S subset of J iff some G in F is disjoint from S, equivalently some G is contained in J minus S. This is precisely the upward closure of the minimal antichain evaluated at J minus S. Two distinct minimal antichains have distinct upward closures and are distinguished by some S. Therefore the antichain is a canonical complete invariant for this entire Boolean test language; further lossless quotient requires restricting the allowed contexts. This abstract necessity is not a double-exponential lower bound for cut-network inputs, since not every filter is known realizable by such networks. A simple actual network already realizes 2^c incomparable singleton masks on c hidden boundary bits: take H=0 and independent unit bidirectional equality arcs between each visible p_i and hidden z_i, then forget all p_i. Every p assignment has unique zero-cost z=p, and the one reference key has 2^c minimal masks. No single mask or independent per-coordinate min/max suffices in general.

## 5. Executable supplement

Generic rooted bag-tree to nice-tree conversion: adapt child bags by forgetting and introducing vertices, binary join equal bags, charge each residual arc at exactly one bag, empty leaves/root. Both exact reference and candidate residuals obtained by integer Edmonds-Karp after scaling. The two-pass executor uses arbitrary bag partitions into visible/reference/candidate vertices, exact BigInt candidate costs and clipped integer reference tables; live-label marking is top-down, then minimal-mask computation bottom-up with actual visible witnesses. Small-model comparisons check every reached key's minimal live antichain against the unpruned mask family projected to live labels; compare root verdicts and negative witnesses against full reference/candidate cut enumeration. Large cases use the generic nice executor and pruned masks only, not brute force. Generated decompositions are valid by construction (column bags inherit at most two parent columns), not a general-purpose treewidth finder or decomposition validator. Large tiny-error cases have all-zero zero normalization, and the singleton leaf port has reference value <=3 by choosing all hidden bits zero, hence a genuine gap of 1/D at r=3. No native attribution. Actual output:

```json
{
  "models": 72,
  "radius_cases": 360,
  "raw_reference_cuts": 111744,
  "raw_candidate_cuts": 111744,
  "nice_nodes": 44843,
  "join_nodes": 532,
  "forget_visible": 1838,
  "forget_reference": 1838,
  "forget_candidate": 1838,
  "local_keys": 240746,
  "live_labels": 126331,
  "total_labels": 937906,
  "full_masks": 265851,
  "pruned_masks": 240939,
  "peak_full": 64,
  "peak_pruned": 64,
  "strict_prune_cells": 36984,
  "mask_transitions_full": 271610,
  "mask_transitions_pruned": 249063,
  "lower_errors": 106,
  "upper_errors": 38,
  "full_pass": 216,
  "witness_checks": 144,
  "cell_antichain_checks": 213778,
  "large": [
    {
      "ports": 31,
      "width": 5,
      "tiny_error": false,
      "full": true,
      "witness": null
    },
    {
      "ports": 31,
      "width": 5,
      "tiny_error": true,
      "full": false,
      "witness": "1073741824"
    },
    {
      "ports": 63,
      "width": 5,
      "tiny_error": false,
      "full": true,
      "witness": null
    },
    {
      "ports": 63,
      "width": 5,
      "tiny_error": true,
      "full": false,
      "witness": "4611686018427387904"
    }
  ]
}
```

Executable (Node.js, no dependencies):
```javascript
function experiment(){
  const stats={models:0,radius_cases:0,raw_reference_cuts:0,raw_candidate_cuts:0,nice_nodes:0,join_nodes:0,forget_visible:0,forget_reference:0,forget_candidate:0,local_keys:0,live_labels:0,total_labels:0,full_masks:0,pruned_masks:0,peak_full:0,peak_pruned:0,strict_prune_cells:0,mask_transitions_full:0,mask_transitions_pruned:0,lower_errors:0,upper_errors:0,full_pass:0,witness_checks:0,cell_antichain_checks:0,large:[]};
  let seed=2026120101>>>0;
  const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
  const ck=(b,m)=>{if(!b)throw Error(m)};
  const min=(a,b)=>a<b?a:b;
  const bit=(x,i)=>(x>>i)&1;
  const has=(m,i)=>(m&(1n<<BigInt(i)))!==0n;
  const bits=m=>{const a=[];for(let i=0;m!==0n;i++,m>>=1n)if(m&1n)a.push(i);return a};
  const count=m=>bits(m).length;
  const subset=(a,b)=>(a&b)===a;
  const add=(es,u,v,c)=>{if(c>0n&&u!==v)es.push([u,v,c])};
  const cart=(lists,fn,a=[],i=0)=>{if(i===lists.length){fn(a);return}for(const x of lists[i])cart(lists,fn,[...a,x],i+1)};
  const cut=(es,lab)=>es.reduce((s,[u,v,c])=>s+(lab(u)&&!lab(v)?c:0n),0n);
  function residual(es,n,s,t){
    const A=Array.from({length:n},()=>new Map());
    const get=(u,v)=>A[u].get(v)??0n;
    const inc=(u,v,c)=>A[u].set(v,get(u,v)+c);
    es.forEach(([u,v,c])=>inc(u,v,c));
    let flow=0n;
    while(true){
      const prev=Array(n).fill(-1),q=[s];prev[s]=s;
      for(let i=0;i<q.length&&prev[t]===-1;i++)for(const [v,c] of A[q[i]])if(c>0n&&prev[v]===-1){prev[v]=q[i];q.push(v)}
      if(prev[t]===-1)break;
      let f=null;
      for(let v=t;v!==s;v=prev[v])f=f===null?get(prev[v],v):min(f,get(prev[v],v));
      for(let v=t;v!==s;v=prev[v]){inc(prev[v],v,-f);inc(v,prev[v],f)}
      flow+=f;
    }
    const R=[];A.forEach((a,u)=>{for(const [v,c] of a)add(R,u,v,c)});
    return {R,flow};
  }
  function nice(bags,par,H,C,k){
    const s=3*k,t=s+1,ns=[],kids=bags.map(()=>[]),fs=bags.map(()=>[]);
    par.forEach((p,i)=>{if(p>=0)kids[p].push(i)});
    for(const [side,es] of [["h",H],["c",C]])for(const e of es){
      const free=e.slice(0,2).filter(v=>v!==s&&v!==t);
      const i=bags.findIndex(b=>free.every(v=>b.includes(v)));
      ck(i>=0,"factor coverage");fs[i].push({side,e});
    }
    function node(bag,children,op,f=null){
      bag=[...bag].sort((a,b)=>a-b);
      const v={id:ns.length,bag,children,op,f,p:bag.filter(x=>x<k),h:bag.filter(x=>x>=k&&x<2*k),c:bag.filter(x=>x>=2*k),T:new Map(),trs:[]};
      ns.push(v);return v;
    }
    function adapt(v,b){
      for(const x of [...v.bag])if(!b.includes(x))v=node(v.bag.filter(y=>y!==x),[v],x<k?"forget_visible":x<2*k?"forget_reference":"forget_candidate");
      for(const x of b)if(!v.bag.includes(x))v=node([...v.bag,x],[v],"introduce");
      return v;
    }
    function visit(i){
      let a=kids[i].map(j=>adapt(visit(j),bags[i]));
      if(!a.length)a=[adapt(node([],[],"leaf"),bags[i])];
      let v=a[0];for(let j=1;j<a.length;j++)v=node(bags[i],[v,a[j]],"join");
      for(const f of fs[i])v=node(bags[i],[v],"factor",f);
      return v;
    }
    const root=adapt(visit(0),[]);
    return {ns,root};
  }
  function compatible(a,x,b,y){return a.every((v,i)=>{const j=b.indexOf(v);return j<0||bit(x,i)===bit(y,j)})}
  function cost(v,p,z,side,k){
    if(v.f?.side!==side)return 0n;
    const [u,w,c]=v.f.e,hidden=v[side];
    const lab=x=>x===3*k?1:x===3*k+1?0:x<k?bit(p,v.p.indexOf(x)):bit(z,hidden.indexOf(x));
    return lab(u)&&!lab(w)?c:0n;
  }
  function solve(bags,par,H,C,k,r,D,compareAll=true){
    const {ns,root}=nice(bags,par,H,C,k);
    const cap=x=>x>BigInt(r)?r+1:Number(x);
    for(const v of ns){
      stats.nice_nodes++;if(v.op==="join")stats.join_nodes++;if(v.op.startsWith("forget_"))stats[v.op]++;
      const ch=v.children;
      cart(ch.map(c=>[...c.T.values()]),child=>{
        for(let p=0;p<2**v.p.length;p++){
          if(!child.every((q,i)=>compatible(v.p,p,ch[i].p,q.p)))continue;
          const t=[];
          for(let a=0;a<2**v.h.length;a++){
            let x=cost(v,p,a,"h",k);
            for(let j=0;j<child.length;j++){
              let z=null;for(let b=0;b<child[j].t.length;b++)if(compatible(v.h,a,ch[j].h,b))z=z===null?child[j].t[b]:Math.min(z,child[j].t[b]);
              ck(z!==null,"reference compatibility");x+=BigInt(z);
            }t.push(cap(x));
          }
          const key=[p,...t].join(","),lo=[],allow=[];
          for(let a=0;a<2**v.c.length;a++){
            let x=cost(v,p,a,"c",k),aMasks=[];
            for(let j=0;j<child.length;j++){
              let z=null,m=0n;for(let b=0;b<child[j].lo.length;b++)if(compatible(v.c,a,ch[j].c,b)){
                const val=child[j].lo[b];
                if(z===null||val<z){z=val;m=1n<<BigInt(b)}else if(val===z)m|=1n<<BigInt(b);
              }ck(z!==null,"candidate compatibility");x+=z;aMasks.push(m);
            }
            lo.push(x);allow.push(aMasks);
          }
          if(!v.T.has(key))v.T.set(key,{key,p,t,lo:lo.slice(),live:0n,full:new Map(),pruned:new Map()});
          else{const q=v.T.get(key);q.lo=q.lo.map((x,i)=>min(x,lo[i]))}
          v.trs.push({q:v.T.get(key),child,lo,allow});
        }
      });
    }
    for(const q of root.T.values())if(q.t[0]<=r)q.live=1n;
    for(const v of [...ns].reverse())for(const tr of v.trs)for(const a of bits(tr.q.live))if(tr.lo[a]===tr.q.lo[a])tr.child.forEach((q,j)=>q.live|=tr.allow[a][j]);
    function insert(M,m,w,prune){
      if(!prune){if(!M.has(m))M.set(m,w);return}
      for(const a of M.keys())if(subset(a,m))return;
      for(const a of [...M.keys()])if(subset(m,a))M.delete(a);
      M.set(m,w);
    }
    function bagWitness(v,p){return v.p.reduce((a,x,i)=>a|(bit(p,i)?1n<<BigInt(x):0n),0n)}
    for(const v of ns){
      for(const mode of compareAll?["full","pruned"]:["pruned"]){
        for(const tr of v.trs){
          const q=tr.q;
          cart(tr.child.map(c=>[...c[mode]]),parts=>{
            stats[mode==="full"?"mask_transitions_full":"mask_transitions_pruned"]++;
            let m=0n;
            for(let a=0;a<q.lo.length;a++)if((mode==="full"||has(q.live,a))&&tr.lo[a]===q.lo[a]&&parts.every(([x],j)=>(x&tr.allow[a][j])!==0n))m|=1n<<BigInt(a);
            const w=parts.reduce((a,[,x])=>a|x,bagWitness(v,q.p));
            insert(q[mode],m,w,mode==="pruned");
          });
        }
      }
      let f=0,p=0;
      for(const q of v.T.values()){
        stats.local_keys++;stats.live_labels+=count(q.live);stats.total_labels+=q.lo.length;
        f+=q.full.size;p+=q.pruned.size;
        if(compareAll){
          const expected=new Map();for(const [g,w] of q.full)insert(expected,g&q.live,w,true);
          ck(expected.size===q.pruned.size&&[...expected.keys()].every(g=>q.pruned.has(g)),"cell antichain equality");
          stats.cell_antichain_checks++;
          if(q.pruned.size<q.full.size)stats.strict_prune_cells++;
        }
      }
      stats.full_masks+=f;stats.pruned_masks+=p;stats.peak_full=Math.max(stats.peak_full,f);stats.peak_pruned=Math.max(stats.peak_pruned,p);
    }
    function optWitness(v,q,a){
      const tr=v.trs.find(t=>t.q===q&&t.lo[a]===q.lo[a]);
      ck(!!tr,"tight witness");
      return tr.child.reduce((w,c,j)=>w|optWitness(v.children[j],c,bits(tr.allow[a][j])[0]),bagWitness(v,q.p));
    }
    let lower=true,full=true,w=null;
    for(const q of root.T.values()){
      const j=q.t[0],z=q.lo[0];
      if(j<=r?z<BigInt(j)*D:z<=BigInt(r)*D){lower=false;full=false;w=optWitness(root,q,0);break}
    }
    if(lower)for(const q of root.T.values()){
      const j=q.t[0];if(j>r)continue;
      if(q.lo[0]!==BigInt(j)*D){full=false;w=optWitness(root,q,0);break}
      if(q.pruned.has(0n)){full=false;w=q.pruned.get(0n);break}
    }
    return {lower,full,w,width:Math.max(...bags.map(b=>b.length-1)),root};
  }
  function brute(es,res,k,side){
    const out=[],s=3*k,t=s+1,offset=side==="h"?k:2*k;
    for(let p=0;p<2**k;p++){
      let best=null;
      for(let z=0;z<2**k;z++){
        const lab=v=>v===s?1:v===t?0:v<k?bit(p,v):bit(z,v-offset);
        const a=cut(res.R,lab);ck(cut(es,lab)-res.flow===a,"normalization");
        stats[side==="h"?"raw_reference_cuts":"raw_candidate_cuts"]++;
        best=best===null?a:min(best,a);
      }out.push(best);
    }return out;
  }
  function model(k,m,large=false){
    const s=3*k,t=s+1,D=10n**35n+19n,H=[],C=[],par=[-1],bags=[],cols=[];
    for(let i=0;i<k;i++){
      if(i)par.push(large?Math.floor((i-1)/2):rnd(i));
      let inherited=i?(large?[par[i]]:cols[par[i]].filter(()=>rnd(2)===1).slice(0,2)):[];
      cols.push([...inherited,i]);bags.push(cols[i].flatMap(j=>[j,k+j,2*k+j]));
      add(H,s,t,i===0?3n:0n);
      for(const v of [i,k+i]){
        add(H,s,v,large?0n:BigInt(rnd(4)));add(H,v,t,large?(v===i?1n:0n):BigInt(rnd(4)));
      }
      add(H,i,k+i,2n);add(H,k+i,i,1n);
      for(const j of inherited)for(const u of [i,k+i])for(const v of [j,k+j]){
        add(H,u,v,large?(u>=k&&v>=k?1n:0n):BigInt(rnd(3)));
        add(H,v,u,large?(u>=k&&v>=k?1n:0n):BigInt(rnd(3)));
      }
    }
    const conv=v=>v>=k&&v<2*k?v+k:v;
    for(const [u,v,c] of H)add(C,conv(u),conv(v),c*D);
    if(large){if(m)add(C,k-1,t,1n)}
    else if(m%4===1){add(C,rnd(k),t,1n)}
    else if(m%4===2){const i=C.findIndex(([u,v])=>u<k&&v>=2*k&&v<3*k);if(i>=0)C[i][2]-=1n}
    else if(m%4===3){for(let i=0;i<k;i++){add(C,s,2*k+i,BigInt(rnd(3))*D+1n);add(C,i,t,BigInt(rnd(3))*D)}}
    return {H,C,par,bags,D,s,t};
  }
  for(let m=0;m<72;m++){
    const k=3+rnd(4),{H,C,par,bags,D,s,t}=model(k,m);
    const hr=residual(H,3*k+2,s,t),cr=residual(C,3*k+2,s,t),h=brute(H,hr,k,"h"),c=brute(C,cr,k,"c");
    for(const r of [0,1,2,4,7]){
      const ans=solve(bags,par,hr.R,cr.R,k,r,D);
      const low=h.every((x,i)=>x<=BigInt(r)?c[i]>=x*D:c[i]>BigInt(r)*D);
      const full=h.every((x,i)=>x<=BigInt(r)?c[i]===x*D:c[i]>BigInt(r)*D);
      ck(ans.lower===low&&ans.full===full,"verdict");
      if(!ans.full){const i=Number(ans.w);ck(i>=0&&i<h.length&&(h[i]<=BigInt(r)?c[i]!==h[i]*D:c[i]<=BigInt(r)*D),"witness");stats.witness_checks++}
      if(!low)stats.lower_errors++;else if(!full)stats.upper_errors++;else stats.full_pass++;
      stats.radius_cases++;
    }stats.models++;
  }
  // Additional large tree cases use the same generic nice executor, without brute force or unpruned masks.
  for(const k of [31,63])for(const bad of [false,true]){
    const {H,C,par,bags,D,s,t}=model(k,bad?1:0,true);
    const hr=residual(H,3*k+2,s,t),cr=residual(C,3*k+2,s,t);
    const ans=solve(bags,par,hr.R,cr.R,k,3,D,false);
    ck(ans.lower&&ans.full===!bad,"large expected verdict");
    if(bad)ck((ans.w&(1n<<BigInt(k-1)))!==0n,"large witness leaf");
    stats.large.push({ports:k,width:ans.width,tiny_error:bad,full:ans.full,witness:ans.w?.toString()??null});
  }
  return stats;
}
console.log(JSON.stringify(experiment(),null,2));
```

Next: characterize realizable outside filter families for directed cuts; can exploit cut submodularity or reference-key constraints to reduce the double-exponential worst-case masks? Build a production nice decomposition input validator and benchmark against predecessor. Formal independent review still needed; do not re-run the frozen physical experiment or claim its closure.