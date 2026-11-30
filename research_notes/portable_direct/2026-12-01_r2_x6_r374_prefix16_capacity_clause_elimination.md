# X6 R374 — prefix [0,16] closure; capacity hyperclauses and exact projected elimination

2026-12-01. Independent informed TASK_RESEARCH, author proof and exact calculations, NOT_REVIEWED. Static auxiliary observer; P000 unchanged; no native-plane, dynamics, or native residual-attribution claim. Global canonical entry snapshot b1cbf7e3a7a022848472772b90c1cc1867569a9e, entry blobs 25ae05640c7920104820dba91a1df5e9fafca25e and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613 matched main; global P000 V4 blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, Source V5 bcc2590d3168a28f72e8b9f0f9b1f76faadcd488; ACTIVE worldview, current continuation/portable/method, role, foundation startup, joint observer and Heartbeat typing consulted. BRC considered; retained joint labels and exact auxiliary Boolean residual recurrence, not a native BRC run.

Authenticated gateway identity-only check succeeded, research authority not granted. Original X6 task read r2-20261201-0510-x6-read SUCCEEDED at 2026-11-30T21:11:08.246979Z, pinned Source 4090400ec497172607a8092e8cc496d29aa83288; NO_CANONICAL_PUBLICATION_DIRECTORY, operational/owner projection not evaluated. Own lane Researcher-ID/Activity unconfirmed; no shared-state mutation, new identity or claim. R374 prefix16 targeted search returned no hits (not global absence evidence).

## Frozen inputs and continuation
a = 134ba0c52f817fddfbd9afd1a0129513e1999688:research_notes/portable_direct/2026-11-30_r2_x6_r354_first11_closure_cross_parent_witness.md (blob 74919f1ff542f7d56ecb2f55025909937bd2506f).
b = f9ef48c530bd2655a0df5a63affd0fdec2167977:research_notes/portable_direct/2026-11-30_r2_x6_r362_prefix02_exact_event_sweep.md (blob defe86f57fbb7bd577f8c929ee70bd03547b005c).
c = dcc3f4fdeffa7b876d5870ddf494b37a902990fe:research_notes/portable_direct/2026-11-30_r2_x6_r365_prefix05_cross_pencil_endpoint_certificates.md (blob 06d85e3cbc2d264cab8beed928498968b5db5b06).
d = 9b1aed88a5ee8ba8c3b11b90bc9984d9b9b2513b:research_notes/portable_direct/2026-11-30_r2_x6_r368_prefix08_chamber_local_selective_refinement.md (blob d66377939827670c70fb4375e90ac7f745b035e8).
r = c9dac53c14acc1ea1bd59b642d9326d3d701a673:research_notes/portable_direct/2026-12-01_r2_x6_r373_prefix15_relative_core_learning.md (blob 2ef020e8e7f6ca9c67573b3820a088c5cc741d40).
All exact refs read; a,b,c,d blob identities asserted in classification. 51 endpoints, 49 edges, 98 germs, 47 labels, 1028 rays and 2225 linear partitions. No science repin.

## 1. Actual complete prefix [0,16] classification
All C(34,2)=561 sets [0,16,k,l], 17<=k<l<=50. Three collinear exclusions; 558 admissible pencils all closed by initial strong residual classification, 25684 chambers = 23881 direct capacity + 1803 recursive + 0 gaps, 25231 distinct masks. 755565 successor checks, 2235 recursive cache misses, 1516 certificate hits (1432 cross-pencil), 318112 containment comparisons, 255 cache insertions. No local refinement/full fallback required. Cumulative admissible closures 13026=12468+558; separately inherited global geometry exclusions 22323; remaining 214551 of 227577 admissible pencils. Mother 1<=K6<=2 unchanged. Next [0,17].
Reproduction, using UTF-8 a,b,c,d:
```js
const fence=s=>s.match(/\x60\x60\x60js\n([\s\S]*?)\x60\x60\x60/)[1];
const body=fence(d).replace("let k=9;k<51;k++","let k=17;k<51;k++").replace("sets.push([0,8,k,l])","sets.push([0,16,k,l])");
console.log(new Function("a","b","c",body)(a,b,c));
```

