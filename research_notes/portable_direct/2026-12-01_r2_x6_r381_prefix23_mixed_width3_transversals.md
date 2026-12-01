# X6 R381 — prefix [0,23], signed transversal repair of width-three witnesses

2026-12-01. Independent informed TASK_RESEARCH; author proof and exact computation, NOT_REVIEWED. Static auxiliary observer algebra, not native dynamics or typed BRC computation. P000 unchanged. Reuse the full joint-observer residual recurrence; no scientific repin. Global entries main@51f33e387aa33efb89d181fffc13b8bba760758c matched blobs 25ae05640c7920104820dba91a1df5e9fafca25e and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613; global P000 V4 projection matched canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc. Source foundation startup projection and five companion blob metadata matched, including V5 bcc2590d3168a28f72e8b9f0f9b1f76faadcd488. ACTIVE worldview, role, method, portable and continuation rules read. Native X6 request r2-20261201-1212-x6-read SUCCEEDED at 2026-12-01T04:12:34.976293Z, Source cca9eae429a2ff018cd9a62fd71662f6568c0e7f, NO_CANONICAL_PUBLICATION_DIRECTORY, native operational/owner projection not evaluated, execution_authorized=false. Authenticated transport does not establish lane Researcher-ID; Activity association unconfirmed. No shared Task mutation or replacement identity.

Parent: ff64d876ef4312fd697af5957c8214e26832e530:research_notes/portable_direct/2026-12-01_r2_x6_r380_prefix22_anchor_width_barrier.md (blob 93029a8f1bcdabc752d4a22133204d09c00a6ceb, also matched current main). Frozen source inputs a,b,c,d:
- a=134ba0c52f817fddfbd9afd1a0129513e1999688:research_notes/portable_direct/2026-11-30_r2_x6_r354_first11_closure_cross_parent_witness.md (74919f1ff542f7d56ecb2f55025909937bd2506f)
- b=f9ef48c530bd2655a0df5a63affd0fdec2167977:research_notes/portable_direct/2026-11-30_r2_x6_r362_prefix02_exact_event_sweep.md (defe86f57fbb7bd577f8c929ee70bd03547b005c)
- c=dcc3f4fdeffa7b876d5870ddf494b37a902990fe:research_notes/portable_direct/2026-11-30_r2_x6_r365_prefix05_cross_pencil_endpoint_certificates.md (06d85e3cbc2d264cab8beed928498968b5db5b06)
- d=9b1aed88a5ee8ba8c3b11b90bc9984d9b9b2513b:research_notes/portable_direct/2026-11-30_r2_x6_r368_prefix08_chamber_local_selective_refinement.md (d66377939827670c70fb4375e90ac7f745b035e8).
All four exact blob hashes matched on read. Same 98 directed germs, 47 joint labels, 1028 rays, 2225 partitions.

## 1. Exact prefix classification

All 351 four-sets [0,23,k,l], 24<=k<l<=50: 8 collinear exclusions, 343 admissible pencils all closed by initial forced residual rejection. cap=14215 rec=1226 open=0 chambers=15441 distinct=15205 checks=960372 calls=2774 hits=996 cross=937 comp=135969 added=206. No hard pencil, fallback or surviving sample. Executed first JS fence of d with a,b,c, replacing "let k=9;k<51;k++" by "let k=24;k<51;k++" and "sets.push([0,8,k,l])" by "sets.push([0,23,k,l])". Cumulative admissible closed=15947=15604+343; geometry exclusions 22323 already globally counted; remaining 211630 of 249900. Mother 1<=K6<=2 unchanged.

## 2. Signed transversal repair lemma

Let F be a downward-closed residual feasibility predicate on a finite fixed germ universe G, disjoint fixed signs U,V, H=G minus (U union V), and width w>=1. Assume F(U), F(V). Define the positive and negative hypergraphs E_s consisting of all nonempty J subset H of size at most w such that F(B_s union J) is false, where B_+=U and B_-=V. The completion assigning D subset H to negative and H minus D to positive satisfies the full width-w relaxation iff D intersects every edge of E_+ and no edge of E_- is contained in D. Proof: a violated positive clause is precisely a positive bad edge contained in H minus D; a violated negative clause is precisely a negative bad edge contained in D. This characterization is exact for the width relaxation only.

