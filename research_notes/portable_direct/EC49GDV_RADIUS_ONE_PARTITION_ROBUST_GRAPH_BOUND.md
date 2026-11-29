# EC49GDV — Radius-one high-order partition normal form and robust real-capacity graph lower bound

2026-11-29 UTC / 2026-11-30 Asia/Shanghai. AUTHOR_PROVED / EXACT_FINITE_FROZEN_GENERATOR_SUBSAMPLE_REPLAY / SUPPLEMENTARY_EXHAUSTION / NOT_REVIEWED. External discrete Hall auxiliary model, not physical/native BRC. No change to frozen input or P000.

Predecessor ff50858b3e6f4a15d53ae9d41e351d97c1b8e783:research_notes/portable_direct/EC49GDU_POSITIVE_RADIUS_DISJOINT_CUT_LOWER_BOUND.md, blob 3b8441bd25d9008861b14ca32bad5b2371c83aff. Reuse GDN exposure, GDQ saturation, GDU real-observer iff and binary-pair fractional hubs. Current global canonical entry snapshot 3376b69777271cdf7806cfcdbad03b76008ec61f; Source control 480729c4cc6c8ca21ccfcdf20fe5845cf4e1a0ec. Read P000 global projection verified against V4 blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, Source V5, ACTIVE worldview, joint relation, residual and portable rules. Original exact topic query r4-20261129-1830Z-ec49as-topic-read SUCCEEDED, NO_CANONICAL_PUBLICATION_DIRECTORY for RS-EC49AS (Source above, 2026-11-29T18:31:18Z). Bounded inventory request r4-20261129-1830Z-owner-view SUCCEEDED (as-of 18:31:54Z, ten rows of 550, events SHA256 6ada23d68be393fd1081bf691be36863861f4e7975248a10025cc94307fe764a); counts BLOCKED 38, COMPLETE 145, DORMANT 20, NEEDS_DISPATCH 347. First page concerns other governance lines; no inferred own claim or global proof of owner absence. Authenticated connection is not a lane-specific private research identity. Continue known independent portable line, no shared CLAIM, new session, or replacement identity. Activity association pending. BRC16943 original archive still unverified; historical physical 25<=M14<=27 and next structure 2046 unchanged.

## 1. Partition normal form at radius one

Let h(U)=c(U)-number of unit labels whose support E_j is contained in U, h>=0 ordinary Hall, h(empty)=0, integer capacities/edits c+delta>=0, negative mass <=1, unrestricted positive edits. GDU characterizes equality of minimum value and complete terminal minimizer family for all such edits: K=h on h<=1 and K>1 on h>1. We preserve the stronger cap-2 relation for this normal form.

Use a legal integer assignment of each label to a root p_j in E_j (Hall). Write a_p=c_p-#assigned labels >=0. Then h(U)=sum of a_p over selected ports plus sum over labels of 1[p_j in U, E_j minus {p_j} not subset of U]. For each ordered distinct pair p,q let D_pq be the number of labels rooted at p with q in their nonroot support. Put H_p={q:D_pq>=2}. Add one capacity-2 binary relation p->q for each q in H_p, and remove H_p from every nonroot support rooted at p. Discard empty residual supports, keep every nonempty F separately. Then the nonempty F for any one p are pairwise disjoint; their union is precisely {q:D_pq=1}. This follows because each such q occurred in exactly one original label. Thus the entire radius-one rooted interaction is a hard binary relation plus a collection of root-local partitions; root-local groups may overlap across different roots. Distinct label identities and original supports stay in the source for other observers.