## 2. Exact capacity hyperclause theorem
Let G be finite directed germs partitioned by the fixed joint labels T_j. U,V are disjoint known positive/negative germs; H=G minus (U union V). Assign x_g=1 iff unknown germ g enters positive. For side S=U or V, let c=count(S) be distinct labels touched and cap=31 (or any nonnegative integer capacity). For every label not already touched by S form the nonempty group H_j=T_j intersect H; discard empty groups. Put k=cap+1-c. If k<=0 the side already violates capacity and the empty clause suffices. If k exceeds the number of such groups, capacity never fails on this side. Otherwise for every k-element choice of distinct groups and one representative germ from each, forbid those k germs from all entering S (negative literals on positive side; positive literals on negative side).
Proof: the capacity is exceeded iff at least k formerly absent labels become represented. A violating assignment supplies one representative in each of k such groups, falsifying the corresponding clause. Conversely, falsifying a clause exhibits k new distinct labels and hence a capacity failure. Each witness is inclusion-minimal because removing any selected representative loses one distinct new label; every inclusion-minimal violation has exactly this form. Since labels partition germs, the group masks are disjoint. The exact number of clauses is the kth elementary symmetric polynomial in their group sizes: sum over k-group sets of the products of their sizes. Enumeration needs only those groups and their representatives, not the entire Boolean cube. This equivalence is only for direct label capacity; recurrence remains necessary and may impose additional restrictions. No observation is removed from the underlying carrier.

For any verified failure core C with not F5(C), monotonicity yields a clause if C is compatible with a side. On U side forbid C intersect H all positive when C intersect V is empty; on V side analogously forbid all negative when C intersect U is empty. Incompatible cores supply no constraint on that side. A satisfying assignment to the combined clauses is only a relaxed witness, unless all other necessary recurrence conditions are checked.

## 3. Projected elimination and irredundant cover
Encode a clause as (p,n), disjoint masks of positive and negative literals. A clause is falsified by assignment x iff (p & x)=0 and (n & x)=n. Subsumption: a clause with both masks contained in those of another entails that other. To existentially eliminate variable g, retain clauses not mentioning g and add all non-tautological resolvents between clauses containing g and clauses containing not g; remove subsumed clauses. Exact equivalence: any original satisfying assignment satisfies the resolvents. Conversely, if a remaining assignment cannot be extended by either value of g, one clause from each polarity is false apart from its g literal; their resolvent is non-tautological and false, contradiction. A pure literal requires no resolvents. Thus elimination reaching an empty clause proves no relaxed assignment, with no additional F5 calls or assignment enumeration needed for this logical verification once input clauses are certified. This is ordinary Boolean resolution applied to the relative core carrier, not a new general SAT theorem. Pair products, literal width, subsumption comparisons and original F5 proof costs remain relevant; no polynomial worst-case or wall-clock improvement claimed.

On a fixed exact capacity-feasible pool, delete a learned clause only if every assignment it excludes is still excluded by another retained clause. A reverse scan yields an inclusion-irredundant covering family: a retained clause had a private assignment at its scan step and later deletions cannot destroy that private witness. A resulting cover need not minimize cardinality. The deletion scan itself uses assignment enumeration; the independent elimination check does not.

## 4. Actual exact experiment on R373's gap Z=[0,15,18,23]
U=1ce3a38c0aea8082c0adcc02a, V=231c5c72f0043a392b0033fd4; 16 unknown germs, both fixed sides have 28 labels. Missing-label groups with unknown germs: six positive-side singleton groups and ten negative-side singleton groups. Need k=4 new labels on each side. Therefore C(6,4)=15 and C(10,4)=210 capacity clauses. Exhaustive author cross-check over all 65536 assignments found zero differences against direct 47-label counts; 7392 capacity-feasible assignments.

