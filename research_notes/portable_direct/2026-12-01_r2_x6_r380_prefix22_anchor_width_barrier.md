# X6 R380 — prefix [0,22], exhaustive fixed-anchor width-two barrier and a width-three witness

2026-12-01. Informed independent TASK_RESEARCH, author proof and exact computation, NOT_REVIEWED. Static auxiliary observer algebra, not native dynamics or a typed BRC execution. P000 unchanged. BRC considered; reuse existing joint-residual recurrence with full observer identities. Global canonical main snapshot 6ec6265658516b0a89a88a6b1ff4bd247c60a967; entry blobs 25ae05640c7920104820dba91a1df5e9fafca25e and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613 matched immutable snapshot. Global P000 V4 canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc matched startup; Source P000 V5 bcc2590d3168a28f72e8b9f0f9b1f76faadcd488, ACTIVE worldview human/machine, joint observer, Heartbeat, residual fidelity, role, portable and continuation/method rules read. No scientific repin. Native X6 read r2-20261201-1106-x6-read SUCCEEDED at 2026-12-01T03:06:46.742124Z, Source 4ebb4c1ee9be64f968c79e7aeb0dae4552ddc57d, NO_CANONICAL_PUBLICATION_DIRECTORY; native owner projection not evaluated, execution_authorized=false. Transport identity authenticated but lane Researcher-ID and Activity unconfirmed. No new identity or shared task mutation.

Parent: cab0d63fc9cc82af7999c180790cd7c512f50f63:research_notes/portable_direct/2026-12-01_r2_x6_r379_prefix21_common_base_sat_witness.md (blob e55c878d2acbd358a98673d33cb594cfc1aa72f3). Frozen inputs (UTF-8 a,b,c,d):
- a=134ba0c52f817fddfbd9afd1a0129513e1999688:research_notes/portable_direct/2026-11-30_r2_x6_r354_first11_closure_cross_parent_witness.md (74919f1ff542f7d56ecb2f55025909937bd2506f)
- b=f9ef48c530bd2655a0df5a63affd0fdec2167977:research_notes/portable_direct/2026-11-30_r2_x6_r362_prefix02_exact_event_sweep.md (defe86f57fbb7bd577f8c929ee70bd03547b005c)
- c=dcc3f4fdeffa7b876d5870ddf494b37a902990fe:research_notes/portable_direct/2026-11-30_r2_x6_r365_prefix05_cross_pencil_endpoint_certificates.md (06d85e3cbc2d264cab8beed928498968b5db5b06)
- d=9b1aed88a5ee8ba8c3b11b90bc9984d9b9b2513b:research_notes/portable_direct/2026-11-30_r2_x6_r368_prefix08_chamber_local_selective_refinement.md (d66377939827670c70fb4375e90ac7f745b035e8).
All four blob hashes verified. Same 98 directed germs, 47 joint labels, 1028 rays, 2225 partitions.

## 1. Exact classification

378 four-sets [0,22,k,l], 23<=k<l<=50. 3 collinear geometry exclusions and 375 admissible pencils all closed by initial forced residual rejection. cap=15546 rec=1626 open=0 chambers=17172 distinct=16881 checks=532318 calls=1620 hits=1436 cross=1365 comp=150203 added=177. No hard pencil, fallback or surviving sample. Executed first JS fence of d with a,b,c, replacing "let k=9;k<51;k++" by "let k=23;k<51;k++" and "sets.push([0,8,k,l])" by "sets.push([0,22,k,l])". Cumulative admissible closed=15604=15229+375; geometry exclusions 22323 already globally counted; remaining 211973 of 249900. Mother 1<=K6<=2 unchanged.

## 2. Fixed-anchor maximal coverage and witness obstruction width

