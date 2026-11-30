# X6 R368 — prefix [0,8] closure by chamber-local selective refinement

2026-11-30. Informed independent TASK_RESEARCH; NOT_REVIEWED. Static auxiliary observer model; no new native plane/dynamics claim. P000 unchanged. Global entry snapshot 81790887bbf13042f020b4b606cc3cf975c6e98e, entry blobs 25ae05640c7920104820dba91a1df5e9fafca25e and 108cd58e0458070b5f1a8171d2f66c8c3d0aa613 read from main/immutable snapshot (bootstrap match; manual immutable matches prior verified lease). Global V4 P000 projection verified against canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; Source V5 foundation startup at 82e46598110f3420963acb939e8d1aabd565427c blob e187042f8b16f974c962609b9c69c457e6a84a02 consulted with joint-observer preservation, current role/continuation/portable/method and ACTIVE worldview. BRC considered; reuse exact joint-residual recursion in the inherited static auxiliary observer, not a native BRC run.

Native status returned authenticated transport, not research execution authority. Original X6 read request r2-20261130-2307-x6-read SUCCEEDED at 2026-11-30T15:07:13.507996Z; Source 82e46598110f3420963acb939e8d1aabd565427c, NO_CANONICAL_PUBLICATION_DIRECTORY, native operational/owner projection not evaluated. No verified lane Researcher-ID/claim or Activity association, no shared control mutation. No new identity. Parent R367 2ce59bf3bb8ba1bc9be36a177f9dfe19cdc67205:research_notes/portable_direct/2026-11-30_r2_x6_r367_prefix07_selective_event_execution.md (immutable and main blob 175549a0c84ac60d3b88193014722c2f57d3e632 match). R368 search hits from unrelated lanes/older results, not this prefix.

Frozen inputs, unchanged: a = 134ba0c52f817fddfbd9afd1a0129513e1999688:research_notes/portable_direct/2026-11-30_r2_x6_r354_first11_closure_cross_parent_witness.md (blob 74919f1ff542f7d56ecb2f55025909937bd2506f); b = f9ef48c530bd2655a0df5a63affd0fdec2167977:research_notes/portable_direct/2026-11-30_r2_x6_r362_prefix02_exact_event_sweep.md (defe86f57fbb7bd577f8c929ee70bd03547b005c); c = dcc3f4fdeffa7b876d5870ddf494b37a902990fe:research_notes/portable_direct/2026-11-30_r2_x6_r365_prefix05_cross_pencil_endpoint_certificates.md (06d85e3cbc2d264cab8beed928498968b5db5b06). Same 51 endpoints, 49 edges, 98 germs, 47 joint labels, 1028 rays, 2225 linear bank; no repin.

## 1. Chamber-local selective refinement theorem

Let Z be a noncollinear four-set. In the auxiliary pencil q=U+lambda W, infinity is the singular pair-product W and is not in the nonsingular exact-Z stratum. First partition the real affine parameter line by the finite roots of q(P_n), n outside Z. At these boundary roots a further endpoint is zero, so they are not in exact-Z (earlier high-zero proof applies to nonsingular members). On each open chamber, all germs with starting endpoint outside Z have constant sign. R364 downward monotonicity of the necessary F_5 predicate and R365 forced residual certificate exclude every complete extension of an already rejected chamber, even at omitted germ events. Retain the exact rational bounds and the *oriented* positive mask of each unrejected chamber (not its canonically swapped version).

Choose any subset J of Z; let H be the additional directed germs starting in J, of size h, and keep K = H union all nonzero-start germs. The first nonidentically-zero form of each added germ is A+B lambda. A noncollinear four-point pencil contains nonsingular members; therefore all three lexicographic forms cannot vanish identically, since that would make the whole supporting edge line a component of every pencil member. At the left boundary r of a chamber, the sign just to its right is sign(A+B r) when nonzero and sign(B) otherwise; at -infinity it is sign(-B) for B nonzero and sign(A) otherwise. Normalize finite roots [s:t] with s>0. Register only roots strictly inside unrejected chambers. On each open interval the retained mask is constant. At each retained interior root r, let D be all bits of added germs whose first form vanishes and E the bits whose exact lexicographic fallback is positive. The point mask is (P minus D) union E, and right mask is P xor D. A nonsingular exact-Z member cannot have an identically zero edge restriction, so the fallback is nonzero whenever necessary. If the root is singular, omit that point (prior separate singular class); singular members in an open interval do not affect its uniform rejecting mask on valid members. No need to add singular roots solely to partition intervals. No boundary singleton is lost: external endpoint boundaries are out of stratum, infinity singular, and omitted interior events do not change the retained mask. Never infer feasibility of a full root from a surviving restriction.