Read R373's actual 160-core trace. Exactly 160 compatible projected clauses (one per core here); projected subsumption reduces those to 86. Adding 225 capacity clauses and subsuming leaves 296 initial clauses. Variable elimination (min plus*minus, ascending index tie break) reaches the empty clause after 15 variable eliminations, 2897 candidate clause pairs and 210 non-tautological resolvents before dedup/subsumption. Live clause counts: 296,283,274,262,251,246,162,106,76,43,25,14,8,4,2,1.
Reverse deletion on the exact 7392-pool retains just 37 of 160 cores (76.875% fewer). Zero uncovered assignments; every retained clause has at least one private assignment (minimum 16). Using these 37 and the same capacity clauses, independent logical elimination starts with 262 clauses, reaches empty after 14 eliminations, 2893 candidate pairs and 210 non-tautological resolvents. Live counts: 262,252,248,247,246,162,106,76,43,25,14,8,4,2,1.
Actual fresh recurrence replay of all 37 selected full-germ cores with a separate initially empty cache, using the exact R354 bank and full labels: 128086 successor checks, 315 cache misses, every core failed F5. Thus smaller proof revalidated end to end (capacity encoding + clause proof + retained F5 premises). R373's prior 160-core replay cost 396542 checks; compare scoped author replay counts only, not end-to-end speed. No new training/generalization claim: the 37 are selected on the same R373 gap. Original cores remain preserved at r. The retained core indices are zero-based:
[47,61,67,71,73,85,87,88,98,100,101,103,113,114,115,117,118,119,123,124,125,129,130,131,132,144,146,147,150,151,152,154,155,156,157,158,159].