Let G be the full germ universe, F=F5 downward closed, B=(U,V) disjoint, T=(T+,T-) a complete partition extending B. Define r(B,T) as the minimum |J| over sides s and J subset T_s minus B_s for which F(B_s union J) is false, with infinity for empty minimum. Include J empty. Then T satisfies the complete width-w relaxation iff w<r(B,T). Equivalently r is the minimum |C minus B_s| over all inclusion-minimal infeasible supports C subset T_s, both sides. Proof: each failed residual contains a minimal infeasible support by finiteness; conversely adjoining C minus B_s forces failure by upward closure of infeasibility. For any restriction B' of B, r(B',T)>=r(B,T), because every difference C minus B'_s contains C minus B_s. In fact for t fixed literals released, finite r(B,T)<=r(B',T)<=r(B,T)+t (use a minimizing C and count newly released elements). Infinity stays infinity. This quantitative strengthening of R379 transports exact width lower bounds and bounds how much release can improve a given witness. It does not imply that all possible completions have the same rank.

For an anchor A and aligned family of bases B_i, define I_i=A intersection B_i componentwise. If I_i has any width-w SAT witness, every cluster containing A and B_i also has a width-w SAT witness, since its intersection restricts I_i. Thus if every additional I_i is covered by SAT witness transport, *all* clusters growing that anchor via those rows are ruled out for this proof class. No need to examine their exponentially many subsets. Conversely the original proof remains valid for already covered bases containing A. This is a barrier for a specified anchor/alignments/width, not an assertion about true F5 feasibility, geometric realizability, other anchors or higher-width proofs.

## 3. Exact experiment

Reconstruct R376's 319 oriented gaps and R379 anchor alignment exactly. Existing three certified SAT bases cover 253 distinct additional rows; three training rows contain the anchor. Choose the uncovered intersections by decreasing fixed-sign count and stable original row index; verify all-positive maximal pair additions plus the opposite base, with fresh memo for each candidate. If all-positive fails, the code would test all-negative; no such failure occurred for the three selected candidates. Each new certified base transports to every componentwise sub-base.

New bases (hex U,V) and zero-based row id, source Z and gap index, alignment flip, unknown h, queries, checks, additional rows:
- 2; [0,18,19,25], gap 0, false; U=202c0102c866a208088ffc034 V=1cd34cfc328010a4f30001fca; h=26; 326 queries, 198332 checks, +8.
- 268; [0,18,35,41], gap 3, true; U=2c1100c866a219088ffc034 V=1dd34cfc30001024f30003fca; h=26; 326 queries, 117978 checks, +53.
- 205; [0,18,30,34], gap 0, true; U=200c1102c0662219088ffc034 V=1cc34cfc328010a4f30000fca; h=28; 379 queries, 253588 checks, +2.

All three new witnesses pass. Total new queries=1031, successor checks=569898. 316/316 additional rows covered by six SAT witnesses (three previous verified in R379, three newly computed). No additional aligned row remains for width-two growth of the fixed R378 anchor. This is complete scope-specific search pruning, not additional geometric exclusion; all gaps already geometrically closed by R376. Adaptive experiment, not a holdout.

## 4. Higher-width discrimination

For the three R379 SAT bases, test all-positive width-three witness with fresh memo, maximal triple additions and opposite base. Early stop at first failure, or exhaustive if successful. Exact results:
- U=20281102c8622219088ffc034 V=1dd34cfc328010a4f30003fca: first failed addition mask 200000000000000002000001, 44 queries, 56650 checks. Since R379 proved width two for this T, its obstruction rank is exactly 3.
- U=202c0102c866a208088ffc034 V=1dd34cfc32801024f30003fca: all C(25,3)=2300 triples and opposite base pass; 2301 queries, 2598730 checks. r>=4. By R379's exact inclusion coverage this witness rules out width-three refutation on its 228 aligned additional intersections and every larger aligned cluster containing any one of them.
- U=20201102c862a219088ffc034 V=1dd34cfc32801024f30003fca: first failed addition mask 40800000000001, 175 queries, 132083 checks. Rank exactly 3 for this T.

The two failed all-positive tests do not settle width-three satisfiability for other T. The successful middle witness establishes a strict lower bound on necessary refutation width for those routes; not evidence of full residual feasibility.

## 5. Reproduction

The following is the executed body with a,b,c,d as arguments; first attempted harness had a duplicate local name, corrected by enclosing the new locals in a block before successful execution. Exact BigInt masks and original can(s,5). R379 witness bases and alignment retained without modifying the observer bank. Classification separately reproduced as in section 1.

