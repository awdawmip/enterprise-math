# R892 — Optimal additional block length for simultaneous STAR and residual corruption

2026-11-29. AUTHOR_ANALYTIC_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED.
Researcher EM-DIRECT-82A007 / TASK_RESEARCH, own recovered SID MCP-ec17f2f30fb8409f8e664eb29ae6c08c; registration SUCCEEDED, no runs, execution_authorized=false. RA-708BCC309CE076D8BB599B91. Independent informed portable continuation, no shared Task mutation. Prior request r3-20261129-r891-running-read SUCCEEDED, RUNNING filter empty as of 2026-11-29T12:25:17.577138Z with complete event-page revalidation. Current r3-20261129-r892-running-read last observed WAITING_RESOURCE / SOURCE_LOCK_BUSY; retain original request, no duplicate.

Sources: global canonical entry pair verified at 2f8e5bd03cfa6fa9ee1cce9bce1380517740aca5, P000 V4, ACTIVE worldview, informed research, math, Activity and journal contracts. Current EM continuation, portable, residual-first and method records read from main. Frozen science a72226e2430ffa4786321ac86e7f0c599d5f0389: p000_reality_foundation.json V5, definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md, definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md, definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json. Generated foundation startup returned 404 at frozen pin; constituent sources read and pin unchanged. Exact predecessor 2ecb5c3e6a17be3fbda7eb5623fe594d056d81f1:research_notes/portable_direct/R891_MIXED_STAR_COMMON_ANCHOR_CAPACITY_AND_ROBUST_SIDE_CHANNEL.md; dependencies 9bbbdfea3183f7cacb31ee6daf92f47e2c766f24:R890_MIXED_STAR_OPTIMAL_JOINT_RESIDUAL_ALPHABET.md and 00ca8fed26f396f45a8fe9b87f14db60c2b65bc4:R889_K4_MIXED_FRAME_CONGRUENCE_AND_SHARP_MODULAR_DEPTH.md (both under research_notes/portable_direct/). Reuse signed N-BRC reachability, two-line decoder, exact coloring and common-anchor witness. This is endpoint combinatorics, not a typed physical BRC operation or native side-channel availability.

## 1. Exact statement

Use edge order AB,AC,AD,BC,BD,CD and the four STARs A,B,C,D. A,B report ordered differences relative to the first listed edge; C,D report sorted differences relative to the minimum. Each report contains two integers; it is equivalent to the R889 ordered/unordered min-zero triple. Anchor x and exact M signed unit-coordinate steps are trusted. Reachable endpoints B_M(x) satisfy L1 distance <= M and coordinate-sum displacement = M mod 2. One STAR report counts as one block, regardless of the number of integers in it; an added symbol likewise counts as one block. Errors may occur anywhere in the combined word, not just the added channel. Allow up to t arbitrary substitutions and s known-position erasures, with r=2t+s; consider feasible budgets, and let the encoder know M and the endpoint but not x. Alphabets of added symbols are finite, with size free to be chosen as a function of M,r. This is block-count optimization, not optimization of bits or a fixed small alphabet.

For M>=1, the exact minimum number of additional blocks is
 n_min(M,r)=max(0,r+1-d_0(M)),
 where d_0(1)=2, d_0(2)=1, d_0(M)=0 for M>=3.
For M=0 no extra block is needed because the trusted anchor is the endpoint. In particular, one arbitrary error anywhere (or two erasures) requires exactly 1,2,3 added blocks at M=1,2,>=3 respectively. No STAR report needs repetition. The result also holds against anchor-aware encoders. The upper construction below is anchor-independent.

## 2. Exact raw report distance

For M=1, any distinct reachable endpoints have difference d of even coordinate sum and L1 norm <=2. Thus the difference is either +/-2 on one edge or +/-1 on two distinct edges. If three STAR reports agree, then for each of their vertices v the incident difference sum is divisible by 3 (normalization discards a common shift; permutation preserves the sum). In the one-edge case at least one of its endpoints has an agreeing STAR and sees +/-2. In the two-edge case at least two vertices are incident to exactly one changed edge (adjacent edges have two such vertices; disjoint edges have four); at least one agrees and sees +/-1. Both contradict the congruence. Therefore raw distance >=2. Sharp witness x=0, y=-e_AB, z=e_AB, differing only at A,B.