For m unrejected disjoint open chambers, let e be the number of added-germ root incidences strictly inside their union (counting coincidences separately). Each added germ supplies at most one finite root, hence e<=h. Let k be the number of distinct retained roots in the union. There are m+k open subintervals and at most k valid singleton tests. Thus at most m+2k <= m+2e <= m+2h retained-mask tests suffice for this refinement of the whole pencil, independent of the number of already rejected chambers. This counts feasibility queries/representatives, not total computation: per-chamber initialization/root filtering may cost O(mh), sorting and bit-length arithmetic and recurrence are additional. In the implementation forms are constructed once per pencil; the interval filter is run for each unrejected chamber. This is a scope-typed rejecting cover, not a lossless quotient or a new native model. Fallback to full R362 on any still unresolved pencil.

## 2. Actual exact computation, prefix [0,8]

Enumerated all C(42,2)=861 sets [0,8,k,l], 9<=k<l<=50. 52 collinear skips, 809 admissible; no overlap with previous prefixes or pilot. R365 endpoint-only stage FIFO256 across 48-set batches: cap=34464, rec=1976, open=45, chambers=36485, distinct=35866, successor checks=1187484, calls=3742, hits=1703, cross=1616, comp=343632, added=237. 792 pencils entirely closed. All 17 hard pencils contain endpoint 18, with 12 outgoing germs. Chamber-local J={18} refinement closed all 17 without full fallback.

| Z | unrejected chambers | local arcs | local points | local successor checks |
|---|---:|---:|---:|---:|
|0,8,9,18|4|7|3|15622|
|0,8,18,19|1|1|0|47|
|0,8,18,22|1|1|0|47|
|0,8,18,25|6|14|8|4826|
|0,8,18,27|8|10|2|17847|
|0,8,18,29|1|6|5|21506|
|0,8,18,32|1|2|1|9709|
|0,8,18,33|1|1|0|0|
|0,8,18,34|4|4|0|9767|
|0,8,18,37|1|1|0|0|
|0,8,18,40|2|3|1|6863|
|0,8,18,41|2|2|0|0|
|0,8,18,44|3|3|0|4992|
|0,8,18,46|3|5|2|4497|
|0,8,18,47|3|4|1|4450|
|0,8,18,48|1|1|0|0|
|0,8,18,49|3|4|1|0|
|Total|45|69|24|100173|

Local event incidences=24, all distinct within their respective chambers; zero singular event points, zero unresolved, 24 repeated canonical masks (within-pencil), 209 recurrence misses. Local check count 93 (45+2*24), 69 distinct masks. Author comparator on the same 17 pencils: R367 whole-pencil selective sweep samples=1942, valid arcs=971, valid points=196, direct=840, recursive=327, survive=0, checks=445553, calls=894, germ events=1584. R362 whole-pencil full sweep samples=2082, valid arcs=1041, valid points=266, direct=963, recursive=344, survive=0, checks=571812, calls=977, germ events=1666. No remaining pencil, no full comparator survivors. These partitions differ, so cell counts need not agree. Actual mathematical production path: 1187484+100173=1287657 successor checks, separately compared to 1187484+445553=1633037 for initial plus whole selective, and 1187484+571812=1759296 for initial plus full. Local refinement's 93 vs 1167 vs 1307 valid representatives and 100173 vs 445553 vs 571812 successor checks quantify scoped operation savings; not wall-clock or total bit complexity. Comparators are author checks, not independent review.

Cumulative four-zero admissible pencils closed=7771=6962+809; geometry exclusions=22323, remaining admissible=219806 of 227577. Mother 1<=K6<=2 unchanged. Next prefix [0,9]. Preserve R366 [0,6,18,40] as counterexample to universal single-endpoint sufficiency. Explore structural proof for endpoint 18: can one choose J from residual obstructions, or prove that hard endpoint-only chambers necessarily contain a high-degree zero start? Current observations are restricted to tested prefixes. A new stronger goal is to prove a common obstruction across zero sets without full pencil enumeration. Activity association and independent review pending.

## 3. Exact reproducible executed code

