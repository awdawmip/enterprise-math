# X6 R378 — prefix [0,20] and a common four-variable contradiction across two pencils / three chambers

2026-12-01. Independent informed TASK_RESEARCH; author proof and exact computation, NOT_REVIEWED. Static auxiliary observer algebra, not native dynamics or native BRC execution; P000 unchanged. Real lane researcher/Activity unconfirmed; no substitute identity or protected shared mutation. Native exact request r2-20261201-0906-x6-read SUCCEEDED, observed 2026-12-01T01:06:46.280471Z, Source e8c9f71356c8105bf3dfc878d8fb491777443efb, NO_CANONICAL_PUBLICATION_DIRECTORY; owner projection not evaluated and execution_authorized=false. Current global main bootstrap/manual blobs match immutable b1cbf7e3a7a022848472772b90c1cc1867569a9e (25ae05640c7920104820dba91a1df5e9fafca25e,108cd58e0458070b5f1a8171d2f66c8c3d0aa613). P000 V4 projection matched canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; Source V5, ACTIVE human/machine worldview, joint-observer and residual fidelity/Heartbeat companions, task role, current research method, portable and continuation context consulted. Reuse exact joint-residual recursion on static auxiliary model. No mathematical promotion.

Parent R377: b2a7b17bb2da739a906e322a5e144e8874c9f574:research_notes/portable_direct/2026-12-01_r2_x6_r377_prefix19_entailed_probe_pruning.md (dee22be12e58d805a53617a09a648e939aa12402). Frozen inputs fetched, unchanged, blob matches:
- a=134ba0c52f817fddfbd9afd1a0129513e1999688:research_notes/portable_direct/2026-11-30_r2_x6_r354_first11_closure_cross_parent_witness.md (74919f1ff542f7d56ecb2f55025909937bd2506f)
- b=f9ef48c530bd2655a0df5a63affd0fdec2167977:research_notes/portable_direct/2026-11-30_r2_x6_r362_prefix02_exact_event_sweep.md (defe86f57fbb7bd577f8c929ee70bd03547b005c)
- c=dcc3f4fdeffa7b876d5870ddf494b37a902990fe:research_notes/portable_direct/2026-11-30_r2_x6_r365_prefix05_cross_pencil_endpoint_certificates.md (06d85e3cbc2d264cab8beed928498968b5db5b06)
- d=9b1aed88a5ee8ba8c3b11b90bc9984d9b9b2513b:research_notes/portable_direct/2026-11-30_r2_x6_r368_prefix08_chamber_local_selective_refinement.md (d66377939827670c70fb4375e90ac7f745b035e8).

## Classification
435 sets [0,20,k,l], 21<=k<l<=50. 22 geometry rejects, 413 admissible all closed by initial forced residual. Initial cap=15525 rec=2511 open=0 chambers=18036 distinct=17732 checks=1417742 calls=3405 hits=2189 cross=2084 comp=414056 added=300. No hard pencils, no further event scans or survivors. Cumulative admissible closure 14835=14422+413; global geometric rejects 22323 (already counted globally), remaining 212742 of 249900. Mother 1<=K6<=2 unchanged. Reproduce using first JS fence of d with a,b,c as parameters; replace "let k=9;k<51;k++" with "let k=21;k<51;k++" and "sets.push([0,8,k,l])" with "sets.push([0,20,k,l])". Same 98 directed germs, 47 joint labels, 1028 rays, 2225 partitions and BigInt arithmetic.

