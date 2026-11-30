# X6 R361 — prefix [0,1] four-zero closure, cut-edge bound and an exceptional singleton counterexample

2026-11-30; informed independent TASK_RESEARCH, author proof and exact computation, NOT_REVIEWED. Auxiliary static observer algebra only; no native dynamics or native residual attribution. P000 unchanged. Researcher identity and Activity association unconfirmed; no shared Task/CLAIM/Result/Review mutation. Parent R360 969acf227e3bd521e4bd885cd2c42327550ce914:research_notes/portable_direct/2026-11-30_r2_x6_r360_five_zero_closure_four_zero_pilot.md, blob 7dd37154b7b1600a681a1da61c13a58e5529fb2f, matched current main. Frozen R354 executable 134ba0c52f817fddfbd9afd1a0129513e1999688:research_notes/portable_direct/2026-11-30_r2_x6_r354_first11_closure_cross_parent_witness.md, blob 74919f1ff542f7d56ecb2f55025909937bd2506f. 51 points, 49 edges, 98 directed germs, 47 joint labels, 1028 rays, 2225 linear bank unchanged. Current exact X6 read r2-20261130-1610-x6-read SUCCEEDED 2026-11-30T08:10:39.979862Z at 1ac81fff447d880f9db7209f869f0d21984d771d: NO_CANONICAL_PUBLICATION_DIRECTORY, native operational/owner projection not evaluated, execution_authorized=false. Authenticated backend transport verified; no borrowed session. Global canonical main snapshot 7afe0d18732a536891303a371a6f05e01b13a8fb matched both entry blobs (25ae05640c7920104820dba91a1df5e9fafca25e, 108cd58e0458070b5f1a8171d2f66c8c3d0aa613), P000 V4 projection matched 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; Source V5 bcc2590d3168a28f72e8b9f0f9b1f76faadcd488 and current foundation projection e187042f8b16f974c962609b9c69c457e6a84a02, joint/residual contracts, ACTIVE worldview, informed role and portable/continuation/method rules read.

## 1. A stronger finite covering theorem

Fix a noncollinear base four-set Z (no three collinear), and use the exact R360 rational pencil q=sU+tW. Let c(Z) count the original undirected carrier edges with precisely one endpoint in Z (count edge identities, not distinct geometric lines). Use the frozen germ observation sign of the first nonzero in q(P_a), B_q(P_a,P_b)=q(P_a+P_b)-q(P_a)-q(P_b), q(P_b). All signs are considered up to simultaneous global reversal.

The full critical set of R360 has size at most 50+c(Z), improving 50+g(Z). Proof: 47 outside endpoint evaluation roots and three singular pencil members are already included. A germ starting outside Z has its first functional equal to its outside endpoint evaluation. If both endpoints are in Z, its middle functional can vanish only when the quadratic restricts identically to their connecting auxiliary projective line (its two squared endpoint terms and cross term vanish). A line contained in a conic implies a linear factor, hence singular, so that root is already among the three singular members. In particular the cross functional is not identically zero in a pencil containing nonsingular forms. For an edge leaving Z, only the outgoing germ from Z can add one root: the first non-identically-zero cross functional, or, if identically zero, the outside endpoint evaluation already counted. Thus the bound. Each of the 47 outside endpoint roots and the three singular points is invalid for exactly-four nonsingular classification; any valid critical singleton must be a root of at least one of the c(Z) cross functionals. Consequently there are at most 50+c(Z) open arcs and at most c(Z) valid singletons; valid representatives are bounded by 50+2c(Z).

Further exact reduction: at a valid critical singleton choose a continuous nonvanishing local affine lift q(r) of the pencil, with r=0 there. All noncritical germ signs agree on both neighboring arcs. For every critical cut germ, the cross term is a nonzero linear function vanishing simply, say b_g r. At r=0 its sign is instead f_g=sgn(q(0)(P_b)), which is nonzero. The singleton agrees with the right arc iff f_g=sgn(b_g) for all critical germs, and with the left arc iff f_g=-sgn(b_g) for all. If a single germ is critical, agreement is automatic. A singleton requiring a separate mask test therefore has at least two critical cut germs with conflicting choices of side; each cut edge contributes at most one critical position. There are at most floor(c(Z)/2) such exceptional singletons. The resulting upper bound on sufficient exact representative tests is 50+c(Z)+floor(c(Z)/2). This is a bound on tests of the static necessary predicate, not native state equivalence. The full germ masks and joint label identity remain intact. The exact comparison with neighboring masks (or any arc mask in the same pencil) is a valid skip certificate, but no singleton may be discarded merely because the open arcs are sampled.