Load a,b,c as UTF-8 strings at the three immutable pins above. Execute the following function body with parameters a,b,c (new Function("a","b","c",body)(a,b,c)); all arithmetic in inherited carrier and pencil tests is exact BigInt. The result object is summarized above.
```js
const fence=s=>s.match(/\x60\x60\x60js\n([\s\S]*?)\x60\x60\x60/)[1],base=fence(a).split(" const col=")[0],body0=fence(b),ch0=fence(c).split("const ch=\x60")[1].split("\x60;\nconst make")[0];
const make=b=>new Function("sets","store",base+"\nconst results=[];for(const first of secondStart){let c0=checks,m0=calls;const r=(()=>{"+b.trimEnd().slice(0,-1)+"})();if(!r.skip){r.checks-=c0;r.calls-=m0;}results.push(r)}return results;}\nreturn run(P,E,N,0,sets,0);");
const ch=ch0.replace("function test(){","const gaps=[]; let left=null; function test(right){").replace('else open++;}', 'else {open++;gaps.push({left,right,pos});}}').replace('test();for(const r of sorted){pos^=r.bits;test()}','for(const r of sorted){test(r.v);pos^=r.bits;left=r.v;}test(null);').replace('return {z,cap,rec,open,','return {z,gaps,cap,rec,open,');
const localBody = [
"const {z,gaps}=first;const [i,j,k,l]=z,U=prod(L[i][j],L[k][l]),W=prod(L[i][k],L[j][l]);",
"const uv=h=>[dot(U,h),dot(W,h)], cmp=(a,b)=>sg(a[1]*b[0]-b[1]*a[0]);",
"const fixed=germs.reduce((s,[a,b,bit])=>!z.includes(a)?s|bit:s,0n), extraG=germs.filter(([a])=>a===18&&z.includes(a)), extra=extraG.reduce((s,g)=>s|g[2],0n),full=fixed|extra;",
"const forms=extraG.map(([a,b,bit,h])=>{let fs=[M[a],h,M[b]].map(uv),idx=fs.findIndex(v=>v.some(Boolean));assert(idx>=0,'zero germ');return {bit,fs,idx}});",
"let arcs=0,points=0,singular=0,events=0,unresolved=0,duplicates=0,seen=new Map();",
"function check(pos,kind){if(kind==='arc')arcs++;else points++;let [u,v]=canon(pos,full^pos),k=key(u,v),f=seen.get(k);if(f===undefined){f=!(can(u,5)&&can(v,5));seen.set(k,f)}else duplicates++;if(!f)unresolved++;}",
"for(const gap of gaps){let pos=gap.pos, roots=new Map();for(const {bit,fs,idx} of forms){let [A,B]=fs[idx], sgn=gap.left?sg(A*gap.left[0]+B*gap.left[1])||sg(B):sg(B?-B:A);assert(sgn,'initial sign');if(sgn>0)pos|=bit;if(!B)continue;let v=norm([B,-A]);if((gap.left&&cmp(v,gap.left)<=0)||(gap.right&&cmp(v,gap.right)>=0))continue;let key=v.join(),r=roots.get(key);if(!r){r={v,bits:0n,plus:0n};roots.set(key,r)}r.bits|=bit;events++;let p=0;for(let n=idx+1;n<3&&!p;n++)p=sg(v[0]*fs[n][0]+v[1]*fs[n][1]);if(p>0)r.plus|=bit;}",
"check(pos,'arc');for(const r of [...roots.values()].sort((a,b)=>cmp(a.v,b.v))){let q=U.map((x,k)=>r.v[0]*x+r.v[1]*W[k]),[a,b,c,d,e,f]=q;if(4n*a*b*c+d*e*f-a*f*f-b*e*e-c*d*d===0n)singular++;else check((pos&~r.bits)|r.plus,'point');pos^=r.bits;check(pos,'arc')}}",
"return {z,arcs,points,singular,events,unresolved,duplicates,checks,calls};}"
].join("\n");
const go=make(ch),local=make(localBody),orig=make(body0),sel=make(body0.replace("const full=(1n<<BigInt(germs.length))-1n;","const full=germs.reduce((s,[a,b,bit])=>!z.includes(a)||a===18?s|bit:s,0n);").replace("for(const [a,b,bit,h] of germs){","for(const [a,b,bit,h] of germs){if(!(bit&full))continue;"));
const sets=[];for(let k=9;k<51;k++)for(let l=k+1;l<51;l++)sets.push([0,8,k,l]);
const agg=(rs,fields)=>Object.fromEntries(fields.map(k=>[k,rs.reduce((s,r)=>s+(r[k]??0),0)]));
let rs=[],store=[];for(let i=0;i<sets.length;i+=48)rs.push(...go(sets.slice(i,i+48),store));
const hard=rs.filter(r=>r.open),anchor=hard.filter(r=>r.z.includes(18)),loc=local(anchor,null),remain=[...hard.filter(r=>!r.z.includes(18)).map(r=>r.z),...loc.filter(r=>r.unresolved).map(r=>r.z)],f=orig(remain,null),s=sel(anchor.map(r=>r.z),null),control=orig(hard.map(r=>r.z),null);
const ff=["samples","validArcs","validPoints","direct","recursive","survive","checks","calls","events"],fields=["cap","rec","open","chambers","distinct","checks","calls","hits","cross","comp","added"];
return {sets:sets.length,skip:rs.filter(r=>r.skip).length,closed:rs.filter(r=>!r.skip&&!r.open).length,initial:agg(rs,fields),hard:hard.map(r=>({z:r.z,open:r.open})),local:loc,localTotal:agg(loc,["arcs","points","singular","events","unresolved","duplicates","checks","calls"]),selective:agg(s,ff),remain,final:agg(f,ff),control:agg(control,ff),survivors:f.flatMap(r=>r.survivors??[]),controlSurvivors:control.flatMap(r=>r.survivors??[])};
```
