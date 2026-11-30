# X6 R376 — prefix [0,18] closure and online implication reachability

2026-12-01. Independent informed TASK_RESEARCH, author computation, NOT_REVIEWED. Static auxiliary observer, full joint labels and germ identities retained; P000 unchanged, no native BRC execution or native dynamics attribution. Global main entry blobs 25ae05640c7920104820dba91a1df5e9fafca25e and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613 matched immutable b1cbf7e3a7a022848472772b90c1cc1867569a9e; global P000 V4 projection matched canonical 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, Source V5 bcc2590d3168a28f72e8b9f0f9b1f76faadcd488, ACTIVE human/machine worldview, joint observer, Heartbeat and residual fidelity companions, role, research entry, method, continuation and portable protocol consulted. Gateway identity-only status succeeded but grants no research authority. Original request r2-20261201-0707-x6-read SUCCEEDED at 2026-11-30T23:08:13.702848Z, Source 6f52375162f045d33ac2356cb53bccc0abda66c3, NO_CANONICAL_PUBLICATION_DIRECTORY; native owner projection not evaluated. Lane identity/Activity unconfirmed, no shared mutation or new identity. Parent R375 immutable 040b3df0f7fe69621261cf3b5cca7a92b6ae4dc9:research_notes/portable_direct/2026-12-01_r2_x6_r375_prefix17_binary_conflict_certificates.md blob 805bdd91d8e2f4f695bf84fd86451cb5c5c746b2 matches main. Bounded search for R376 yielded no hits, not a proof of global absence.

## Exact finite classification
Frozen inputs:
a = 134ba0c52f817fddfbd9afd1a0129513e1999688:research_notes/portable_direct/2026-11-30_r2_x6_r354_first11_closure_cross_parent_witness.md (74919f1ff542f7d56ecb2f55025909937bd2506f).
b = f9ef48c530bd2655a0df5a63affd0fdec2167977:research_notes/portable_direct/2026-11-30_r2_x6_r362_prefix02_exact_event_sweep.md (defe86f57fbb7bd577f8c929ee70bd03547b005c).
c = dcc3f4fdeffa7b876d5870ddf494b37a902990fe:research_notes/portable_direct/2026-11-30_r2_x6_r365_prefix05_cross_pencil_endpoint_certificates.md (06d85e3cbc2d264cab8beed928498968b5db5b06).
d = 9b1aed88a5ee8ba8c3b11b90bc9984d9b9b2513b:research_notes/portable_direct/2026-11-30_r2_x6_r368_prefix08_chamber_local_selective_refinement.md (d66377939827670c70fb4375e90ac7f745b035e8).
All four blobs verified. Same 51 endpoints, 49 edges, 98 directed germs, 47 joint labels, 1028 rays, 2225 linear partitions; no repin.

All C(32,2)=496 sets [0,18,k,l], 19<=k<l<=50. 61 collinear, 435 admissible, 307 closed by initial endpoint-only sweep, 128 hard pencils. Initial stats cap=13948 rec=5109 open=319 chambers=19376 distinct=18976 checks=6009384 calls=18533 hits=4134 cross=3798 comp=1698574 added=871. Chamber-local extra start J={18}: arcs=448, valid points=124, singular points omitted=5, events=129, duplicates=130, checks=637829, calls=1337, unresolved=0. All 128 hard pencils closed, no full fallback. Author comparators on same hard pencils: whole selective samples=14588 arcs=7294 points=1451 direct=6133 recursive=2612 survive=0 checks=3689882 calls=6645 events=11933; full samples=15542 arcs=7771 points=1928 direct=6863 recursive=2836 survive=0 checks=4171582 calls=7177 events=12544. Production checks 6647213; not total runtime. All 435 closed. Cumulative 13986 admissible closures =13551+435, inherited geometry 22323, remaining 213591 of 227577 admissible. Mother 1<=K6<=2 unchanged.
Reproduce by executing first JS fence of d with a,b,c as parameters, replace "let k=9;k<51;k++" with "let k=19;k<51;k++" and "sets.push([0,8,k,l])" with "sets.push([0,18,k,l])". To retain the oriented gaps replace "hard:hard.map(r=>({z:r.z,open:r.open}))" with "hard:hard.map(r=>({z:r.z,open:r.open,gaps:r.gaps.map(g=>({pos:g.pos.toString(16),left:g.left?.map(String),right:g.right?.map(String)}))}))". Exact BigInt inherited code; first attempt transport disconnected; read-only recomputation succeeded.

