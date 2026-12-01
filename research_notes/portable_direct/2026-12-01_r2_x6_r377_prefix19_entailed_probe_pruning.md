# X6 R377 — prefix [0,19], entailed-probe pruning and common two-gap contradiction

2026-12-01, independent informed TASK_RESEARCH; author computation, NOT_REVIEWED. Static auxiliary observer, not native dynamics or native BRC execution. P000 unchanged. Current global main entry blobs 25ae05640c7920104820dba91a1df5e9fafca25e and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613 matched immutable b1cbf7e3a7a022848472772b90c1cc1867569a9e. Global P000 V4 projection matches canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; Source V5, ACTIVE human/machine worldview, joint observer, Heartbeat and residual fidelity companions, role entry, current research method, continuation and portable protocols read. Native request r2-20261201-0813-x6-read SUCCEEDED at 2026-12-01T00:13:29.877496Z, control Source 8b718bd2c5f9d85a6474852a0eeaec1449270baa, NO_CANONICAL_PUBLICATION_DIRECTORY; native owner projection not evaluated, execution authority not granted. Lane identity and Activity association unconfirmed; no shared state mutation, no substitute identity. Parent R376: 6808d08191f54d743d1753ed0829f85499ac805b:research_notes/portable_direct/2026-12-01_r2_x6_r376_prefix18_online_implication_closure.md (blob 7d6f3b10b31fe391cd5dc3154a427669b0b4d666).

## Finite classification
Frozen inputs exact same four pins as R376:
- a=134ba0c52f817fddfbd9afd1a0129513e1999688:research_notes/portable_direct/2026-11-30_r2_x6_r354_first11_closure_cross_parent_witness.md (74919f1ff542f7d56ecb2f55025909937bd2506f)
- b=f9ef48c530bd2655a0df5a63affd0fdec2167977:research_notes/portable_direct/2026-11-30_r2_x6_r362_prefix02_exact_event_sweep.md (defe86f57fbb7bd577f8c929ee70bd03547b005c)
- c=dcc3f4fdeffa7b876d5870ddf494b37a902990fe:research_notes/portable_direct/2026-11-30_r2_x6_r365_prefix05_cross_pencil_endpoint_certificates.md (06d85e3cbc2d264cab8beed928498968b5db5b06)
- d=9b1aed88a5ee8ba8c3b11b90bc9984d9b9b2513b:research_notes/portable_direct/2026-11-30_r2_x6_r368_prefix08_chamber_local_selective_refinement.md (d66377939827670c70fb4375e90ac7f745b035e8)
All four fetched and blob IDs matched. Full 98 directed germs, 47 joint labels, 1028 rays, 2225 linear partitions retained. Exact BigInt. No repin.

465 four-point sets [0,19,k,l], 20<=k<l<=50; 29 collinear, 436 admissible. 435 closed by initial forced residual, one hard pencil Z=[0,19,21,25] with two gaps. Initial stats cap=17142 rec=1823 open=2 chambers=18967 distinct=18640 checks=1427904 calls=3959 hits=1529 cross=1459 comp=262162 added=250. Since Z lacks 18, inherited local selective route leaves it to full event fallback. Exact full samples=100 validArcs=50 validPoints=9 direct=47 recursive=12 survive=0 checks=64339 calls=142 events=98. Production classification checks=1492243 (not total cost of theoretical experiments). No survivors. Cumulative admissible closure 14422=13986+436, geometry 22323, remaining 213155, mother 1<=K6<=2 unchanged. Reproduce by executing first JS fence of d with a,b,c as parameters, changing "let k=9;k<51;k++" to "let k=20;k<51;k++", "sets.push([0,8,k,l])" to "sets.push([0,19,k,l])", and "hard:hard.map(r=>({z:r.z,open:r.open}))" to "hard:hard.map(r=>({z:r.z,open:r.open,gaps:r.gaps.map(g=>({pos:g.pos.toString(16),left:g.left?.map(String),right:g.right?.map(String)}))}))".