When |H minus D|>=w, it suffices to enumerate the positive bad w-subsets of H: every smaller bad subset of H minus D extends to a bad w-subset of H minus D by upward closure of infeasibility. The converse is immediate. If |D|<=w, the entire negative condition is exactly F(V union D), by downward closure and by testing D itself (including D empty). Thus for a repair budget k<=w and |H|>=w+k, enumerate positive bad w-subsets once, find hitting sets of cardinality at most k, and query only the negative residuals of these candidates. If no candidate passes, no repair of that budget exists; if one passes, the mixed assignment is a width-w SAT witness. Use smaller maximal subsets or the full hypergraph when these cardinality hypotheses fail.

In particular the minimum transversal size is a lower bound for the number of sign flips from the all-positive completion, but it may not be achievable because the negative side forbids some transversals. This turns the previous rank-three failed witnesses into exact, discriminating repair problems instead of mistaking a failed witness for UNSAT of the entire width-three system. The lemma reuses R379/R380 monotonicity and elementary hypergraph logic; no novelty or foundation promotion claimed.

## 3. Exact repair experiment

Both all-positive rank-three failures from R380 are repaired. Enumerate all positive triples, then all candidate flip sets of size 1,2,3 (stop after the first successful cardinality, but exhaust that cardinality). Fresh memo for each initial base and for rechecking the first successful witness. Exact BigInt masks.

Base A (R379 Z=[0,18,19,31]): U=20281102c8622219088ffc034 V=1dd34cfc328010a4f30003fca, h=24. 2024 positive triples, 16 bad, positive scan 762072 successor capacity checks including opposite-base query. Bad masks:
200000000000000002000001,200000000000002000000001,8800000000001,40800000000001,80800000000001,800000008000000000001,200000000008000000000001,800000040000000000001,200000000040000000000001,200000000080000000000001,200000000000800002000000,200000000000802000000000,200000000008800000000000,800000040800000000000,200000000040800000000000,200000000080800000000000.
Size 1: 0 hitting sets. Size 2: 1 hitting set, 0 negative feasible (19365 checks). Size 3: 25 hitting sets, 2 negative feasible (184316 checks), masks 200000000040000000000001 and 200800000000000000000001. Hence minimum flip size exactly 3. First selected witness flips 0->1, 31->19, 49->48. Fresh memo recheck: all C(21,3)=1330 positive triples and one negative triple pass, 525933 checks.

Base B (R379 Z=[0,18,26,41]): U=20201102c862a219088ffc034 V=1dd34cfc32801024f30003fca, h=25. 2300 positive triples, 12 bad, positive scan 1853135 checks including opposite-base query. Bad masks:
40800000000001,4000000000800000000001,8000000000800000000001,800000040000000000001,200000000040000000000001,4800000000000000000001,8800000000000000000001,204000000000000000000001,208000000000000000000001,200000000040800000000000,204000000000800000000000,208000000000800000000000.
Size 1: 0 hitting sets. Size 2: 2 hitting sets, both negative feasible (9332 checks), masks 800000000001 and 200000000000000000000001. Hence minimum flip size exactly 2. First selected witness flips 0->1, 28->18. Fresh memo recheck: all C(23,3)=1771 positive triples and one negative pair pass, 1577856 checks.

Both selected completions therefore have obstruction width at least 4. No assertion of full F5 feasibility or geometric realizability. A also exhibits strict separation of transversal lower bound 2 from minimum signed repair 3.

## 4. Transport to the anchor family

Reconstructed all 319 oriented R376 gaps and R379/R380 alignment from the exact frozen files again. For the three original R379 witness bases, width-three feasibility is now certified (middle base by R380, the other two by the repaired assignments above). By R379/R380 monotone witness transport under sign release, their inclusion cover rules out width-three refutations of the corresponding aligned intersections. Counts in order middle, A, B: gross 228,10,46; new 228,10,15; union 253, original anchor-covered rows 3, remaining 63. This improves the lower bound on width-three barriers from 228 to 253 of 316 additional routes, about 80.06%. The 63 remaining routes have only width-two barriers certified so far. No additional geometric exclusions from this experiment; all 319 gaps were already geometrically closed in R376. No inference about other anchors, alignments, higher widths or independent holdout.

## 5. Reproduction — executed mixed repair body

Use the first JS fence of a (R354) up to but excluding " const col=" as base. Invoke new Function(base+body)(). The body below is the executed body:

```js
{
const all=(1n<<98n)-1n, B=[["20281102c8622219088ffc034","1dd34cfc328010a4f30003fca"],["20201102c862a219088ffc034","1dd34cfc32801024f30003fca"]];const hx=x=>x.toString(16), out=[];
function comb(a,k,fn,i=0,m=0n){if(!k){fn(m);return}for(let j=i;j<=a.length-k;j++)comb(a,k-1,fn,j+1,m|a[j])}
for(let [us,vs] of B){memo=Array.from({length:6},()=>new Map());let start=checks,u=BigInt("0x"+us),v=BigInt("0x"+vs),H=germs.filter(g=>g[2]&(all^u^v)).map(g=>g[2]),bad=[],n=0;
if(!can(v,5))throw Error("opposite base");
comb(H,3,m=>{n++;if(!can(u|m,5))bad.push(m)});
let posChecks=checks-start,res=[],winner=null;for(let k=1;k<=3;k++){let hits=0,passed=0,examples=[],s=checks;comb(H,k,m=>{if(!bad.every(b=>b&m))return;hits++;if(can(v|m,5)){passed++;if(!winner)winner=m;examples.push(hx(m))}});res.push({k,hits,passed,checks:checks-s,examples:examples.slice(0,10)});if(winner)break}
let verify=null;if(winner){memo=Array.from({length:6},()=>new Map());let s=checks,positive=H.filter(b=>!(b&winner)),negative=H.filter(b=>b&winner),p=0,q=0;comb(positive,Math.min(3,positive.length),m=>{p++;if(!can(u|m,5))throw Error("positive recheck")});comb(negative,Math.min(3,negative.length),m=>{q++;if(!can(v|m,5))throw Error("negative recheck")});verify={flip:hx(winner),germs:germs.filter(g=>g[2]&winner).map(g=>g.slice(0,2)),p,q,checks:checks-s}}
out.push({u:us,v:vs,h:H.length,n,bad:bad.map(hx),posChecks,res,verify})}return out;
}
}return run(P,E,N,0,0,0);
```

Coverage recomputation: with a,b,c,d exact text, executed following harness; the repair lemma does not require rerunning geometry to transfer the validated witness, but this independently checks the finite inclusion counts against the frozen rows.

```js
const fence=s=>s.match(/\x60\x60\x60js\n([\s\S]*?)\x60\x60\x60/)[1];
let code=fence(d).replace("let k=9;k<51;k++","let k=19;k<51;k++").replace("sets.push([0,8,k,l])","sets.push([0,18,k,l])");
code=code.split("const hard=rs.filter")[0]+'return rs.filter(r=>r.open).flatMap(r=>r.gaps.map((g,i)=>({z:r.z,i,u:g.pos.toString(16)})));';
const rows=new Function("a","b","c",code)(a,b,c);
const base=fence(a).split(" const col=")[0];
const body=`
{const all=(1n<<98n)-1n,pc=x=>{let n=0;while(x){x&=x-1n;n++}return n};
const u0=0x202c1102c866a219088ffc034n,v0=0x1dd34cfc328010a4f30003fcan;
const R=secondStart.map(r=>{let a=BigInt("0x"+r.u),h=germs.reduce((s,[x,y,b])=>r.z.includes(x)?s|b:s,0n),b=all^h^a;let flip=pc(u0&a)+pc(v0&b)<pc(u0&b)+pc(v0&a);if(flip)[a,b]=[b,a];return {...r,u:u0&a,v:v0&b,flip}});
const B=[["202c0102c866a208088ffc034","1dd34cfc32801024f30003fca"],["20281102c8622219088ffc034","1dd34cfc328010a4f30003fca"],["20201102c862a219088ffc034","1dd34cfc32801024f30003fca"]].map(([u,v])=>[BigInt("0x"+u),BigInt("0x"+v)]);
const sub=(r,u,v)=>(r.u&u)===r.u&&(r.v&v)===r.v;
const covered=new Set(),out=[];let orig=0;
for(let r of R)if(r.u===u0&&r.v===v0)orig++;
for(let [u,v] of B){let hits=0,before=covered.size;R.forEach((r,i)=>{if(r.u===u0&&r.v===v0)return;if(sub(r,u,v)){hits++;covered.add(i)}});out.push({hits,new:covered.size-before})}
return {rows:R.length,orig,out,covered:covered.size,remaining:R.length-orig-covered.size};}}return run(P,E,N,0,input,0);`;
return new Function("input",base+body)(rows);
```

Next: prefix [0,24]. Fixed-anchor width-two growth remains closed; width-three barrier coverage 253/316. Try signed-transversal repair on the remaining three R380 bases and consider independently seeded clusters. A failed repair up to bounded budget is not UNSAT; distinguish exact signed minimum from global width-three feasibility. Activity association and independent mathematical review remain pending.