Define K0(U)=sum_{p in U} min(a_p,2)+2 sum_{p in U}|H_p minus U|+sum_{(p,F)}1[p in U,F not subset U]. If a saturated pair crosses U, both functions >=2 by two distinct original labels; same if a clipped unary >=2 is active. Otherwise every removed support is already selected when its root is selected, and no clipped unary changes the low energy. Hence min(2,K0)=min(2,h) on all subsets. A group can be implemented by p->z weight 1 and z->q weight 2 for q in F; for fixed U its conditional minimum is min(1[p in U],2|F minus U|). Singletons can instead be direct unit arcs. The number of nonroot incidences plus saturated pairs is at most k(k-1), and the number of nonempty group auxiliaries is at most the number of nonsaturated incidences. With at most k unary arcs, graph edges <=2k(k-1)+k. This gives a direct structural form of the general quadratic upper bound, without treating high-order label mass as independent pair mass.

## 2. A higher-order information family

Partition k terminals into A (a roots) and B (b targets, b even). Take a,b proportional to k with a+b=k; unused terminals if needed are harmless. Independently for each p in A choose a perfect matching M_p of B. For each matched pair {q,z} give a single unit label with support {p,q,z}. Set c_p=b/2, c_q=0 for q in B. All models have the same capacities and are ordinary Hall: assigning each label to its root exactly fills it. Their Hall slack is the number of matched pairs touched by excluded targets, summed over selected roots.

For the terminal assignment U={p} union (B minus {q,z}), with all other roots omitted, h(U)=1 if {q,z} is a matched pair of M_p, and h(U)=2 otherwise. Therefore observing the boundary h=1 versus h>1 recovers every matching, even though the singleton-target binary relation matrix is identical for every model. There are N=((b-1)!!)^a distinct observers. For even b, at least floor(b/4) factors of (b-1)!! are >=b/2, so log_2 N=Omega(ab log b)=Omega(k^2 log k). No unrestricted real-capacity impossibility is inferred from this count alone.

## 3. Bounded encoding / robust real observer lower bound

A. Finite alphabet. For a graph with at most E positive directed arcs, arbitrary auxiliary vertices, fixed labeled terminals and source/sink, remove isolated auxiliary vertices. It can be relabeled using V<=k+2+2E vertices. If arc weights come from a common finite alphabet of M choices (not necessarily integer), there are at most (E+1)(M V^2)^E labeled ordered edge lists of length <=E. This overcounts graphs, including parallel arcs and cycles, and is valid even when conditional energy is measured from the base mincut. Each graph determines at most one of the matching signatures in section 2. A uniform representation bound for this family therefore implies
  k^2 log k = O(E[log(k+E)+log M]).
In particular when log M=O(log k) (including constant finite precision or individually encoded rational weights with O(log k) bits), E=Omega(k^2). Combined with section 1, the worst-case radius-one observer graph size over general Hall models is Theta(k^2) for any such allowed alphabet that contains the integer construction weights 1,2 (or permits them by parallel arcs). The lower bound alone holds for every finite alphabet, whether or not it is expressive enough for a universal upper bound.

B. Robust arbitrary real capacities. Let K be the projected conditional minimum cut gap (base mincut subtracted). For an observer-faithful graph, define its uniform high-state gap epsilon=min(1, min_{h(U)>1}(K(U)-1)); if no high states take epsilon=1. It is positive for each finite faithful graph. Suppose every matching model has a graph of at most E arcs with epsilon>=eta, 0<eta<=1. Normalize via a maximum flow to a nonnegative residual graph, with <=2E positive arcs. For every source-sink cut the residual outgoing capacity is the original cut capacity minus the maxflow value, so minimizing over auxiliaries yields K. Terminals and s,t remain fixed. Cap each residual arc at 2. For a low terminal assignment h<=1, at least one cut has cost h and no capped arc changes its cost; no cut of original cost >1 can fall to <=1. For a high assignment, all cuts originally cost >=1+eta, and every cut still costs >=1+eta after capping (if a capped arc is crossed it alone contributes 2). Let D=ceil(4E/eta) for E>=1. Round each capped residual capacity down to a multiple of 1/D. Every cut loses <=2E/D<=eta/2. Thus every low terminal assignment still has conditional cost <=1 and every high one has cost >=1+eta/2>1. This rounding is only a classifier for counting; no claim that exact unit energy or the edited optimal-value observer itself survives rounding.

