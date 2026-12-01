# P021 — Fine-witness coupling extrema and sharp join-loss gap

2026-12-02 (+0800). Portable independent author research, UNREVIEWED, no formal Task CLAIM, no native experiment or mathematical admission claimed.

Mother: LEGACY_CONTROL_CUTOVER_RS_P021_FOCUSING_DIRECTION. Related task RS-P021-FOCUSING-DIRECTION, publication TP2-B1E5DDBA1F327733882C. Researcher EM-ENTERPRISE-9C9163, session MCP-de3e5bafb24f43f4a5e6285e7601676a, Activity RA-629C868A22A736334628BEFA, logical conversation chatgpt-research-onhour-enterprise-math-20260923. Allocation run 76213efa-da38-8328-b1fc-0af10af1ce31, reserve eebe5c3d4bc4aa1d6be556795ff529444c184bc2, start 3224fba1c3befa568772f1469dfbc3a0fe443294. Recovery #7129; exact continuation #7130 SUCCEEDED, FROZEN_RETURN, NO_LIVE_CLAIM, NOT_REVIEWED. Original Result RR-06A45D203EB113C38A55 is not modified. Compound artifact pointer not resolved by control manifest; direct exact predecessor file read succeeded. No outstanding write request or protected formal own execution. No formal claim/run ID.

## Frozen input, provenance and scope
- f1aceb2168650248601765dfba410dc45c3215f6:research_returns/P021_MULTISTEP_DIRECTION_IDENTITY_WITNESS_JOIN_RETURN_20260901.md (blob 9cf1d521218f100edef5496aa6198ab2aad8fb54): common-order DAG iff unique endpoint matching, fine refinement Boolean safety.
- 742d9c9137843b8aa6872134326f1683dbd3ae32:research_returns/P021_IDENTITY_MULTIPLICITY_PROVENANCE_TRANSPORT_RETURN_20260907.md (blob f4f9e8de080090ac3364dc7458552f7242058ff9), PR #1362: sharp class-path binomial count and Boolean-collapse defect, explicitly leaves distinct fine-witness carrier with explicit capacities in §14. Consume both without replay. General coupling and lumpability in PR #83 also consumed; no generic novelty claim.
- P000 preserved; external finite combinatorial model, not evidence of native causal focusing, physical interpretation or actual implementation.
- Carrier: finite layered directed edges with distinct labeled witness IDs, exact source/target token, class rank, unit positive integer weight. Parallel labeled edges allowed. Join iff intermediate tokens equal. Normalize class matching with common order, so all class paths nondecreasing; any i-to-i path stays at i. Count all exact composable labeled witness tuples for that direction, endpoints unrestricted unless explicitly fixed. BRC positive count and weight, max weight 1 for nonempty, retained provenance and exact integer marginals. Do not confuse a class path or matching with the count of fine witness tuples.

## A. Sharp non-saturation gap at arbitrary finite horizon

Let h>=2, a_r>=1 integer diagonal fine edge counts at steps r=1..h. Put P=product a_r, M=max a_r. Assume at least one realizable canonical fine chain. Let C count composable labeled tuples. Then either C=P or 1<=C<=P-P/M. For M=1 only C=1 is possible. For h=1 all a_1 single edges are valid. The gap is sharp over unrestricted labeled multiedge carriers admitting two tokens at a relevant cut.

Proof: if C<P some tuple fails, hence a mismatched pair exists at a cut r. Write a=a_r, b=a_(r+1), and l_t,r_t for incoming and outgoing edge counts at middle token t. Total adjacent pairs ab; valid pairs sum l_t r_t. If r_t has at least two positive entries then max r_t<=b-1, so valid<=a(b-1), loss>=a. If r_t concentrated at one token, mismatch implies its l_t<=a-1, so valid<=b(a-1), loss>=b. Thus at least min(a,b) pairs fail. Every such pair extends independently with all other edge labels into P/(ab) failed tuples. Therefore P-C>=P/max(a,b)>=P/M. Positivity gives lower bound.

For saturation all pairs at every cut must match, since every layer is nonempty; this is equivalent to both adjacent marginals concentrated on the same token at each cut. For sharpness choose a layer with M>=2 and an adjacent interior cut; assign exactly one of its M distinct edges to an unused token there and all other endpoints at every cut to the common token. Precisely P/M tuples fail, others pass. This construction need not be possible under additional fixed incidence/capacity or simple-graph constraints; do not infer it for such native carriers.

## B. Three-step extrema from exact marginal capacities

In one canonical direction, U,V are two intermediate token fibers. Let l_u count incoming prefixes, r_v outgoing suffixes (fixed outer endpoints allowed). Middle labeled edge multiplicities B_uv are nonnegative integers, with row sums s_u, column sums t_v, total D. Assume all pair connections allowed and distinct parallel labeled edges permitted; no additional incidence restrictions. Exact chain count C=l^T B r. Adjacent two-step counts sum l_u s_u and sum t_v r_v are fixed by the marginals, but C need not be.

Expand l into ascending list L of length D, repeating l_u s_u times, and r into ascending list R repeating r_v t_v times. Then the exact extrema over all B are:
C_min=sum_(j=1)^D L_j R_(D+1-j), C_max=sum_(j=1)^D L_j R_j.
Each integer B is realized by a bijection of row copies and column copies, and every bijection yields such a matrix. Exchange an inverted pair: difference is (L_j-L_i)(R_b-R_a) for L_j>=L_i,R_b>=R_a; rearrangement gives both sharp endpoints. Thus capacity data determine C uniquely iff one of the positive-capacity profiles is constant, or D=0. If both vary, match extreme pairs and swap while keeping other matches: difference at least (max L-min L)(max R-min R)>0. Not a claim that every intermediate integer is attained.

