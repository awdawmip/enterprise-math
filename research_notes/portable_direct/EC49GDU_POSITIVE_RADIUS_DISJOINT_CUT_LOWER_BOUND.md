# EC49GDU — Positive-radius cut-network lower bound and the real-capacity observer distinction

2026-11-29 UTC / 2026-11-30 Asia/Shanghai. AUTHOR_PROVED / EXACT_FINITE_FROZEN_GENERATOR_SUBSAMPLE_REPLAY + SUPPLEMENTARY_EXHAUSTION / NOT_REVIEWED. Informed portable auxiliary Hall model, not native physical BRC. Predecessor b0c85cd991f0d921e6cd73e9b76d6b5d10e60390:research_notes/portable_direct/EC49GDT_WIDTH_SENSITIVE_HORIZON_KERNEL.md (blob 28de128f6c66f3dbd572a9ccac7840fe2d939309). Reuse GDN exposure (794dbb15a6412e2231d2253a6c9233f28769a2e0), GDP kernel (ba79caf4e5dc52335281e0838aa6993bc6e6edcd), GDS zero-radius rectifier and counting lower bound (7e3bc7e2a74ea983fee842f9e8cef996d7ca0caa), GDT width bound. Global entries at a1d6f278a8409a9402273410dabbce906f8fc468; Source normative snapshot 80369eb5c4b82ddff315dd9da5e61bc4f5db29a7. P000 V4/V5, ACTIVE worldview, joint-relation observer contract and portable rules read; science pins unchanged. Backend initial identity check unavailable, later identity-only succeeded, original bounded owner-view r4-20261129-1731Z-owner-view QUEUED at last observed receipt before this publication. No own private lane identity or active task claim established; independent continuation of the existing portable line, no shared CLAIM or replacement identity. No physical BRC16943 archive recovery; historical 25<=M14<=27 and next structure 2046 unchanged.

## 1. Exact observer equivalence for real-valued carriers

Let P be finite, c nonnegative integer capacities, h(U)=c(U)-number of unit labels with support contained in U, ordinary Hall h>=0, h(empty)=0. Integer net edits delta obey c+delta>=0, negative mass <=r, unrestricted positive edits. Observe both min(h+delta) and all original terminal minimizers. For ANY finite real-valued function K on the same terminals (not assumed Hall), this observer is identical iff
* K(U)=h(U) for h(U)<=r;
* K(U)>r for h(U)>r.
Sufficiency: empty wins at most 0 and high-energy states remain strictly positive. Necessity: for each U, match the labels wholly inside U to slots in U (restriction of a global legal matching suffices). The unused capacity in U is h(U)=b. Reduce only unused slots, by exactly min(b,r) units, and add r+1 to every outside port. All subsets of U remain Hall legal by the matching; every set containing an outside port has energy >=1. Empty remains zero. When b<=r, U is a zero minimizer, forcing K(U)=b by equality of the observed minimum. When b>r, U is not a minimizer, forcing K(U)>r. This extends GDN beyond Hall representations, with no assumption of integral K. For integral K it is equivalent to equality of min(r+1,K) and min(r+1,h); for real K it need not be. The proof requires equality of minimum values and full terminal minimizing families, not merely a selected minimizer.

## 2. Pair-cut edge-disjointness theorem (arbitrary real capacities)

Let A,B be disjoint terminals, W a binary A x B matrix, h(U)=sum of W_ij over i selected in A and j excluded in B. Realize it as Hall with fixed capacities |B| on A, 0 on B, one pair label per W_ij=1 and singleton fillers per row. Consider any finite directed nonnegative real-capacity graph with arbitrary auxiliary vertices, source s, sink t, such that min(2, projected conditional minimum gap)=min(2,h) on every terminal assignment. The gap is measured from the global minimum cut; normalize by one maximum flow to the residual graph if needed. This gives nonnegative residual capacities, terminal conditional energy with no additive offset, and at most twice the original positive arcs. If the original graph already has zero minimum, use it directly without increasing edges.

For W_ij=1 let C_ij be ANY minimum cut edge set separating i from j in the normalized graph (positive arcs only). Then the sets C_ij are pairwise disjoint, each has total capacity 1. Thus the normalized graph has at least number of ones in W positive arcs. Original graph has at least half that number even with arbitrary offsets; zero-minimum graph needs at least that number and the direct pair network attains it.