## Common residual width monotonicity
Let B=(U,V) be a disjoint partial binary sign state on fixed full germ set G. F=F5 is downward closed as in R364/R377. Width-w relaxation L_w(B) consists of all clauses forbidding same-side additions J of size <=w for which F(U union J) or F(V union J) is false, J subset of unknown G\(U union V). Include empty clause for a failed base. Let B' be a restriction (forgetting fixed signs) of B. Any clause in L_w(B') restricted by the extra signs in B is either satisfied, or becomes a clause of L_w(B): for the unsatisfied/unset case, already fixed literals in its forbidden conjunction agree with the probed side, so their germs are in that side of B, and monotonicity transfers the original failure. Width cannot increase. Thus any satisfying assignment of L_w(B) extends to an assignment satisfying L_w(B') by retaining B's fixed signs; conversely UNSAT of L_w(B') implies UNSAT of L_w(B). For an aligned family B_i the componentwise intersection B_* is the greatest common restriction in inclusion order. If L_w(B_*) is SAT, no further forgetting or larger aligned family containing these states has a width-w common-base refutation. This is only about the complete width-w relaxation, not F5 completion. No geometry or observer library erased. The sign-reversed orientation is a different alignment; negative tests here are for tested alignment. This gives an exact pruning rule for attempts to grow common low-width certificates.

## Cross-pencil result: three chambers, four variables, five clauses
Use R377 table row indices 0..8, in order as stored (zero based). Row 4 and 5 both Z=[0,18,19,28]; row 7 Z=[0,18,19,41]. Their intersection is U*=202c1102c866a219088ffc034, V*=1dd34cfc328010a4f30003fca. There are 21 unknown germs (2^21=2097152 abstract assignments). Let A=19->18, B=18->28, C=18->20, D=19->25, with truth meaning positive membership. Five exact failures, side 0=U, 1=V:
[side,added mask,checks with a fresh recursion memo for each query]
[0,"400002000000",11710] (not A or not B)
[1,"400000000000",19568] (B)
[1,"6000000",7602] (A or C)
[0,"2004000000",42297] (not C or not D)
[1,"2002000000",7755] (A or D)
Each verified false, sum 88932 capacity checks. B true forces A false, which forces C and D true, contradicting not C or not D. Thus the full common abstract cube is excluded, including all original three chambers; two distinct pencils genuinely share the same proof, not just a common graph shape. This is an adaptation experiment on previously geometrically excluded chambers, not new independent validation. No additional pencil counted in classification.

Discovery: first try union of original short cores on pairwise intersections, orient second state to maximize number of matching fixed signs (ties preserve orientation). All 36 pairs, 214 oracle queries, 804858 capacity checks. Only the two same-pencil pairs [0,1] and [4,5] yield UNSAT by old cores; 10 cross-pencil pairs retain partial clauses, 24 cross-pencil pairs retain none. Then use fresh R377 entailed-pruned width-2 search on four chosen cross-pencil intersections (same orientation):
[rows,U,V,h,unit,pair,skipped pairs,clauses,conflict,search checks,replay checks]
[5,6;2028b302c8622219088ffc034;1fd34cfc328010a4f30003fca;20;40;256;124;51;none;449492;0]
[5,7;202c1102c866a219088ffc034;1fd34cfc328010a4f30003fca;20;40;74;37;29;yes;296953;83786]
[3,4;222ca302c866a208088ffc034;1cd34cfc328010a4f30001fca;22;44;384;78;26;none;481206;0]
[2,3;232ca202c866a208080ffe034;1cc34cfc328018a4f30000fca;23;46;506;0;46;none;1540854;0]
For the three completed searches with no conflict, the complete width-2 relaxation is SAT by the 2-SAT criterion and R377 pruning equivalence. The theorem above bounds aligned family enlargement involving those pairs. The five-clause proof discovered on [5,7] survives adding row 4, as verified independently with fresh memo per clause. Enlargement [4,5,6,7] retains three negative-side failures but loses both positive-side failures (421,19568,7602,378,7755 checks respectively); enlargement [3,4,5,7] retains none of these five failures (7860,9539,523,10355,523 checks). These are failures of this particular core, not an exhaustive proof about those enlarged bases.

## Reproduction
Use first JS fence of a truncated before " const col=" as base; rows=JSON.parse(first JSON fence of R377). For pair search use first JS fence of R377 (probe/replay body) with replacements:
- for(const [z,uh] of secondStart){ -> for(const [z,uh,vh] of secondStart){
- let H=germs.reduce((s,[a,b,bit])=>z.includes(a)?s|bit:s,0n),U=BigInt("0x"+uh),V=((1n<<98n)-1n)^H^U; -> let U=BigInt('0x'+uh),V=BigInt('0x'+vh),H=((1n<<98n)-1n)^U^V;
- let ordinary=probe(false),pruned=probe(true);assert((ordinary.conflict>=0)===(pruned.conflict>=0),"status mismatch");result.push({z,U:uh,V:V.toString(16),h:n,ordinary,pruned}); -> let pruned=probe(true);result.push({z,U:uh,V:V.toString(16),h:n,pruned});
Execute new Function("input",base+body)(array of [row-index-pair,U,V] from table above). R377 shortest path replay uses one fresh memo shared across retained clauses; final triple checks use fresh memo separately.

For pairwise old core scan and enlargement validation append the following body to base, call new Function("input",base+body)(rows):
```js
const all=(1n<<98n)-1n,pc=x=>{let n=0;while(x){x&=x-1n;n++}return n};
const R=secondStart.map(r=>{let z=r[0],u=BigInt("0x"+r[1]),h=germs.reduce((s,[a,b,bit])=>z.includes(a)?s|bit:s,0n),v=all^h^u;return {z,u,v,h,c:r[13].map(([s,b])=>[s,BigInt("0x"+b)])}});
let out=[],start=checks,queries=0;
for(let i=0;i<R.length;i++)for(let j=i+1;j<R.length;j++){
 let a=R[i],b=R[j];let flip=pc(a.u&b.u)+pc(a.v&b.v)<pc(a.u&b.v)+pc(a.v&b.u);
 if(flip)b={...b,u:b.v,v:b.u,c:b.c.map(([s,m])=>[s^1,m])};
 let u=a.u&b.u,v=a.v&b.v,h=all^u^v;
 let candidates=[...new Map([...a.c,...b.c].map(([s,m])=>[s+":"+m,[s,m]])).values()],found=[];memo=Array.from({length:6},()=>new Map());let sc=checks;
 for(let [s,m] of candidates){assert((m&h)===m,"unknown");queries++;if(!can((s?v:u)|m,5))found.push([s,m]);}
 let bits=germs.filter(g=>g[2]&h).map(g=>g[2]),n=bits.length,adj=Array.from({length:2*n},(_,i)=>1n<<BigInt(i));
 for(let [s,m] of found){let ids=bits.flatMap((b,i)=>b&m?[i]:[]);assert(ids.length>=1&&ids.length<=2,"width");let x=2*ids[0]+s,y=2*ids[ids.length-1]+s;adj[x]|=1n<<BigInt(y^1);adj[y]|=1n<<BigInt(x^1)}
 for(let k=0;k<adj.length;k++)for(let t=0;t<adj.length;t++)if(adj[t]&(1n<<BigInt(k)))adj[t]|=adj[k];
 let unsat=bits.some((_,i)=>Boolean(adj[2*i]&(1n<<BigInt(2*i+1)))&&Boolean(adj[2*i+1]&(1n<<BigInt(2*i))));
 out.push({i,j,flip,h:n,cap:[count(u),count(v)],tested:candidates.length,retained:found.map(([s,m])=>[s,m.toString(16)]),unsat,checks:checks-sc,u:u.toString(16),v:v.toString(16)});
}
let scan={queries,checks:checks-start,out};
// Enlargement experiment ran in a separate fresh invocation of the base (fresh count cache), so to reproduce counts exactly run this block separately with the same R and pc definitions.
const core=[[0,"400002000000"],[1,"400000000000"],[1,"6000000"],[0,"2004000000"],[1,"2002000000"]];let enlargement=[];
for(const idx of [[5,7],[4,5,7],[4,5,6,7],[3,4,5,7]]){
 let u=idx.reduce((s,i)=>s&R[i].u,all),v=idx.reduce((s,i)=>s&R[i].v,all),h=all^u^v;
 let items=core.map(([s,b])=>{let m=BigInt("0x"+b);assert((m&h)===m,"unknown");memo=Array.from({length:6},()=>new Map());let start=checks,fail=!can((s?v:u)|m,5);return {s,b,g:germs.filter(g=>g[2]&m).map(g=>g.slice(0,2)),fail,checks:checks-start}});
 enlargement.push({idx,u:u.toString(16),v:v.toString(16),h:pc(h),items});
}
return {scan,enlargement};}return run(P,E,N,0,input,0);
```

Next: prefix [0,21]; evaluate cluster growth on more of the 319 R376 hard gaps, choosing small sign-intersection loss and using SAT pair witnesses to avoid fruitless larger common-base width-2 searches. Preserve distinct observation identities, test on held-out gaps separately, do not infer global K6 closure. Activity association and independent review pending.