For M=2, R889 collision lattice gives raw injectivity: equal reports and step parity imply d=(h,h,h,h,h,q), q-h in 6Z. Any nonzero such d has L1 norm >=6: for h=0 nonzero q is at least 6, for |h|=1 the smallest |q| is 1, and for |h|>=2 the first five terms already exceed 6. But reachable differences have norm <=4. Raw distance 1 is attained at x=0, y=(-1,0,0,0,0,1), z=(0,1,1,0,0,0). Their ordered difference pairs are A=(1,1) on both, B=(1,1) versus (0,0); unordered C,D=(0,1) on both.

For M>=3, R891 gives a common-anchor same-report fiber of size C(M)>=2. Alternatively y=0 and z=(1,1,1,1,1,1) have equal reports; for odd M>=3 use x=(1,1,1,0,0,0), both at distance 3; for even M>=4 move x by one unit, giving distances 2 and 4. Pad by cancelling pairs. Hence raw distance 0.

## 3. Necessary block length and exact construction

Unique decoding for arbitrary t substitutions and s erasures is equivalent to pairwise Hamming distance >=r+1 inside every exact-step ball. Necessity: erase up to s differing positions and split the remaining <=2t differences into two sets of at most t, making identical possible received words. Sufficiency follows from the same distance inequality. For each M take the raw distance witness; n extra blocks can increase its distance by at most n, proving n>=max(0,r+1-d_0). At M>=3 and n=r+1, every pair of the R891 common-anchor fiber of size C(M) must differ in every side position, so EACH side alphabet must contain at least C(M) symbols.

M=1 construction: E(y)=sum_{i=1}^6 i*y_i mod 13. On any one-step ball the 12 endpoint residues are a translate of +/-1,...,+/-6 mod 13, all distinct. Append max(0,r-1) copies of E. Raw distance >=2, so the target distance is met, with alphabet 13 and optimal number of blocks. This checksum is a chart-dependent encoding, not an extra spatial coordinate. For r<=1 no added block is required.

For M>=2, let K=4 if M=2 and K=5 if M>=3. Choose prime p>=max(2M+1,K+r). Such p exists. On any B_M(x), every component of every STAR report differs from that of x by at most M. More strongly each report component of two endpoints differs by at most their L1 distance <=2M. For ordered differences this is triangle inequality; for sorted differences use the fact that sorted matching minimizes sum of absolute differences (uncross any inversion), then apply the same triangle inequality to sorted coordinates. Thus reducing each integer report component modulo p preserves equality and inequality of report blocks on every ball. It also permits exact lift of each correct residue using the trusted anchor: the interval [R_i(x)-M,R_i(x)+M] contains at most one representative modulo p.

Represent a STAR report by its pair of residues in F_p^2. For M=2 these four systematic pairs identify the endpoint. For M>=3 append the R890 optimal color E_M(y), represented as (E_M(y),0) in F_p^2. The color ranges over 0,...,C(M)-1, with C(M)<=2(floor(M/3)+1)<=p. The color is computed using y, M, its true report and sum parity; no anchor is needed. R890 proves the five systematic pairs uniquely identify the endpoint on every exact-step ball (the first four pairs lift to their true reports). Call these K vector symbols v_0,...,v_{K-1}.

Interpolate, separately for the two components, polynomials of degree <=K-1 taking the K values at distinct points 0,...,K-1 of F_p. Append evaluations at K,...,K+r-1, each evaluation a vector pair and one added block. This is a direct systematic polynomial code over F_p^2; no assumption that F_p^2 is a field is required. For distinct systematic vectors at least one component polynomial difference is nonzero and has at most K-1 roots. Across K+r points the vector codewords differ at least r+1 times. Actual raw STAR blocks have identical pairwise distance to their reduced representations, so sending the original four STAR reports plus the side color (when needed) and r parity blocks guarantees the same distance, including errors in either class. Malformed received reports can be mapped to any fixed vector without increasing the number of substitution errors; known erasures are preserved. For M=2 use r added blocks; for M>=3 use r+1. This matches the lower bound. For r=0 the polynomial construction reduces to the systematic data without parity.

Decode the vector code by choosing any unique codeword within the error/erasure budget (or standard polynomial decoding separately in the two components), lift the four corrected STAR residue pairs using x and M, then apply R889/R890 exact interval/color decoder; for M=2 one may enumerate the 73 exact-step endpoints. This specifies endpoint recovery, not necessarily an implementation optimized for bit complexity or arbitrary physical channel constraints.

## 4. Example and cost distinction