## Online reachability lemma
For h unknown germs use 2h signed literals with complement involution, and reflexive reachability R of the current certified implication graph. Adding edge u->v changes closure exactly to R union (Pred_R(u) x Succ_R(v)). Indeed any new reachable pair has a path using the new edge; choose a simple path (or remove cycles), which uses that edge once, with old prefix and suffix. Conversely concatenate old paths with the edge. With a bit mask R[i] for each successor set, store old R[v], then for each i whose old R[i] contains u, OR R[v] into R[i]. Each row is touched once, so its predecessor test has not been altered before that test. This works even if the new edge creates a cycle. Add both implications of each certified clause, then stop immediately if some literal and its complement reach one another. R375 monotonicity implies every full feasible extension satisfies all learned clauses, hence a contradictory component excludes ALL abstract completions, without capacity pool or geometry. A pair of simple contradictory paths has at most 4h-2 total edges, hence at most that many original clauses suffice; obtain by BFS along recorded original implications. This bound concerns proof extraction, not discovery or minimum certificate. Updates cost O(h) bitset row operations per edge of O(h) bits, and contradiction check O(h) bit tests; complete unary/pair probe bound h(h+1) F queries, recurrence cost additional. No universal width-2 completeness claim. No native state quotient.

## Actual new gap experiment
Test the first 8 oriented gaps in lexicographic pencil/event order from the new prefix; first two are sign reversals of one fixed state (7 distinct up to sign). No capacity pool. Probe unary then binary, ascending germ bit and positive side first; stop online on contradiction. Compare final online closure against independent Floyd-Warshall Boolean closure entry by entry; all matched. Fresh memo replay of EVERY learned failure passed (author checking, not independent review). Rows [Z,U,V,h,unit tests,pair tests,clauses,conflict bit,edge updates,search checks,search misses,replay checks]:
```json
[
[[0,18,19,20],"233ca202c866a208080fff034","1cc35cfc328018b5f30000fca",18,10,0,6,"8000000",6,62565,263,50577],
[[0,18,19,20],"1cc35cfc328018b5f30000fca","233ca202c866a208080fff034",18,10,0,6,"8000000",6,62565,263,50577],
[[0,18,19,25],"232ca302c866a208088ffe034","1cd34cfc328018a4f30001fca",19,38,104,68,"1000000",92,453564,1367,378846],
[[0,18,19,28],"222cb302c866a219088ffc034","1dd34cfc328010a4f30003fca",17,20,0,6,"800000000000",6,61835,261,58921],
[[0,18,19,28],"202cb302c866a219088ffc034","1fd34cfc328010a4f30003fca",17,20,0,6,"800000000000",6,63008,288,59813],
[[0,18,19,31],"2028b302c8622a19088ffc034","1fd34cfc328090a4f30003fca",18,36,56,33,"1",50,166187,618,159592],
[[0,18,19,41],"202c1102c866aa19088ffc034","1fd34cfc328010a4f30003fca",19,38,103,71,"1",79,386270,1118,381181],
[[0,18,20,21],"3cc35ccac0003a3d9900005ce","33ca2242aee8082402fffa30",19,38,77,52,"1000000",84,210656,497,206032]
]
```
Clause counts are descriptive; exact complete lists regenerated by code below. Four oriented gaps have opposite unary failures; four require proceeding to pair probes under this order. For the latter, no claim that full unary propagation or optimized branching would necessarily fail. All eight refuted with certified clauses alone; no statement about remaining 311 gaps. This is a new tested prefix, not independent review. The abstract probe cost is materially higher than ordinary geometry refinement for these cases; keep ordinary R368 production route. First two rows share the opposing unit bit 0x8000000; fourth/fifth share 0x800000000000. These are candidate patterns, not general common cores.