## 5. Reproduce exact clause experiment and recurrence replay
The following takes a and r as UTF-8 pinned notes. BigInt for original germ masks; 16-bit integers for relative assignments. Group generation, elimination, cover deletion and replay:
```js
const t=JSON.parse(r.match(/\x60\x60\x60json\n(\[\{"before".*?\])\n\x60\x60\x60/s)[1]);
const code=a.match(/\x60\x60\x60js\n([\s\S]*?)\x60\x60\x60/)[1];
const E=JSON.parse(code.match(/, E=(\[.*?\]), N=/s)[1]);
const U=BigInt("0x1ce3a38c0aea8082c0adcc02a"),V=BigInt("0x231c5c72f0043a392b0033fd4"),H=((1n<<98n)-1n)^(U|V);
let bits=[];for(let i=0;i<98;i++)if(H&(1n<<BigInt(i)))bits.push(1n<<BigInt(i));
const n=bits.length,M=(1<<n)-1;const compact=s=>bits.reduce((q,b,i)=>q|((s&b)?1<<i:0),0);
const tags=Array(47).fill(0n);E.forEach(([a,b,k],i)=>tags[k]|=3n<<BigInt(2*i));const count=s=>tags.filter(b=>b&s).length;
function capacity(s,positive){let k=32-count(s),groups=tags.filter(b=>!(b&s)).map(b=>compact(b)).filter(Boolean),out=[];function choose(i,k,x){if(!k){out.push(positive?[0,x]:[x,0]);return}for(let j=i;j<=groups.length-k;j++)for(let z=groups[j];z;z&=z-1)choose(j+1,k-1,x|(z&-z))}choose(0,Math.max(0,k),0);return {groups:groups.map(x=>x.toString(16)),k,out}}
let p=capacity(U,true),q=capacity(V,false),cap=[...p.out,...q.out],raw=[],orig=[];
for(let i=0;i<t.length;i++){let C=BigInt("0x"+t[i].core),x=compact(C);if(!(C&V)){raw.push([0,x]);orig.push(i)}if(!(C&U)){raw.push([x,0]);orig.push(i)}}
const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};const key=([p,q])=>p+":"+q,subs=([p,q],[r,s])=>(p&r)===p&&(q&s)===q;
function reduce(a){let list=[...new Map(a.map(c=>[key(c),c])).values()].sort((a,b)=>pop(a[0]|a[1])-pop(b[0]|b[1]));let out=[];for(let c of list)if(!out.some(d=>subs(d,c)))out.push(c);return out}
function dp(input){let clauses=reduce(input),initial=clauses.length,stats=[];while(clauses.length&&!clauses.some(([p,q])=>!(p|q))){let best=-1,cost=Infinity;for(let i=0;i<n;i++){let b=1<<i,a=clauses.filter(c=>c[0]&b).length,d=clauses.filter(c=>c[1]&b).length;if(a+d&&a*d<cost){cost=a*d;best=i}}if(best<0)break;let b=1<<best,P=clauses.filter(c=>c[0]&b),N=clauses.filter(c=>c[1]&b),out=clauses.filter(c=>!((c[0]|c[1])&b));let resolved=0;for(let [p,q] of P)for(let [r,s] of N){let a=(p|r)&~b,d=(q|s)&~b;if(!(a&d)){out.push([a,d]);resolved++}}clauses=reduce(out);stats.push({var:best,plus:P.length,minus:N.length,resolved,remaining:clauses.length});}return {initial,stats,empty:clauses.some(([p,q])=>!(p|q)),pairs:stats.reduce((s,r)=>s+r.plus*r.minus,0),resolvents:stats.reduce((s,r)=>s+r.resolved,0)}}
const hit=(x,[p,q])=>!(x&p)&&((x&q)===q);let pool=[],diff=0;
for(let x=0;x<=M;x++){const full=bits.reduce((s,b,i)=>s|((x&(1<<i))?b:0n),0n);let ok=count(U|full)<=31&&count(V|(H^full))<=31;if(ok===cap.some(c=>hit(x,c)))diff++;if(ok)pool.push(x)}
if(diff)throw Error("capacity mismatch");
let covers=pool.map(x=>raw.reduce((n,c)=>n+Number(hit(x,c)),0));if(covers.some(x=>!x))throw Error("uncovered");
let keep=raw.map(()=>true);for(let j=raw.length-1;j>=0;j--){let ok=true;for(let i=0;i<pool.length;i++)if(hit(pool[i],raw[j])&&covers[i]===1){ok=false;break}if(ok){keep[j]=false;for(let i=0;i<pool.length;i++)if(hit(pool[i],raw[j]))covers[i]--}}
const kept=raw.filter((_,i)=>keep[i]);let privateCounts=kept.map(c=>pool.filter((x,i)=>hit(x,c)&&covers[i]===1).length);if(privateCounts.some(x=>!x))throw Error("nonminimal");
const idx=keep.flatMap((v,i)=>v?[orig[i]]:[]);
let full=dp([...cap,...raw]),small=dp([...cap,...kept]);if(!full.empty||!small.empty)throw Error("not refuted");
let replay=new Function("cores",code.split(" const col=")[0]+'for(const core of secondStart)assert(!can(BigInt("0x"+core),5),"core replay");return {checks,calls,n:secondStart.length};} return run(P,E,N,0,cores,0);')(idx.map(i=>t[i].core));
console.log({groups:[p.groups,q.groups],k:[p.k,q.k],capacity:[p.out.length,q.out.length],raw:raw.length,rawReduced:reduce(raw).length,full,small,capacityCompare:M+1,diff,kept:kept.length,privateCounts,indices:idx,pool:pool.length,replay});
```

Next [0,17]. Use efficient R368 for routine classification. For structural progress, exploit label-group capacity clauses and targeted recurrence core extraction near short projected conflicts rather than enumerating all full assignments at every search; test transfer on a disjoint difficult interval, preserving any relaxed witness. R366 exception, six single-mixed strict linear cases, <=3 zero classes and interior nonlinear observation classes remain open. Activity association and independent review pending.