For M=14, r=2, p=29, K=5, C(14)=10. Exactly three additional blocks suffice and are necessary, with one color of 10 values and two check blocks of 29^2=841 values. They may be encoded in 4+10+10=24 fixed binary bits, with corruption measured at block granularity. The 24-bit bound is not bit-optimal, and R891's 7-bit optimum for a trusted STAR tuple answers a DIFFERENT channel question. At the minimum of three blocks, each block needs at least ten possible values by the common-anchor fiber. The best alphabet and bit overhead for a fully corrupted main/side channel remain open; the theorem closes only the unrestricted-alphabet block-count problem. More generally Bertrand's postulate gives a prime p at most twice max(2M+1,K+r) for parameters >=2, so a check block needs O(log(M+r+1)) bits. One may choose any sufficient prime; no prime search efficiency claim is needed.

## 5. Executed author-side verification

Exact small integer JavaScript; all 729 anchors in {0,1,2}^6 and complete exact-step balls M=1,2; three additional explicit anchors for M=3,4 (one with large signed coordinates, checking modular wrap); all ten endpoints of R891's M=14 common-anchor fiber; sample budgets r=0,1,3,4; sample actual one-corruption and two-erasure nearest-word decoding. Enumeration is exact by signed unit-step recurrence with deduplication. Unbounded conclusions are analytic. Results:
{"anchors":1465,"endpointChecks":65842,"pairChecks":3555999,"rawDistanceMin":[null,2,1,0,0],"jointDistanceMin":[null,3,3,3,3],"liftChecks":456752,"erasureErrorChecks":320,"witness14":10,"otherBudgetChecks":67896}
All assertions passed.

Reproduce (standalone JS, console.log(verify())):

