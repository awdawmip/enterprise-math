# X6 R379 — prefix [0,21], one-sided width-two witnesses and common-base pruning

2026-12-01. Independent informed TASK_RESEARCH, author proof/exact computations, NOT_REVIEWED. Static auxiliary observer algebra, no native dynamics or BRC execution claim; P000 unchanged. Global main bootstrap/manual fetched, blobs 25ae05640c7920104820dba91a1df5e9fafca25e and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613 matched immutable b1cbf7e3a7a022848472772b90c1cc1867569a9e. P000 V4 projection verified canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; Source V5, ACTIVE worldview human/machine, joint observer, Heartbeat, residual fidelity and portable/continuation/method rules read. Native X6 lookup request r2-20261201-1014-x6-read SUCCEEDED at 2026-12-01T02:14:52.353204Z, Source fa22d19299f91d5fe1adb83f1d484004cb2e0540, NO_CANONICAL_PUBLICATION_DIRECTORY, execution_authorized=false, native owner projection not evaluated. Identity-only status authenticated transport, not research authority. Actual lane Researcher-ID and Activity unconfirmed; no substitute identity, no shared control mutation.

Parent R378 c3baf098dc050152b4d2b8338af917093ffe7d48:research_notes/portable_direct/2026-12-01_r2_x6_r378_prefix20_cross_pencil_common_core.md (main blob 48dc5ef830e5764afeee451fd2a263c8e41931d9). Frozen inputs read and unchanged:
- a=134ba0c52f817fddfbd9afd1a0129513e1999688:research_notes/portable_direct/2026-11-30_r2_x6_r354_first11_closure_cross_parent_witness.md (74919f1ff542f7d56ecb2f55025909937bd2506f)
- b=f9ef48c530bd2655a0df5a63affd0fdec2167977:research_notes/portable_direct/2026-11-30_r2_x6_r362_prefix02_exact_event_sweep.md (defe86f57fbb7bd577f8c929ee70bd03547b005c)
- c=dcc3f4fdeffa7b876d5870ddf494b37a902990fe:research_notes/portable_direct/2026-11-30_r2_x6_r365_prefix05_cross_pencil_endpoint_certificates.md (06d85e3cbc2d264cab8beed928498968b5db5b06)
- d=9b1aed88a5ee8ba8c3b11b90bc9984d9b9b2513b:research_notes/portable_direct/2026-11-30_r2_x6_r368_prefix08_chamber_local_selective_refinement.md (d66377939827670c70fb4375e90ac7f745b035e8).
Same 98 directed germs, 47 joint labels, 1028 rays, 2225 partitions. Reuse original exact BigInt static auxiliary recurrence.

## Classification

406 four-sets [0,21,k,l], 22<=k<l<=50; 12 geometry exclusions, 394 admissible all closed by initial forced-residual rejection. cap=16232 rec=1462 open=0 chambers=17694 distinct=17423 checks=725590 calls=2167 hits=1224 cross=1177 comp=174459 added=202. No hard pencils or further scans. Cumulative admissible closure=15229=14835+394; geometry exclusions 22323 already globally counted; remaining 212348 of 249900 four-sets. Mother 1<=K6<=2 unchanged. Reproduce using first JS fence of d with parameters a,b,c; replace "let k=9;k<51;k++" with "let k=22;k<51;k++" and "sets.push([0,8,k,l])" with "sets.push([0,21,k,l])".

## One-sided width-w witness and transport

For fixed full germ set G, downward-closed F=F5 and disjoint fixed base (U,V), H=G minus (U union V), the complete width-w relaxation L_w(U,V) forbids all same-side additions J subset H, |J|<=w, with F(U union J) or F(V union J) false. Include empty clause for failed base. The all-positive completion is a SAT witness of this relaxation iff F(V) and all F(U union J) for |J|<=w are true. By downward closure it suffices to check only J of size min(w,|H|); if H empty this checks the base. Thus for h>=2 at width two the explicit witness uses at most 1+C(h,2) calls (plus an optional redundant base query). No enumeration of negative additions or implication closure is needed to validate this particular witness.

More generally let T=(T+,T-) partition G and extend base B. T is a SAT witness exactly when, on each side s, every subset of T_s minus B_s of size min(w,|T_s minus B_s|) can be added to B_s with F true. If B' is any restriction of B, the same T certifies L_w(B'): split a candidate addition into elements already fixed in B and elements newly added to B, the latter at most w; its residual is contained in the corresponding known feasible residual for B. Downward closure gives F true. This is a constructive SAT witness transport, refining R378 width monotonicity: one verified witness covers all sub-bases, without rerunning an oracle or choosing new assignments. This is only feasibility of the width-w relaxation, not feasibility of complete F5 residuals or realizability by a quadratic. Every original full germ and observer identity is retained.

## Exact experiment on R376's 319 hard gaps

Reconstructed the 319 oriented initial gaps of prefix [0,18] from frozen d; align each to the R378 anchor U0=202c1102c866a219088ffc034, V0=1dd34cfc328010a4f30003fca, choosing the direction maximizing matching fixed signs, ties unflipped. Consider intersection with this anchor. Exactly three original gaps contain anchor (the R378 training cases). First test the existing five-clause proof on 16 nearest additional gap intersections ordered by intersection loss (stable original order). All 16 lost its first clause, so no growth by this fixed proof. This does not establish width-two SAT. The 16 tested sets/gap indices, with original orientation flip flag and fixed-sign loss, are:
[[0,18,19,31],0,false,3],[[0,18,25,41],2,true,4],[[0,18,25,41],3,true,4],[[0,18,26,41],0,false,4],[[0,18,31,32],0,false,4],[[0,18,19,25],0,false,5],[[0,18,35,41],3,true,5],[[0,18,25,33],0,false,6],[[0,18,25,41],1,true,6],[[0,18,33,41],1,false,6],[[0,18,33,41],2,false,6],[[0,18,41,49],2,true,6],[[0,18,30,34],0,true,7],[[0,18,31,35],0,false,7],[[0,18,31,41],0,false,7],[[0,18,35,41],2,true,7].
First clause check counts respectively 421,7860,7860,3035,368,7860,2965,7860,7860,7860,7860,7860,335,2921,2921,2921. Anchor five failures replayed separately with checks 11710,19568,7602,42297,7755.