```js
const fence=s=>s.match(/\x60\x60\x60js\n([\s\S]*?)\x60\x60\x60/)[1];
let code=fence(d).replace("let k=9;k<51;k++","let k=19;k<51;k++").replace("sets.push([0,8,k,l])","sets.push([0,18,k,l])");
code=code.split("const hard=rs.filter")[0]+'return rs.filter(r=>r.open).flatMap(r=>r.gaps.map((g,i)=>({z:r.z,i,u:g.pos.toString(16)})));';
const rows=new Function("a","b","c",code)(a,b,c);
const base=fence(a).split(" const col=")[0];
const body=`
{
const all=(1n<<98n)-1n,pc=x=>{let n=0;while(x){x&=x-1n;n++}return n};
const u0=0x202c1102c866a219088ffc034n,v0=0x1dd34cfc328010a4f30003fcan;
const R=secondStart.map(r=>{let a=BigInt("0x"+r.u),h=germs.reduce((s,[x,y,b])=>r.z.includes(x)?s|b:s,0n),b=all^h^a;let flip=pc(u0&a)+pc(v0&b)<pc(u0&b)+pc(v0&a);if(flip)[a,b]=[b,a];return {...r,u:u0&a,v:v0&b,flip}});
const B=[["20281102c8622219088ffc034","1dd34cfc328010a4f30003fca"],["202c0102c866a208088ffc034","1dd34cfc32801024f30003fca"],["20201102c862a219088ffc034","1dd34cfc32801024f30003fca"]].map(([u,v])=>[BigInt("0x"+u),BigInt("0x"+v)]);
const sub=(r,u,v)=>(r.u&u)===r.u&&(r.v&v)===r.v;
const bits=h=>germs.filter(g=>g[2]&h).map(g=>g[2]);
let queries=0;
function witness(u,v,w){let a=bits(all^u^v),k=Math.min(w,a.length);queries++;if(!can(v,5))return {ok:false,failed:v.toString(16)};function walk(i,left,mask){if(!left){queries++;return can(u|mask,5)?null:mask.toString(16)}for(let j=i;j<=a.length-left;j++){let q=walk(j+1,left-1,mask|a[j]);if(q!==null)return q;}return null}let q=walk(0,k,0n);return {ok:q===null,failed:q}}
let covered=new Set(), orig=0; R.forEach((r,i)=>{if(r.u===u0&&r.v===v0)orig++;else if(B.some(([u,v])=>sub(r,u,v)))covered.add(i)});
const initial=covered.size;
let widen=[];for(let [u,v] of B){memo=Array.from({length:6},()=>new Map());let sc=checks,q0=queries;let a=witness(u,v,3);widen.push({...a,u:u.toString(16),v:v.toString(16),checks:checks-sc,probes:queries-q0});}
let out=[],seen=new Set(), candidates=R.map((r,i)=>({...r,id:i})).filter(r=>r.u!==u0||r.v!==v0).sort((a,b)=>pc(b.u|b.v)-pc(a.u|a.v)||a.id-b.id);
for(let r of candidates){if(covered.has(r.id))continue;let k=r.u.toString(16)+":"+r.v.toString(16);if(seen.has(k))continue;seen.add(k);if(out.length>=12)break;memo=Array.from({length:6},()=>new Map());let sc=checks,q0=queries;let p=witness(r.u,r.v,2),n=p.ok?null:witness(r.v,r.u,2);let n0=covered.size;if(p.ok||n?.ok)R.forEach((s,i)=>{if(sub(s,r.u,r.v))covered.add(i)});out.push({id:r.id,z:r.z,i:r.i,u:r.u.toString(16),v:r.v.toString(16),flip:r.flip,h:pc(all^r.u^r.v),p,n,checks:checks-sc,queries:queries-q0,new:covered.size-n0});}
return {rows:R.length,orig,initial,widen,out,covered:covered.size,remaining:R.length-orig-covered.size};}}return run(P,E,N,0,input,0);`;
return new Function("input",base+body)(rows);
```

Next prefix [0,23]. Do not repeat fixed R378 anchor width-two growth under R379 alignment: now completely closed as a proof-search route. Explore independently seeded clusters or orientation changes; width three has at least 228 ruled-out routes, and the two rank-three witnesses permit discriminating searches for mixed-sign completions. Activity association and independent mathematical review pending.