Two gaps, oriented masks:
[U,V,left,right]
["33ce30028668020018fffff0","3cc30cefc7917fccdc500000e",[47,148],[19975,74327]]
["33ce30028668020018ffdff0","3cc30cefc7917fccdc500200e",[19975,74327],[75106,313451]].

## Exact entailed-probe pruning lemma
Use R375/376 certified 2-CNF on h unknown germs; literals x,y denote proposed same-side memberships (x=y for a unit); graph has both contraposed edges for each clause. For a satisfiable current 2-CNF C with reflexive reachability R,
C entails (not x or not y) iff
R(x,not x) or R(y,not y) or R(x,not y).
Sufficiency follows by implication and forced negation. Necessity: assuming x and y true, take union of their implication closures. If it contains a literal t and its complement, either one closure already contains both, implying its starting literal reaches its complement by contraposition, or the two closures contain opposite literals, implying x reaches not y by contraposition. If union is consistent it is implication-closed; extend it to a satisfying assignment: in the SCC condensation set the closed union true and its complements false; select remaining sink SCCs as true, their opposite SCCs false. No edge from assigned true to unassigned or false, and contraposition prevents edges from unassigned to assigned false. Since C is satisfiable no SCC equals its opposite; iteration completes. Thus both x,y can be true unless one of the three conditions holds. This is a standard 2-SAT consequence, applied here to the frozen residual oracle, not a claim of novel general 2-SAT theory.
If a candidate residual failure would add an already entailed clause, skip its oracle call, even if that failure is not known. If it was a failure, its clause is redundant; if not, nothing was lost. Induct on ordered probes: pruned and unpruned systems have identical satisfying sets after each common prefix (until contradiction). This preserves exact width-2 relaxation, not full feasibility. Entailed does not mean the underlying residual is itself false; do not store a skipped oracle result as a verified failure. No observer or germ identity is removed.
After contradiction, BFS on original certified implications gives shortest paths in each direction for each contradictory variable. Choose the smallest sum of path lengths and keep the distinct clause IDs. This minimizes the selected pair's total edge length over contradictory variables, not necessarily distinct clause count or all possible proofs. Replay retained oracle failures with fresh memo and verify contradiction on their own implication graph via Floyd-Warshall.

## Actual comparison
Two new gaps and seven distinct oriented prior R376 gap states (omitting one exact sign reversal). Same ascending germ/side order, no capacity pool. Separate fresh recursion memo for each search and each retained-core replay; exact count cache retained. Table rows [Z,U,h, ordinary units,pairs, pruned units,pairs, ordinary clauses,pruned clauses, ordinary checks,pruned checks, core clauses,replay checks, core (side,hex mask)]. Side 0=positive U, 1=negative V. Both methods refuted all nine; every core replayed and its own closure contradicted. Cores were identical under the two methods for this sample (not guaranteed in general). Earlier R376 published clause counts are not reused as current measurements.
```json
[
[[0,19,21,25],"33ce30028668020018fffff0",11,22,40,22,17,27,8,517982,287698,3,141801,[[0,"20000000"],[1,"220000000"],[0,"200000000"]]],
[[0,19,21,25],"33ce30028668020018ffdff0",11,6,0,6,0,3,3,154225,154225,2,104339,[[0,"20000000"],[1,"20000000"]]],
[[0,18,19,20],"233ca202c866a208080fff034",18,10,0,10,0,6,6,62565,62565,2,23259,[[0,"8000000"],[1,"8000000"]]],
[[0,18,19,25],"232ca302c866a208088ffe034",19,38,104,38,63,70,29,453564,279039,6,58193,[[0,"5000000"],[1,"44000000"],[0,"41000000"],[1,"5000000"],[0,"44000000"],[1,"41000000"]]],
[[0,18,19,28],"222cb302c866a219088ffc034",17,20,0,20,0,6,6,61835,61835,2,22028,[[0,"800000000000"],[1,"800000000000"]]],
[[0,18,19,28],"202cb302c866a219088ffc034",17,20,0,20,0,6,6,63008,63008,2,20226,[[0,"800000000000"],[1,"800000000000"]]],
[[0,18,19,31],"2028b302c8622a19088ffc034",18,36,56,36,39,33,16,166187,111158,4,25712,[[0,"41000000"],[1,"40000000"],[1,"80000001000000"],[0,"80000000000000"]]],
[[0,18,19,41],"202c1102c866aa19088ffc034",19,38,103,38,34,77,20,386270,162017,4,42350,[[0,"41000000"],[1,"5000000"],[0,"44000000"],[1,"40000000"]]],
[[0,18,20,21],"3cc35ccac0003a3d9900005ce",19,38,77,38,31,52,16,210656,80699,3,17067,[[0,"204000000"],[1,"200000000"],[1,"4000000"]]]
]
```
Totals: 228 unit probes each; pair probes 380 ->184 (196 omitted, 51.58%); search checks 2076292 ->1262244 (39.21% reduction); learned clauses 280 ->110; core total 28 clauses, replay checks 454975 per method. Includes initial feasibility validation. Not wall-clock benchmarking. All old gaps are adaptation evidence, only two new gap states here; no universal width-2 completeness claim.