Example l=r=(2,1), s=t=(1,1). B=identity gives 5, B=swap gives 4. Both adjacent two-step counts equal 3 and both carriers admit a canonical chain. Even one canonical class with unique class path does not determine fine multiplicity. Both matrices simple; l,r counts may be realized by distinct labeled outer edges. Can embed as diagonal class in common-order multi-class support.

## C. Executed exact bounded check

JavaScript integer computation (all quantities safely exactly representable in these bounds), run in code mode. Transport: all matrices of shapes 2x2,2x3,3x3 total<=5 and profiles entries 0..2, grouped by exact margins. Gap: all horizons 2,3, all a_r=1..3, all binary token assignments independently at each cut. The symbolic proofs above are independent of finite checks.

Actual output:
{"transport":{"matrixCount":2590,"marginGroups":1169,"profileChecks":663957,"matrixEvaluations":1581930},"gap":{"configurations":16660,"positive":13894,"nonSaturated":13768,"sharpCases":34}}

```javascript
const out={transport:{matrixCount:0,marginGroups:0,profileChecks:0,matrixEvaluations:0},gap:{configurations:0,positive:0,nonSaturated:0,sharpCases:0}};
function assert(c,msg){if(!c)throw Error(msg)}
function profiles(n){let ans=[];for(let k=0;k<3**n;k++){let z=k,a=[];for(let i=0;i<n;i++){a.push(z%3);z=Math.floor(z/3)}ans.push(a)}return ans}
function matrices(n,m,S){let groups=new Map(),a=Array(n*m).fill(0);function rec(k,left){if(k===a.length){let row=Array(n).fill(0),col=Array(m).fill(0);for(let i=0;i<n;i++)for(let j=0;j<m;j++){row[i]+=a[i*m+j];col[j]+=a[i*m+j]}let key=row.join(",")+"|"+col.join(",");if(!groups.has(key))groups.set(key,{row,col,arr:[]});groups.get(key).arr.push(a.slice());out.transport.matrixCount++;return}for(let x=0;x<=left;x++){a[k]=x;rec(k+1,left-x)}}rec(0,S);return groups}
function expand(v,w){let a=[];for(let i=0;i<v.length;i++)for(let k=0;k<w[i];k++)a.push(v[i]);return a.sort((x,y)=>x-y)}
for(const [n,m] of [[2,2],[2,3],[3,3]]){let groups=matrices(n,m,5);out.transport.marginGroups+=groups.size;for(let g of groups.values())for(let l of profiles(n))for(let r of profiles(m)){let L=expand(l,g.row),R=expand(r,g.col);let low=L.reduce((a,x,k)=>a+x*R[R.length-1-k],0),high=L.reduce((a,x,k)=>a+x*R[k],0);let mn=Infinity,mx=-Infinity;for(let a of g.arr){let c=0;for(let i=0;i<n;i++)for(let j=0;j<m;j++)c+=l[i]*a[i*m+j]*r[j];mn=Math.min(mn,c);mx=Math.max(mx,c);out.transport.matrixEvaluations++}assert(mn===low&&mx===high,"transport");assert((mn===mx)===(new Set(L).size<=1||new Set(R).size<=1),"uniqueness");out.transport.profileChecks++}}
function runGap(a){let h=a.length,P=a.reduce((p,x)=>p*x,1),M=Math.max(...a),mx=0;let masks=[];function rec(k){if(k===h-1){let c=Array(a[0]).fill(1);for(let t=0;t<h-1;t++){let d=Array(a[t+1]).fill(0);for(let i=0;i<a[t];i++)for(let j=0;j<a[t+1];j++)if(((masks[t]>>i)&1)===((masks[t]>>(a[t]+j))&1))d[j]+=c[i];c=d}let C=c.reduce((p,x)=>p+x,0);out.gap.configurations++;if(C>0){out.gap.positive++;if(C<P){out.gap.nonSaturated++;assert(C<=P-P/M,"gap");mx=Math.max(mx,C)}}return}for(let b=0;b<(1<<(a[k]+a[k+1]));b++){masks[k]=b;rec(k+1)}}rec(0);if(M>1){assert(mx===P-P/M,"sharp gap");out.gap.sharpCases++}else assert(mx===0,"unit counts")}
for(let h of [2,3]){function rec(a){if(a.length===h){runGap(a);return}for(let k=1;k<=3;k++)rec([...a,k])}rec([])}
text(out)
```
The last line is the code-mode display callback; in ordinary JS use console.log(out).

## D. Continuation
Completed: exact gap and extrema under explicit fine model; finite author checks. Do not repeat old common-order and binomial class-path results, or these proofs/checks absent a concrete verification need. Pending: actual native witness incidence/capacity conditions, source-level Driver review of old PR/Result and independent review of these new deductions, and constrained coupling range when admissible edges or capacity ceilings restrict B. Next exact action once this mother is allocated again: take an exact frozen incidence carrier, extract forbidden pairs and per-edge capacities, use integral transportation optimization for constrained three-step extrema with explicit feasibility/optimality certificates; only then compare to unrestricted result. No claim of native completion or physical focusing. No modification of previous author output or formal Task state.