Details:
(a) Conditional min energy 0 at empty and full terminal sets implies s cannot reach any terminal or t, and no terminal can reach t, in the positive graph. Any cut separating specified terminal sources and sinks can be modified to include s and exclude t without increasing cost: union with Reach(s), then intersect with complement of ancestors(t), both zero-outgoing cuts, disjoint where needed; no terminal membership changes. Hence the ordinary constrained terminal mincuts equal the conditional minima over compatible U. For a single active pair i,j this value is 1 (witness U={i} union (B minus {j})). For i to two distinct active columns j,m the value is at least 2 by the cap and at most 2 by intersecting individual cuts; similarly two active rows i,l to one column m by union. For an inactive pair the value is 0 and no positive path exists.
(b) By max-flow/min-cut, a flow of value 2 from i to {j,m} decomposes into path subflows to j and m, each of value exactly 1 because each is bounded by its single-pair mincut. Each subflow saturates every positive arc in ANY corresponding single-pair mincut: total outward flow is at least its value, and cut capacity equals that value. The j-subflow therefore avoids C_im, and C_ij and C_im are disjoint. The same argument for two rows to one column proves disjointness in each column and yields an l->m subflow avoiding C_im.
(c) Suppose a positive arc e belongs to C_ij and C_lm with i!=l and j!=m. If W_im=0, concatenate an i->j positive flow path through e with the suffix of an l->m path through e to get an impossible i->m positive walk. If W_im=1, take the i->j subflow avoiding C_im from the row-pair flow and the l->m subflow avoiding C_im from the column-pair flow. Both saturate e. Concatenate the prefix of one path through e and suffix of the other, making a positive i->m walk avoiding C_im. This contradicts that C_im is an i-m cut. This exhausts all cases. The argument works for parallel arcs individually, finite real capacities and arbitrary cycles; path decompositions discard cyclic flow. It is a graph-edge bound, not a bound on general circuits.

Taking complete A x B with balanced sizes proves Omega(k^2) arcs for exact capped gap at every r>=1, and by GDP O((r+1)k^2) for general Hall. Thus for each fixed r>=1 the worst-case exact capped graph size is Theta_r(k^2), even with arbitrary real capacities and auxiliaries. By section 1 the same holds for the actual integer-edit observer with integer graph capacities for r>=1, and with real graph capacities for r>=2 (preserves h=0,1,2 and high states above r). The r=1 real observer does NOT imply cap-2 equality: see next section. No uniform-in-r tight bound claimed. This closes GDT's worst-case subquadratic question at the stated scopes, while its width-sensitive bound remains valuable on structured inputs.

## 3. Real observer at r=1: subquadratic binary pair graphs

For a complete directed biclique with x selected rows and y excluded columns, true contribution is xy. Use two independent auxiliary hubs: first every row->hub capacity 1/2, hub->each column capacity 1; second row->hub capacity 1, hub->column capacity 1/2. The projected energy is
F(x,y)=[min(x,2y)+min(2x,y)]/2.
It is zero iff xy=0, equals 1 iff xy=1, and is >=3/2 if xy>=2. The last claim follows from monotonicity and the minimal positive integer cases (1,2),(2,1). Thus it preserves the r=1 integer-edit observer by section 1, but does not preserve the cap-2 energy (F(1,2)=1.5). It needs 2(a+b) arcs instead of ab for a biclique of a rows and b columns.

For any binary pair relation, split columns into blocks of size b0=max(1,floor(log2(k)/2)); within each block group rows by identical nonempty neighbor subset. These rectangles partition the edges, no overlapping charges. Replace each with the two-hub gadget. Sum of energies has exact values at 0 and 1, strictly exceeds 1 otherwise. Number of arcs <=2 a ceil(b/b0)+2 ceil(b/b0)b0 2^b0=O(k^2/log k). This covers arbitrary binary bipartite pair relations; GDS's zero-family lower bound applies, so the r=1 real observer worst-case is Theta(k^2/log k) on that class. The same construction applies to a directed simple graph by treating row/column roles as copies of the same terminals; a nonempty rectangle cannot contain its own diagonal if loops are absent. Large integer pair weights >=2 can be treated separately as Boolean relations of threshold 2 by GDS hard rectifiers, and unaries clipped at 2; this preserves the same observer. No general hypergraph subquadratic upper bound at real r=1 is proved. Real fractional carrier is an external auxiliary representation, not native integer branch mass; exact cap/pin queries or enlarged horizon need original data.

## 4. Actual computation