For the first three distinct nearest intersections, fresh entailed-pruned width-two search produced SAT:
[Z,gap,flip,U,V,h,queries,skipped,learned,checks]
[[0,18,19,31],0,false,"20281102c8622219088ffc034","1dd34cfc328010a4f30003fca",24,495,105,71,620205]
[[0,18,25,41],2,true,"202c0102c866a208088ffc034","1dd34cfc32801024f30003fca",25,650,0,67,944629]
[[0,18,26,41],0,false,"20201102c862a219088ffc034","1dd34cfc32801024f30003fca",25,650,0,74,852204]
All three extracted assignments happened to put all unknown germs on the positive side. The exact full positive masks are 222cb303cd7fef5b0cfffc035, 222cb303cd7fefdb0cfffc035, 222cb303cd7fefdb0cfffc035 respectively; negatives are the fixed V masks. Explicit replay tested base, unit and same-side pair queries; all passed. Then a separate fresh execution used only maximal-size additions and checked both bases (one optional redundant query per witness). Its observed counts:
[h,probes,successor checks,recursion calls,covered intersections,new coverage]
[24,278,43731,1040,10,10]
[25,302,215787,1484,228,228]
[25,302,110710,1125,46,15].
The three witnesses cover 253 distinct gap rows of 319 under the specified alignment, by exact bit inclusion of their intersections in a certified SAT base. This means no common width-two refutation with the fixed R378 anchor for those 253 aligned additional gap rows, or any larger aligned cluster containing one of them. Three existing rows remain covered by the anchor proof, 63 other rows unresolved by these witnesses. These are search-space exclusions for the common-base method, not new mathematical exclusions of quadratic pencils; R376 already geometrically excluded these gaps. No assertion about alternate alignments or higher widths. Adaptive choice of nearest candidates, not an independent holdout. The witness verification required 370228 successor checks, as against 2417038 discovery checks (different jobs; not total runtime).

## Reproduction of actual witness verification and coverage

Let fence extract first JS code fence. Run the following JS with parameters a,b,c,d loaded from frozen pins. This is the final executed verification body, separate from discovery. All probes are exact integer masks and original can(s,5). The R377 implication pruning rule was used in discovery; witness validation does not depend on that search or its closure algorithm.

```js
const fence=s=>s.match(/\x60\x60\x60js\n([\s\S]*?)\x60\x60\x60/)[1];
let code=fence(d).replace("let k=9;k<51;k++","let k=19;k<51;k++").replace("sets.push([0,8,k,l])","sets.push([0,18,k,l])");
code=code.split("const hard=rs.filter")[0]+'return rs.filter(r=>r.open).flatMap(r=>r.gaps.map((g,i)=>({z:r.z,i,u:g.pos.toString(16)})));';
const rows=new Function("a","b","c",code)(a,b,c);
const base=fence(a).split(" const col=")[0];
const body=`
const all=(1n<<98n)-1n,pc=x=>{let n=0;while(x){x&=x-1n;n++}return n};
const u0=0x202c1102c866a219088ffc034n,v0=0x1dd34cfc328010a4f30003fcan;
const R=secondStart.map(r=>{let a=BigInt("0x"+r.u),h=germs.reduce((s,[x,y,b])=>r.z.includes(x)?s|b:s,0n),b=all^h^a;let flip=pc(u0&a)+pc(v0&b)<pc(u0&b)+pc(v0&a);if(flip)[a,b]=[b,a];return {...r,u:u0&a,v:v0&b}});
const B=[["20281102c8622219088ffc034","1dd34cfc328010a4f30003fca"],["202c0102c866a208088ffc034","1dd34cfc32801024f30003fca"],["20201102c862a219088ffc034","1dd34cfc32801024f30003fca"]].map(([u,v])=>[BigInt("0x"+u),BigInt("0x"+v)]);
let union=new Set(),out=[];
for(const [u,v] of B){memo=Array.from({length:6},()=>new Map());let sc=checks,cc=calls,h=all^u^v,bits=germs.filter(g=>g[2]&h).map(g=>g[2]);assert(can(u,5)&&can(v,5),"bases");for(let i=0;i<bits.length;i++)for(let j=i+1;j<bits.length;j++)assert(can(u|bits[i]|bits[j],5),"pair");let n0=union.size,covered=0;R.forEach((r,i)=>{if((u&r.u)===r.u&&(v&r.v)===r.v){covered++;union.add(i)}});out.push({h:bits.length,probes:2+bits.length*(bits.length-1)/2,checks:checks-sc,calls:calls-cc,covered,new:union.size-n0})}
return {out,union:union.size,coveredOriginal:R.filter(r=>r.u===u0&&r.v===v0).length};}return run(P,E,N,0,input,0);`;
return new Function("input",base+body)(rows);
```

Next prefix [0,22]. For anchor growth, examine 63 unclassified additional rows rather than the 253 ruled out; also compare alternative independent seeds/alignments and widths. Preserve actual observation identities and distinguish adaptation from held-out validation. Activity association and independent review remain pending.