With <=2E arcs and alphabet {1/D,...,2}, the number of rounded graphs is at most (2E+1)[2D(k+2+4E)^2]^(2E). Distinct matching signatures must still map to distinct graph classifiers. Consequently
  k^2 log k = O(E[log(k+E)+log(1/eta)]).
For eta>=k^(-C) with a fixed C, the worst-case E=Omega(k^2), even with unrestricted original real capacities. Section 1 supplies a robust integer upper bound with gap >=1 (after capping if desired), so Theta(k^2) is tight in this robust class. If a uniform E=o(k^2) representation for the whole matching family exists, its worst-case minimum high-state gap cannot be bounded below by any inverse polynomial: log(1/eta)=omega(log k). Equivalently, for every fixed C, at sufficiently large k some matching input either exceeds E or any such E-edge faithful representation has gap <k^(-C). A counting fraction bound N_representable/N follows directly from the displayed graph count; for E=o(k^2) and polynomial eta this fraction is 2^(-Omega(k^2 log k)). This leaves unrestricted real capacities with vanishing gap open; it does not prove a lower bound for all such graphs.

Contrast GDU's radius-one binary pair gadget, which uses capacities 1/2,1 and has uniform gap >=1/2, with O(k^2/log k) worst-case arcs for binary relations. The matching-label family proves genuine higher-order joint relations prevent extending that robust improvement to general Hall. The proof is a combined precision/representation-length/observer theorem, not a runtime benchmark or claim about native branch mass.

## 4. Exact computation and scope

Reused the fixed GDU generator, seed 20261128, 350 models, 1002 sampled queries, and unchanged five-state capacity trajectory. On every ordinary state, construct a legal slot assignment and the new saturated-pair/partition normal form. Check root-local disjointness, membership, direct capped slack, and conditional auxiliary cost for every original terminal cut. The independent supplemental matching-family enumeration uses a=3,b=4; a=3,b=6; a=2,b=8; it enumerates all independent root matchings and recovers each by all two-target exclusion queries. Also checks the threshold classification after exact downward rounding of a split unit arc (1/3 and 2/3, not a full arbitrary-network exhaustive test). For these exact integer tests the denominator is chosen sufficiently large for the stated split construction; the general rounding bound above is proved symbolically. No independent review or native BRC execution. No literature priority claim.