Frozen GDT generator/sampler/trajectory unchanged. Restrict global integer slot assignment to the internal labels of each U, construct the min(b,r) edit witness above on every ordinary state for r=1,2, check every cut under each edit. Supplemental exhaustive binary 3x3 matrices (512) test all 64 terminal assignments with exact half-unit integer hub costs; each hub pair's four assignments enumerated independently. Supplemental exhaustive 2x2 complete bipartite graph with one hub and all eight possible forward arcs, capacities in {0,1/2,1,3/2,2}, tests all 5^8 networks (early exit on a decisive mismatch); report minimum positive edges of successful representations in that restricted domain only. This is not an exhaustive proof over arbitrary networks; the disjointness proof supplies the general result. No runtime benchmark, independent review, literature priority or physical claim.

Executed code (JS; exact integer arithmetic including doubled fractional capacities):
```js
function replay(){
 const ck=(b,m)=>{if(!b)throw Error(m)},bits=x=>{let a=[];for(let i=0;x;x>>>=1,i++)if(x&1)a.push(i);return a},pc=x=>{let n=0;for(;x;x&=x-1)n++;return n};
 let seed=20261128;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const models=[];for(let it=0;it<350;it++){let n=2+rnd(6),m=5+rnd(8),c=Array.from({length:n},()=>1+rnd(4)),N=1<<n,M=1<<m,A=[];for(let j=0;j<m;j++){let aux=rnd(3)===0;A.push({e:aux?1<<rnd(n):1+rnd(N-1),p:aux?0:1+rnd(15),s:aux?1+rnd(9):0})}for(let x of A)if(x.s)c[Math.log2(x.e)]++;models.push({n,m,c,N,M,A})}
 const st={models:350,originalSubsets:0,residualStates:0,selectedQueries:0,sampledQueries:0,states:0,referenceCuts:0,ordinaryStates:0,radii:[1,2].map(r=>({r,low:0,high:0,witnessCuts:0})),binaryMatrices:0,binaryCuts:0,hubChoices:0,halfGridGraphs:0,halfGridCappedFaithful:0,halfGridObserverFaithful:0,halfGridMinCappedEdges:99,halfGridMinObserverEdges:99,mismatches:0};
 function assign(c,ss){const slots=[];for(let p=0;p<c.length;p++)for(let k=0;k<c[p];k++)slots.push(p);const own=Array(slots.length).fill(-1);function aug(j,seen){for(let i=0;i<slots.length;i++)if(!seen[i]&&(ss[j]>>slots[i]&1)){seen[i]=true;if(own[i]<0||aug(own[i],seen)){own[i]=j;return true}}return false}for(let j=0;j<ss.length;j++)ck(aug(j,Array(slots.length).fill(false)),"matching");const root=Array(ss.length);for(let i=0;i<slots.length;i++)if(own[i]>=0)root[own[i]]=slots[i];return root}
 function check(n,c,ss){let N=1<<n,vals=Array.from({length:N},(_,u)=>bits(u).reduce((s,p)=>s+c[p],0)-ss.filter(e=>(u&e)===e).length);st.states++;st.referenceCuts+=N;if(Math.min(...vals)<0)return;st.ordinaryStates++;const root=assign(c,ss);
 for(const S of st.radii){let r=S.r;for(let u=0;u<N;u++){let b=vals[u],target=Math.min(b,r),left=target,spare=c.slice(),delta=Array(n).fill(r+1);for(let j=0;j<ss.length;j++)if((ss[j]&u)===ss[j])spare[root[j]]--;for(const p of bits(u)){let t=Math.min(left,spare[p]);delta[p]=-t;left-=t;ck(c[p]+delta[p]>=0,"capacity")}ck(left===0,"target");let low=b<=r;S[low?"low":"high"]++;for(let v=0;v<N;v++){let z=vals[v]+bits(v).reduce((a,p)=>a+delta[p],0);ck(z>=0,"legal witness");if(v===u)ck(z===b-target,"exposure");S.witnessCuts++}}}}
 for(const {n,m,c,N,M,A} of models){const cap=new Int32Array(N),L=new Int32Array(N),ok=new Uint8Array(M);for(let u=1;u<N;u++){cap[u]=bits(u).reduce((s,p)=>s+c[p],0);for(let j=0;j<m;j++)if((A[j].e&u)===A[j].e)L[u]|=1<<j}for(let z=0;z<M;z++){ok[z]=1;for(let u=1;u<N;u++)if(pc(z&L[u])>=cap[u]){ok[z]=0;break}st.originalSubsets++}
 function state(R,F){st.residualStates++;for(const x of new Set([0,F,F&0x5555,F&0xaaaa])){const z=R|x;st.selectedQueries++;if((st.selectedQueries-1)%11===0){st.sampledQueries++;const ss=bits(z).map(j=>A[j].e),d=c.slice(),p=(st.selectedQueries-1)%n,q=(p+1)%n;check(n,d,ss);const a=[[p,-1],[q,2]],b=Array.from({length:n},(_,i)=>[i,1]);b.push([p,1],[p,-1]);for(const edits of [a,a.map(([i,x])=>[i,-x]),b,b.map(([i,x])=>[i,-x])]){for(const [i,delta] of edits)d[i]+=delta;ck(d.every(x=>x>=0),"capacity");check(n,d,ss)}ck(d.every((x,i)=>x===c[i]),"restore")}}}
 state(0,M-1);for(let tr=0;tr<8;tr++){let P=rnd(M),F=(M-1)^P,R=rnd(M)&P,R2=rnd(M)&P;if(!ok[R]||!ok[R2])continue;state(R,F)}}
 ck(st.originalSubsets===376960&&st.residualStates===2920&&st.selectedQueries===11016&&st.sampledQueries===1002&&st.states===5010&&st.referenceCuts===211840&&st.ordinaryStates===4880,"frozen counters");
 for(let w=0;w<512;w++){let rect=[];for(let b=0;b<3;b+=2){let block=((1<<Math.min(2,3-b))-1)<<b,groups=new Map();for(let i=0;i<3;i++){let q=(w>>(3*i)&7)&block;if(q)groups.set(q,(groups.get(q)||0)|(1<<i))}for(const [q,p] of groups)rect.push([p,q])}st.binaryMatrices++;
 for(let u=0;u<64;u++){let a=u&7,b=7^(u>>3),truth=0,energy=0;for(let i=0;i<3;i++)if(a>>i&1)truth+=pc((w>>(3*i)&7)&b);for(const [p,q] of rect){let x=pc(a&p),y=pc(b&q),v=Infinity;for(let z=0;z<4;z++){let z1=z&1,z2=z>>1;v=Math.min(v,(z1?2*y:x)+(z2?y:2*x));st.hubChoices++}energy+=v}ck(truth<=1?energy===2*truth:energy>2,"binary observer");st.binaryCuts++}}
 // Eight possible arcs: four direct A->B, two A->z, two z->B. Capacities in half-unit grid 0..2.
 for(let code=0;code<5**8;code++){let v=code,c=[];for(let j=0;j<8;j++){c.push(v%5);v=Math.floor(v/5)}let capOK=true,obsOK=true;for(let u=0;u<16;u++){let a=u&3,b=3^(u>>2),base=0,x=0,y=0;for(let i=0;i<2;i++)if(a>>i&1){x+=c[4+i];for(let j=0;j<2;j++)if(b>>j&1)base+=c[2*i+j]}for(let j=0;j<2;j++)if(b>>j&1)y+=c[6+j];let z=base+Math.min(x,y),h=pc(a)*pc(b);if(Math.min(4,z)!==Math.min(4,2*h))capOK=false;if(h<=1?z!==2*h:z<=2)obsOK=false;if(!capOK&&!obsOK)break}let E=c.filter(Boolean).length;st.halfGridGraphs++;if(capOK){st.halfGridCappedFaithful++;st.halfGridMinCappedEdges=Math.min(st.halfGridMinCappedEdges,E)}if(obsOK){st.halfGridObserverFaithful++;st.halfGridMinObserverEdges=Math.min(st.halfGridMinObserverEdges,E)}}
 return st;
}
console.log(JSON.stringify(replay(),null,2));
```
Actual output:
```json
{
  "models": 350,
  "originalSubsets": 376960,
  "residualStates": 2920,
  "selectedQueries": 11016,
  "sampledQueries": 1002,
  "states": 5010,
  "referenceCuts": 211840,
  "ordinaryStates": 4880,
  "radii": [
    {
      "r": 1,
      "low": 9354,
      "high": 201434,
      "witnessCuts": 18057872
    },
    {
      "r": 2,
      "low": 16580,
      "high": 194208,
      "witnessCuts": 18057872
    }
  ],
  "binaryMatrices": 512,
  "binaryCuts": 32768,
  "hubChoices": 342016,
  "halfGridGraphs": 390625,
  "halfGridCappedFaithful": 129,
  "halfGridObserverFaithful": 280,
  "halfGridMinCappedEdges": 4,
  "halfGridMinObserverEdges": 4,
  "mismatches": 0
}
```

## 5. Next
Study r=1 real observer for genuine higher-order rooted supports (not pairwise expansion), and uniform dependence on r for arbitrary auxiliary networks. Investigate whether the disjoint pair-cut certificate generalizes to many independent weighted branch units or to higher-order conditional cut minors. No reason to repeat GDT's width replay. Keep source labels and horizon/pin semantics; preserve physical archive gap and no native attribution.