## 2. Full geometric inventory and actual classification

Exact triple determinant computation on frozen P finds 527 collinear triples. The quadruple inventory by first index [first,total,collinear-rejected,admissible] is:

```json
[[0,19600,891,18709],[1,18424,2015,16409],[2,17296,925,16371],[3,16215,1115,15100],[4,15180,855,14325],[5,14190,610,13580],[6,13244,804,12440],[7,12341,512,11829],[8,11480,730,10750],[9,10660,2270,8390],[10,9880,1933,7947],[11,9139,1560,7579],[12,8436,357,8079],[13,7770,351,7419],[14,7140,501,6639],[15,6545,1141,5404],[16,5984,205,5779],[17,5456,205,5251],[18,4960,234,4726],[19,4495,820,3675],[20,4060,638,3422],[21,3654,411,3243],[22,3276,194,3082],[23,2925,298,2627],[24,2600,962,1638],[25,2300,279,2021],[26,2024,253,1771],[27,1771,90,1681],[28,1540,123,1417],[29,1330,102,1228],[30,1140,81,1059],[31,969,63,906],[32,816,78,738],[33,680,76,604],[34,560,74,486],[35,455,93,362],[36,364,57,307],[37,286,57,229],[38,220,141,79],[39,165,44,121],[40,120,80,40],[41,84,20,64],[42,56,40,16],[43,35,10,25],[44,20,16,4],[45,10,7,3],[46,4,1,3],[47,1,1,0]]
```
Totals [249900,22323,227577]. Every collinear-rejected four-set is impossible for a nonsingular conic; this is complete combinatorial filtering, not a sign-recursion exclusion of the remaining admissible sets.

New work: all [0,1,k,l], 2<=k<l<=50, except the three already closed R360 pilot pencils [0,1,2,3], [0,1,3,4], [0,1,4,5]. The new domain has 1173 sets, 46 geometrically impossible and 1127 admissible pencils. Shared frozen observer bank and exact recurrence memo within each consecutive block of 24 four-sets, reset between blocks and each of the following three ranges. No changes to recurrence. The full per-pencil R360 samples were actually evaluated; the new cut bound and valid-singleton bound were asserted for every admissible pencil, and the singleton-mask audit used exact mask equality against all valid arc masks.

Rows [kLo,kHi,sets,skip,germRoots,allRoots,samples,singular,extra,direct,recursive,survive,uniqueMasksSum,capacityChecks,memoMisses,validPoints,validArcs,novelPointMasksSum,cutSum]:

```json
[[2,5,183,4,9150,9332,18664,537,7824,9527,776,0,9150,2423318,4973,971,9332,0,1028],[6,20,555,19,26818,27511,55022,1608,22919,28313,2182,0,26819,4854472,10537,2984,27511,1,3210],[21,49,435,23,19887,20415,40830,1236,17298,20594,1702,0,19887,2834124,5535,1881,20415,0,2074]]
```
Totals (starting from sets column) [1173,46,55855,57258,114516,3381,48041,58434,4660,0,55856,10111914,21045,5836,57258,1,6312]. All survivors empty. The uniqueMasksSum is the sum of per-pencil distinct canonical pairs, not global distinct count. All valid masks undergo original joint-label count crosscheck in each pencil. These totals count parameter representatives, not individual real coefficient forms. Exact recurrence excluded every valid representative in the new pencils; together with three prior R360 pilots the entire prefix [0,1] (1176 sets) is covered. With the three other R360 pilots, 1133 admissible pencils have been excluded and 46 impossible sets in this prefix classified; all other geometrically impossible sets are now known by exact inventory, but remaining admissible pencils need testing. No midpoint refinement. Mother 1<=K6<=2 unchanged.

## 3. Exact counterexample to an arc-only cover

Only one novel singleton mask was observed in these 1127 new admissible pencils. It is in Z=[0,1,18,20]. Independent focused re-execution of the same per-pencil solver (fresh memo) identified:

```json
{"Z":[0,1,18,20],"U":[11407,0,1,732,-248,-12],"W":[67320,0,0,-3960,0,0],"st":[12,-1],"q":[5797,0,1,1062,-248,-12],"mask":"c20000c0ffbc5c2c0ffcc023:33dffff3f0043a3d3f0033fdc","tangencies":[{"u":1,"v":2,"bit":"8","fallback":-11,"crossU":-330,"crossW":-3960},{"u":20,"v":41,"bit":"10000000000000000000","fallback":-396,"crossU":1980,"crossW":23760}],"state":"recursive"}
```

Coefficient order is x²,y²,z²,xy,xz,yz; q=(12U-W)/12. Exactly four zeros and nonzero determinant checked. Both fallback signs are negative, while the cross slopes in the local affine coordinate t/s are opposite. Hence neither adjacent arc reproduces the singleton sign vector (and full exact mask audit confirmed no other arc reproduces its canonical pair either). The coarse necessary predicate still excludes this singleton recursively; this is a counterexample to dropping all singleton tests, not a counterexample to the X6 mother objective. Focused rerun: 104 samples, 3 singular, 37 extra, 42 direct, 22 recursive, 0 survivors; 71191 checks and 235 memo misses with fresh per-pencil memo (different from the shared-block counters). This identifies the precise residual sign distinction that a naive arc-only representation would erase.

## 4. Reproduction

Read the two frozen notes as UTF-8 strings r354 and r360. Extract their first JS fences; the R354 prefix builds P,E,N, carrier and exact solver; the R360 body is the existing exact four-set solver. The following executed transformations share the bank and memo only inside blocks and add coverage checks and the exact singleton audit. Run one range at a time.

```js
function batch(r354,r360,lo,hi){
 const fence=s=>s.match(/\x60\x60\x60js\n([\s\S]*?)\x60\x60\x60/)[1];
 let base=fence(r354).split(" const col=")[0],body=fence(r360);
 body=body.replace("let singular=0,","let pointMasks=new Set(),arcMasks=new Set(),validPoints=0,validArcs=0; let singular=0,").replace("let k=key(a,b),state=masks.get(k);","let k=key(a,b);if(kind==='point'){pointMasks.add(k);validPoints++}else{arcMasks.add(k);validArcs++}let state=masks.get(k);").replace("return {z,germRoots,","return {z,validPoints,validArcs,novelPointMasks:[...pointMasks].filter(k=>!arcMasks.has(k)).length,cut:E.filter(([a,b])=>z.includes(a)!==z.includes(b)).length,germRoots,");
 let src=base+"\nconst results=[]; for(const first of secondStart){let c0=checks,m0=calls;const r=(()=>{"+body.trimEnd().slice(0,-1)+"})();if(!r.skip){r.checks-=c0;r.calls-=m0;assert(r.allRoots<=50+r.cut,'cut root bound');assert(r.validPoints<=r.cut,'valid singleton bound')}results.push(r)}return results;}\nreturn run(P,E,N,0,sets,0);";
 let sets=[];for(let k=lo;k<=hi;k++)for(let l=k+1;l<51;l++)if(![[2,3],[3,4],[4,5]].some(([x,y])=>x===k&&y===l))sets.push([0,1,k,l]);
 let rows=[];for(let i=0;i<sets.length;i+=24)rows.push(...new Function("sets",src)(sets.slice(i,i+24)));
 return rows;
}
```

For geometric inventory append to the same base prefix:
```js
let tri=Array.from({length:51},()=>Array.from({length:51},()=>Array(51).fill(false))),nt=0;
for(let a=0;a<49;a++)for(let b=a+1;b<50;b++)for(let c=b+1;c<51;c++){if(!dot(L[a][b],P[c])){tri[a][b][c]=true;nt++}}
let rows=[];for(let a=0;a<48;a++){let total=0,skip=0;for(let b=a+1;b<49;b++)for(let c=b+1;c<50;c++)for(let d=c+1;d<51;d++){total++;if(tri[a][b][c]||tri[a][b][d]||tri[a][c][d]||tri[b][c][d])skip++}rows.push([a,total,skip,total-skip])}return {nt,rows};}
return run(P,E,N,0,0,0);
```

The focused witness is reproducible by retaining q, parameter, key and tangency list for point samples, building the set of all valid arc keys, and returning point keys absent from that set. Do not infer zero novel masks elsewhere. Next: prefix [0,2] (skip any actually completed pilot, none in that prefix); consider using the proved adjacent-side criterion to avoid redundant singleton recurrence evaluation, but always retain exceptional exact singleton masks. All six earlier pilots and the [0,1] prefix must not be repeated. Independent review and Activity association remain pending.