```javascript
function verify(){
 const S=[[0,1,2],[0,3,4],[1,3,5],[2,4,5]],mod=(x,p)=>((x%p)+p)%p, sum=a=>a.reduce((s,v)=>s+v,0), norm=(a,b)=>sum(a.map((v,i)=>Math.abs(v-b[i]))), key=a=>a.join(","), ok=(v,msg)=>{if(!v)throw Error(msg)};
 const R=y=>S.map((s,i)=>{let a=s.map(k=>y[k]);if(i>=2)a.sort((a,b)=>a-b);return [a[1]-a[0],a[2]-a[0]]});
 const options=(a,b,U)=>{let u=[0,...U],o=new Set();for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j&&u[i]-u[j]===a-b)o.add(a+u[3-i-j]-u[i]);return [...o]};
 const C=M=>{let D=Math.floor(M/3),L=M<3?0:M<15?Math.floor((2*M-6)/6)+Math.floor((2*M-6)/4)+1:2*D+1;return Math.max(D+1,Math.min(2*(D+1),L+1))};
 function color(y,M,rp){let r=[0,...rp[0],...rp[1]],T=options(r[1],r[3],rp[2]).filter(t=>options(r[2],r[4],rp[3]).includes(t)&&mod(sum(r)+t-sum(y),2)===0).sort((a,b)=>a-b),H=y[0],t=y[5]-H,c=C(M),D=Math.floor(M/3),j=T.indexOf(t);ok(j>=0&&T.length<=2,"color candidate");if(T.length===1)return mod(H,c);if(c===2*(D+1))return j*(D+1)+mod(H,D+1);let k=(T[1]-T[0])/6;ok(Number.isInteger(k)&&k>0,"gap");let l=6*k>2*M?1:-Math.floor((2*M>=30*k?2*M+6*k:2*M-6*k)/(2*M>=30*k?6:4));return mod(H-(j?l-1:0),c)}
 const prime=n=>{for(let p=n;;p++){let good=true;for(let d=2;d*d<=p;d++)if(p%d===0){good=false;break}if(good)return p}};
 function make(M,r){let K=M>=3?5:4,p=prime(Math.max(2*M+1,K+r,2)),W=[];for(let j=K;j<K+r;j++){let w=[];for(let i=0;i<K;i++){let a=1,b=1;for(let k=0;k<K;k++)if(k!==i){a=mod(a*(j-k),p);b=mod(b*(i-k),p)}let inv=1;while(mod(inv*b,p)!==1)inv++;w.push(mod(a*inv,p))}W.push(w)}return {p,W}}
 function encode(y,M,r,ctx){let rp=R(y),raw=rp.map(key);if(M===1){let c=mod(sum(y.map((v,i)=>v*(i+1))),13);return {raw,code:raw.concat(Array(Math.max(0,r-1)).fill(String(c)))}}let {p,W}=ctx,a=rp.map(v=>v.map(x=>mod(x,p)));if(M>=3)a.push([color(y,M,rp),0]);let b=a.concat(W.map(w=>[0,1].map(j=>mod(sum(w.map((v,i)=>v*a[i][j])),p))));return {raw,code:b.map(key),a}}
 let layers=[[[0,0,0,0,0,0]]];for(let M=1;M<=4;M++){let n=new Map();for(let d of layers[M-1])for(let i=0;i<6;i++)for(let s of [-1,1]){let y=d.slice();y[i]+=s;n.set(key(y),y)}layers.push([...n.values()])}
 let out={anchors:0,endpointChecks:0,pairChecks:0,rawDistanceMin:[null,4,4,4,4],jointDistanceMin:[null,99,99,99,99],liftChecks:0,erasureErrorChecks:0,witness14:0,otherBudgetChecks:0};
 const hd=(a,b)=>a.reduce((n,v,i)=>n+(v!==b[i]),0);
 function check(x,M,r,Y,main=true){let ctx=make(M,r),E=Y.map(y=>encode(y,M,r,ctx)),base=R(x);if(main)out.anchors++;for(let i=0;i<Y.length;i++){let rr=R(Y[i]);for(let s=0;s<4;s++)for(let j=0;j<2;j++){let v=rr[s][j];ok(Math.abs(v-base[s][j])<=M,"anchor bound");if(M!==1){let p=ctx.p,a=base[s][j]-M;ok(a+mod(v-a,p)===v,"lift");if(main)out.liftChecks++}}if(main)out.endpointChecks++;for(let j=0;j<i;j++){let d=hd(E[i].raw,E[j].raw),c=hd(E[i].code,E[j].code);ok(c>=r+1,"joint distance");if(M!==1)ok(hd(E[i].code.slice(0,4),E[j].code.slice(0,4))===d,"wrap");if(main){out.pairChecks++;if(M<=4){out.rawDistanceMin[M]=Math.min(out.rawDistanceMin[M],d);out.jointDistanceMin[M]=Math.min(out.jointDistanceMin[M],c)}}else out.otherBudgetChecks++}}
 return E}
 for(let M=1;M<=2;M++)for(let a=0;a<729;a++){let x=Array.from({length:6},(_,i)=>Math.floor(a/3**i)%3);check(x,M,2,layers[M].map(d=>x.map((v,i)=>v+d[i])))}
 let anchors=[[0,0,0,0,0,0],[0,4,4,2,2,0],[17,-35,48,20,-57,200]];
 for(let M=3;M<=4;M++)for(let x of anchors)check(x,M,2,layers[M].map(d=>x.map((v,i)=>v+d[i])));
 let x=[1,4,4,2,2,3],z=[0,4,4,2,2,0],Y=[];for(let l=0;l<2;l++)for(let h=-14;h<=14;h++){let y=z.map((v,i)=>v+h+(i===5?6*l:0));if(norm(x,y)<=14&&mod(sum(y)-sum(x)-14,2)===0)Y.push(y)}ok(Y.length===10,"witness14");check(x,14,2,Y);out.witness14=Y.length;
 for(let M=1;M<=4;M++)for(let r of [0,1,3,4]){let x=anchors[2],Y=layers[M].slice(0,Math.min(layers[M].length,120)).map(d=>x.map((v,i)=>v+d[i]));check(x,M,r,Y,false)}
 for(let M=1;M<=3;M++){let x=anchors[1],Y=layers[M].map(d=>x.map((v,i)=>v+d[i])),E=Y.map(y=>encode(y,M,2,make(M,2)).code);for(let i=0;i<Math.min(5,Y.length);i++)for(let j=0;j<E[i].length;j++){let corrupt=E[i].slice();corrupt[j]="arbitrary_bad_symbol";ok(E.filter(a=>hd(a,corrupt)<=1).length===1,"one error");out.erasureErrorChecks++;for(let k=j+1;k<E[i].length;k++){ok(E.filter(a=>a.every((v,l)=>l===j||l===k||v===E[i][l])).length===1,"two erasures");out.erasureErrorChecks++}}}
 ok(out.rawDistanceMin[1]===2&&out.rawDistanceMin[2]===1&&out.rawDistanceMin[3]===0&&out.rawDistanceMin[4]===0,"raw minima");
 return out
}
console.log(JSON.stringify(verify()));
```

## 6. Continuation

Next: optimize the alphabets/bit cost at minimal block length, especially M=14 and r=2: lower bound 10 values per side block vs constructive alphabet sizes 10,841,841. Investigate whether partial-report collision constraints permit a smaller scalar syndrome without losing the same-report R891 color protection. Retain all four original joint STAR directions and chart/rotation semantics; only reconstruct endpoints at the stated horizon. Ordered N-BRC word, branch identities/multiplicities/weights and future-relevant decorations are not compressed away. Native typed Port/BRC observation availability, TRIADIC_CLOSURE_E and physical time correspondence remain open.