## Common three-clause obstruction across both new chambers
Intersect their positive and negative base masks separately:
U*=33ce30028668020018ffdff0, V*=3cc30cefc7917fccdc500000e.
This forgets a single previously fixed germ bit 0x2000, so H grows from 11 to 12. Let g=21->5 (0x20000000), j=21->23 (0x200000000). The three exact verified failures are
not F5(U* union {g}), not F5(U* union {j}), not F5(V* union {g,j}).
By monotonicity first two force both g,j into negative side, third then contradicts. This one proof excludes ALL 4096 abstract assignments on the common state, hence both original chambers (and any compatible parameter event regardless of the forgotten bit sign, subject to all other fixed masks). No geometry implementation needed for this conclusion. Fresh memo separately per query: 102114,57839,2395 capacity checks respectively; total 162348. As a discriminating negative test, F5(V* union {g}) returned true (562 checks): the second chamber's direct opposite-unit proof does not survive intersection. It is not legitimate to infer all single-germ probes succeed or that the common three-clause proof is globally minimal. This is an actual local cross-gap certificate, not yet cross-pencil generalization. R366 exception and other strata preserved.

## Reproduction of probe and common-support experiments
Use first JS fence of a truncated before " const col=", append following body; execute new Function("input",base+body)(rows) where rows are [Z,U] pairs extracted from the JSON table. It reconstructs each core and tests, using R354 exact residual routine unchanged. Fresh memo per search/replay. 
```js
const result=[];
for(const [z,uh] of secondStart){
 let H=germs.reduce((s,[a,b,bit])=>z.includes(a)?s|bit:s,0n),U=BigInt("0x"+uh),V=((1n<<98n)-1n)^H^U;
 let bits=germs.filter(g=>g[2]&H).map(g=>g[2]),n=bits.length;
 function probe(skip){memo=Array.from({length:6},()=>new Map());let start=checks,sc=calls;
 assert(!(U&H)&&can(U,5)&&can(V,5),"initial gap");
 let R=Array.from({length:2*n},(_,i)=>1n<<BigInt(i)),adj=R.map(()=>[]),clauses=[],tests=[0,0],skips=[0,0];
 function edge(u,v,c){adj[u].push([v,c]);let bv=1n<<BigInt(v),bu=1n<<BigInt(u);if(R[u]&bv)return;let succ=R[v];for(let i=0;i<R.length;i++)if(R[i]&bu)R[i]|=succ}
 function reach(u,v){return Boolean(R[u]&(1n<<BigInt(v)))}
 function contradiction(){for(let i=0;i<n;i++)if(reach(2*i,2*i+1)&&reach(2*i+1,2*i))return i;return -1}
 let conflict=-1;
 search:for(let w=1;w<=2;w++){let patterns=w===1?bits.map((_,i)=>[i,i]):bits.flatMap((_,i)=>bits.slice(i+1).map((_,j)=>[i,i+j+1]));for(let [i,j] of patterns)for(let side=0;side<2;side++){
 let x=2*i+side,y=2*j+side;
 if(skip&&(reach(x,x^1)||reach(y,y^1)||reach(x,y^1))){skips[w-1]++;continue}
 tests[w-1]++;if(can((side?V:U)|bits[i]|bits[j],5))continue;
 let c=clauses.length;clauses.push([side,i,j]);edge(x,y^1,c);edge(y,x^1,c);conflict=contradiction();if(conflict>=0)break search;
 }}
 let searchChecks=checks-start,searchCalls=calls-sc;
 function path(u,v){let prev=new Map([[u,null]]),q=[u];for(let k=0;k<q.length&&!prev.has(v);k++)for(let [to,c] of adj[q[k]])if(!prev.has(to)){prev.set(to,[q[k],c]);q.push(to)}assert(prev.has(v),"path");let ids=[];for(let t=v;t!==u;){let [p,c]=prev.get(t);ids.push(c);t=p}return ids.reverse()}
 let ids=[],edges=0;if(conflict>=0){let best=null;for(let i=0;i<n;i++)if(reach(2*i,2*i+1)&&reach(2*i+1,2*i)){let p=path(2*i,2*i+1),q=path(2*i+1,2*i),l=[...new Set([...p,...q])];if(!best||p.length+q.length<best.edges)best={ids:l,edges:p.length+q.length}}({ids,edges}=best)}
 memo=Array.from({length:6},()=>new Map());start=checks;for(let id of ids){let [s,i,j]=clauses[id];assert(!can((s?V:U)|bits[i]|bits[j],5),"replay")}
 let A=R.map((_,i)=>R.map((_,j)=>i===j));for(let id of ids){let [s,i,j]=clauses[id],x=2*i+s,y=2*j+s;A[x][y^1]=true;A[y][x^1]=true}
 for(let k=0;k<A.length;k++)for(let i=0;i<A.length;i++)if(A[i][k])for(let j=0;j<A.length;j++)A[i][j] ||= A[k][j];
 assert(conflict<0||A.some((r,i)=>r[i^1]&&A[i^1][i]),"reduced proof");
 return {tests,skips,clauses:clauses.length,conflict,searchChecks,searchCalls,edges,core:ids.map(id=>{let [s,i,j]=clauses[id];return [s,(bits[i]|bits[j]).toString(16)]}),replayChecks:checks-start};
 }
 let ordinary=probe(false),pruned=probe(true);assert((ordinary.conflict>=0)===(pruned.conflict>=0),"status mismatch");result.push({z,U:uh,V:V.toString(16),h:n,ordinary,pruned});
}return result;}return run(P,E,N,0,input,0);
```
Common-support body (same base, call new Function(base+body)()):
```js
{let U=BigInt("0x33ce30028668020018ffdff0"),V=BigInt("0x3cc30cefc7917fccdc500000e");let core=[[0,"20000000"],[1,"220000000"],[0,"200000000"],[1,"20000000"]];let ans=core.map(([s,b])=>{memo=Array.from({length:6},()=>new Map());let start=checks;return {s,b,fail:!can((s?V:U)|BigInt("0x"+b),5),checks:checks-start}});return {U:U.toString(16),V:V.toString(16),ans,decoded:core.map(([s,b])=>[s,germs.filter(g=>g[2]&BigInt("0x"+b)).map(g=>g.slice(0,2))])};}}return run(P,E,N,0,0,0);
```

Next: prefix [0,20], keep ordinary R368 classification as faster route; for structural progress test shared cores on intersections of adjacent and nonadjacent gap states, prioritize same pair g,j before new oracle search, retain actual negative tests. Large prefix [0,18] remaining untested abstract gaps still open for width-2; no need to redo already geometrically closed classes. Independent review and Activity association pending.