## Reproducible online experiment
Take first JS fence of a truncated before " const col=", append below. Execute new Function("input",base+body)(rows) with rows equal to [Z,U] pairs from table in same order. The exact full original clauses are output, so all replayable masks are reconstructed without needing any search pool. Search checks include initial validation can(U,5), can(V,5). Fresh replay uses empty recursion memo (capacity cache remains exact).
```js
const result=[];
for(const [z,uh] of secondStart){
 memo=Array.from({length:6},()=>new Map());let start=checks,sc=calls;
 let H=germs.reduce((s,[a,b,bit])=>z.includes(a)?s|bit:s,0n),U=BigInt("0x"+uh),V=((1n<<98n)-1n)^H^U;
 assert(!(U&H)&&can(U,5)&&can(V,5),"initial gap");
 let bits=germs.filter(g=>g[2]&H).map(g=>g[2]),n=bits.length,R=Array.from({length:2*n},(_,i)=>1n<<BigInt(i)),clauses=[],tests=[0,0],edgeCount=0;
 function edge(u,v){let bv=1n<<BigInt(v),bu=1n<<BigInt(u);if(R[u]&bv)return;let succ=R[v];for(let i=0;i<R.length;i++)if(R[i]&bu)R[i]|=succ;edgeCount++}
 function contradiction(){for(let i=0;i<n;i++)if((R[2*i]&(1n<<BigInt(2*i+1)))&&(R[2*i+1]&(1n<<BigInt(2*i))))return i;return -1}
 let conflict=-1;
 search:for(let w=1;w<=2;w++){let patterns=w===1?bits.map((_,i)=>[i,i]):bits.flatMap((_,i)=>bits.slice(i+1).map((_,j)=>[i,i+j+1]));for(let [i,j] of patterns)for(let side=0;side<2;side++){
 let m=bits[i]|bits[j];tests[w-1]++;if(can((side?V:U)|m,5))continue;
 clauses.push([side,i,j]);let x=2*i+side,y=2*j+side;edge(x,y^1);edge(y,x^1);conflict=contradiction();if(conflict>=0)break search;
 }}
 let searchChecks=checks-start,searchCalls=calls-sc;
 let A=Array.from({length:2*n},(_,i)=>Array.from({length:2*n},(_,j)=>i===j));for(let [s,i,j] of clauses){let x=2*i+s,y=2*j+s;A[x][y^1]=true;A[y][x^1]=true}for(let k=0;k<2*n;k++)for(let i=0;i<2*n;i++)if(A[i][k])for(let j=0;j<2*n;j++)A[i][j] ||= A[k][j];for(let i=0;i<2*n;i++)for(let j=0;j<2*n;j++)assert(A[i][j]===Boolean(R[i]&(1n<<BigInt(j))),"closure mismatch");
 memo=Array.from({length:6},()=>new Map());start=checks;for(let [s,i,j] of clauses)assert(!can((s?V:U)|bits[i]|bits[j],5),"replay");
 result.push({z,U:uh,V:V.toString(16),h:n,tests,clauses:clauses.map(([s,i,j])=>[s,(bits[i]|bits[j]).toString(16)]),conflict:conflict<0?null:bits[conflict].toString(16),edgeCount,searchChecks,searchCalls,replayChecks:checks-start});
}return result;}return run(P,E,N,0,input,0);
```

Next prefix [0,19]. For structural research extract two shortest contradiction paths from actual learned clauses and test whether a common set of original failed residuals supports them under other gap states; try skipping patterns already implied by certified reachability, while preserving completeness of the width-2 relaxation (an already entailed clause is redundant for that scope). R366 exception and other open strata retained. Activity association and independent review pending.