Executable JavaScript (the following function was actually executed):
```js
function replay(){
 const ck=(b,m)=>{if(!b)throw Error(m)}, bits=x=>{let a=[];for(let i=0;x;x>>>=1,i++)if(x&1)a.push(i);return a},pc=x=>{let n=0;for(;x;x&=x-1)n++;return n};
 let seed=20261128;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const models=[];for(let it=0;it<350;it++){let n=2+rnd(6),m=5+rnd(8),c=Array.from({length:n},()=>1+rnd(4)),N=1<<n,M=1<<m,A=[];for(let j=0;j<m;j++){let aux=rnd(3)===0;A.push({e:aux?1<<rnd(n):1+rnd(N-1),p:aux?0:1+rnd(15),s:aux?1+rnd(9):0})}for(let x of A)if(x.s)c[Math.log2(x.e)]++;models.push({n,m,c,N,M,A})}
 const st={models:350,originalSubsets:0,residualStates:0,selectedQueries:0,sampledQueries:0,states:0,referenceCuts:0,ordinaryStates:0,normalFormCuts:0,graphLocalChoices:0,saturatedPairs:0,groups:0,groupIncidences:0,originalNonrootIncidences:0,unitPairGroups:0,largerGroups:0,disjointnessChecks:0,matchingFamilies:[],mismatches:0};
 function assign(c,ss){const slots=[];for(let p=0;p<c.length;p++)for(let k=0;k<c[p];k++)slots.push(p);const own=Array(slots.length).fill(-1);function aug(j,seen){for(let i=0;i<slots.length;i++)if(!seen[i]&&(ss[j]>>slots[i]&1)){seen[i]=true;if(own[i]<0||aug(own[i],seen)){own[i]=j;return true}}return false}for(let j=0;j<ss.length;j++)ck(aug(j,Array(slots.length).fill(false)),"matching");const root=Array(ss.length);for(let i=0;i<slots.length;i++)if(own[i]>=0)root[own[i]]=slots[i];return root}
 function check(n,c,ss){
  let N=1<<n,vals=Array.from({length:N},(_,u)=>bits(u).reduce((s,p)=>s+c[p],0)-ss.filter(e=>(u&e)===e).length);
  st.states++;st.referenceCuts+=N;if(Math.min(...vals)<0)return;st.ordinaryStates++;
  const root=assign(c,ss),a=c.slice(),deg=Array.from({length:n},()=>Array(n).fill(0)),sat=Array(n).fill(0),seen=Array(n).fill(0),groups=[];
  for(let j=0;j<ss.length;j++){let p=root[j];a[p]--;for(let q of bits(ss[j]&~(1<<p))){deg[p][q]++;st.originalNonrootIncidences++}}
  for(let p=0;p<n;p++)for(let q=0;q<n;q++)if(deg[p][q]>=2){sat[p]|=1<<q;st.saturatedPairs++}
  for(let j=0;j<ss.length;j++){let p=root[j],f=ss[j]&~(1<<p)&~sat[p];if(!f)continue;ck((seen[p]&f)===0,"group overlap");st.disjointnessChecks++;seen[p]|=f;groups.push([p,f]);st.groups++;st.groupIncidences+=pc(f);if(pc(f)===1)st.unitPairGroups++;else st.largerGroups++}
  for(let p=0;p<n;p++)for(let q=0;q<n;q++)ck(Boolean(seen[p]>>q&1)===(deg[p][q]===1),"partition membership");
  for(let u=0;u<N;u++){
   let v=0,graph=0;
   for(let p of bits(u)){v+=Math.min(2,a[p])+2*pc(sat[p]&~u);graph+=Math.min(2,a[p])+2*pc(sat[p]&~u)}
   for(let [p,f] of groups){let x=u>>p&1,y=pc(f&~u);v+=x&&y?1:0;graph+=Math.min(x,2*y);st.graphLocalChoices+=2}
   ck(v===graph&&Math.min(2,v)===Math.min(2,vals[u]),"normal form");st.normalFormCuts++;
  }
 }
 for(const {n,m,c,N,M,A} of models){const cap=new Int32Array(N),L=new Int32Array(N),ok=new Uint8Array(M);for(let u=1;u<N;u++){cap[u]=bits(u).reduce((s,p)=>s+c[p],0);for(let j=0;j<m;j++)if((A[j].e&u)===A[j].e)L[u]|=1<<j}for(let z=0;z<M;z++){ok[z]=1;for(let u=1;u<N;u++)if(pc(z&L[u])>=cap[u]){ok[z]=0;break}st.originalSubsets++}
  function state(R,F){st.residualStates++;for(const x of new Set([0,F,F&0x5555,F&0xaaaa])){const z=R|x;st.selectedQueries++;if((st.selectedQueries-1)%11===0){st.sampledQueries++;const ss=bits(z).map(j=>A[j].e),d=c.slice(),p=(st.selectedQueries-1)%n,q=(p+1)%n;check(n,d,ss);const aa=[[p,-1],[q,2]],b=Array.from({length:n},(_,i)=>[i,1]);b.push([p,1],[p,-1]);for(const edits of [aa,aa.map(([i,x])=>[i,-x]),b,b.map(([i,x])=>[i,-x])]){for(const [i,delta] of edits)d[i]+=delta;ck(d.every(x=>x>=0),"capacity");check(n,d,ss)}ck(d.every((x,i)=>x===c[i]),"restore")}}}
  state(0,M-1);for(let tr=0;tr<8;tr++){let P=rnd(M),F=(M-1)^P,R=rnd(M)&P,R2=rnd(M)&P;if(!ok[R]||!ok[R2])continue;state(R,F)}}
 ck(st.originalSubsets===376960&&st.residualStates===2920&&st.selectedQueries===11016&&st.sampledQueries===1002&&st.states===5010&&st.referenceCuts===211840&&st.ordinaryStates===4880&&st.normalFormCuts===210788,"frozen counters");
 function matchings(mask){if(!mask)return [[]];let p=bits(mask)[0],out=[];for(let q of bits(mask&~(1<<p)))for(let tail of matchings(mask&~(1<<p)&~(1<<q)))out.push([(1<<p)|(1<<q),...tail]);return out}
 for(const [b,a] of [[4,3],[6,3],[8,2]]){
  let ms=matchings((1<<b)-1),signatures=new Set(),queries=0,models=0,roundedChecks=0,edgeBound=3*a*b/2,D=8*edgeBound+1;
  function visit(rows){if(rows.length<a){for(const m of ms)visit([...rows,m]);return}
   let sig="";
   for(let p=0;p<a;p++)for(let q=0;q<b;q++)for(let z=q+1;z<b;z++){
    let T=(1<<q)|(1<<z),truth=rows[p].filter(f=>f&T).length;
    ck(truth===1||truth===2,"matching energy");
    sig+=truth===1?"1":"0";queries++;
    // Split each unit edge into 1/3+2/3 parallel arcs; use exact rational
    // downward rounding at denominator D and unchanged capacity-2 hard arcs.
    let rweight=Math.floor(D/3)+Math.floor(2*D/3);
    ck((truth*rweight>D)===(truth===2),"rounded signature");roundedChecks++;
   }
   ck(!signatures.has(sig),"matching signature collision");signatures.add(sig);models++;
  }
  visit([]);ck(models===ms.length**a&&signatures.size===models,"family count");
  st.matchingFamilies.push({a,b,matchingsPerRoot:ms.length,models,uniqueSignatures:signatures.size,pairQueries:queries,roundedChecks,roundingDenominator:D});
 }
 return st;
}
console.log(JSON.stringify(replay(),null,2));
```

Actual output:
```json
{
  "models": 350,
  "originalSubsets": 376960,
  "residualStates": 2920,
  "selectedQueries": 11016,
  "sampledQueries": 1002,
  "states": 5010,
  "referenceCuts": 211840,
  "ordinaryStates": 4880,
  "normalFormCuts": 210788,
  "graphLocalChoices": 901944,
  "saturatedPairs": 3454,
  "groups": 7982,
  "groupIncidences": 13206,
  "originalNonrootIncidences": 20553,
  "unitPairGroups": 4369,
  "largerGroups": 3613,
  "disjointnessChecks": 7982,
  "matchingFamilies": [
    {
      "a": 3,
      "b": 4,
      "matchingsPerRoot": 3,
      "models": 27,
      "uniqueSignatures": 27,
      "pairQueries": 486,
      "roundedChecks": 486,
      "roundingDenominator": 145
    },
    {
      "a": 3,
      "b": 6,
      "matchingsPerRoot": 15,
      "models": 3375,
      "uniqueSignatures": 3375,
      "pairQueries": 151875,
      "roundedChecks": 151875,
      "roundingDenominator": 217
    },
    {
      "a": 2,
      "b": 8,
      "matchingsPerRoot": 105,
      "models": 11025,
      "uniqueSignatures": 11025,
      "pairQueries": 617400,
      "roundedChecks": 617400,
      "roundingDenominator": 193
    }
  ],
  "mismatches": 0
}
```

## 5. Next

The radius-one robust/finite-precision worst case is settled for general Hall, but whether arbitrary real-capacity graphs with superpolynomially small margin can achieve subquadratic edges is unresolved. Study whether the root-matching signatures force a combinatorial restriction on all unit mincuts, or whether a genuinely small auxiliary construction uses an extremely fine capacity hierarchy. Do not repeat the frozen normal-form replay. Separately, uniform r-dependence of GDU exact-energy graph bounds remains open. Preserve source labels and observer/horizon; no physical archive progress.
