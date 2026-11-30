# EC49 — Actual cut-network live-antichain lower bound

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External finite directed-cut observer only, no native physical attribution. Same informed portable research line, no shared CLAIM. Immutable predecessor: 1920fbdf43caf0df768ed548eb28bd55acade55a:research_notes/portable_direct/EC49_LIVE_ANTICHAIN_NICE_TREE_VERIFIER.md. Frozen seed 20261128, 350 models, 1002 positions and trajectories unchanged, not replayed. Historical native frontier 25<=M14<=27, next 2046; no new native BRC operation.

Normative entries verified at global main 62f28cca1e2a99e09312192cbc33d463f52beb86 (bootstrap blob 25ae05640c7920104820dba91a1df5e9fafca25e, manual blob 108cd58e0458070b5f1a8171d2f66c8c3d0aa613); EM main 2a7f36e3bbeba90f89a9fb27696bda1d1fc18fe4 (continuation blob 2d02155f580b582c0f900ae2be45ed14c22fe41d, portable blob 59e1a8b084513deae698d847566bf0e036a39147). Read P000 global V4/Source V5, ACTIVE worldview, foundation startup, joint observer, residual rules, TASK/informed role and research policies. Transport authenticated but research identity unconfirmed. Exact topic r4-20261130-1733Z-ec49 SUCCEEDED: NO_CANONICAL_PUBLICATION_DIRECTORY, observed 2026-11-30T17:33:48.101830Z. Inventory r4-20261130-1733Z-leased SUCCEEDED: 552 total, LEASED filtered empty at 2026-11-30T17:34:24.099716Z, same Source; receipt observed 17:35:42.835266Z. No new identity, shared write or formal review. Activity/canonical integration pending.

## 1. Claim and scope

The predecessor proved minimal-mask antichain compression and an abstract Sperner bound; it explicitly left actual cut-network realizability open. For each even c=2d>=2 there exists an integer reference and a nonnegative rational candidate with joint treewidth at most c+1, operation radius r=d^2, and a legitimate decomposition node having one reference key and exactly 2^M pairwise incomparable, nonempty live masks, where M=binom(c,d)/2. The first-pass global lower check succeeds; every candidate boundary label is live. The input size is O(M c^2 poly(log c)) bits allowing vertex indices (more conservatively O(M c^3) bits). Thus explicitly materializing the minimal-mask antichain may require doubly exponential size in the boundary width even in actual cut networks with polynomial-in-width radius. This is a lower bound for that representation, not for the decision problem or every algorithm. In particular the construction itself has a short symbolic product description.

## 2. Local relation construction

Let B={1,...,c} be candidate hidden boundary bits b. Pair the d-subsets of B arbitrarily into disjoint ordered pairs (S_i,T_i), i=1,...,M. The central binomial coefficient is even since complement pairs its elements without fixed points. Introduce independent visible bits p_i. Put epsilon=1/(2M). The inside cost for each pair is
g_i(b,p)=epsilon[1-p prod_{j in S_i} b_j]+epsilon[1-(1-p) prod_{j notin T_i}(1-b_j)].
Both are exact nonnegative directed-cut projections. For the first use a hidden bit z and minimize epsilon[(1-z)+z(1-p)+sum_{j in S_i}z(1-b_j)]. The second follows by complementing all the involved bits (reverse arc directions and swap fixed source/sink). Use disjoint auxiliaries. The conditions b contains S_i and b subset T_i cannot both hold, because S_i and T_i are distinct equal-size sets. Therefore the inside boundary optimum is
L(b)=2epsilon M-epsilon sum_i[1_{b contains S_i}+1_{b subset T_i}].
For a fixed p, the optimal mask G(p) consists of all b for which each p_i respects the corresponding active condition. On the middle layer |b|=d, b=S_i forces p_i=1 and b=T_i forces p_i=0, and every other pair is free. Hence G(p) intersects the middle layer in precisely one label from each pair. All 2^M choices of p give pairwise incomparable masks, even on the full 2^c labels. Every mask is nonempty. The reference has no inside factors or hidden variables: one attained deterministic reference key at the node whose bag is B only. This proves the local antichain size, but to defeat live pruning one must additionally realize a valid outside context.

## 3. Outside compensation and liveness

Add visible x_1,...,x_c outside, with bidirectional equality arcs between b_j and x_j, capacity W=c^2+3 in each direction. The reference H ignores p and has integer cost h(x)=sum_{i<j}|x_i-x_j|=|x|(c-|x|), realized by two unit directed arcs per pair. Its baseline is 0 and max is d^2=r.

For a d-set A and t=sum_{j in A}x_j define
F_A(x)=1_{t=d}+t(d-t)/2.
It is a nonnegative concave cardinality function on integers 0,...,d: for d>=2 the increments decrease by 1 except the last decrement is 0; for d=1 it is linear. It has the explicit directed-cut representation
F_A(x)=t/d+sum_{k=1}^{d-2}min((d-k)t/d,k(d-t)/d).
For d=1 or 2 the sum is empty. Each minimum is represented by a distinct hidden bit z: arcs x_j->z of capacity (d-k)/d and z->x_j of capacity k/d. The first term is unary. The equality follows from the finite differences or the endpoint chord plus tent functions. Complementing the inputs realizes F_A(1-x).

For each S_i include epsilon F_{S_i}(x), and for each complement B minus T_i include epsilon F_{B minus T_i}(1-x). For every unordered pair {u,v} include a bidirectional disagreement term of weight 1-(epsilon/2)n_{uv}, where n_{uv} counts the above 2M terms whose d-set contains both u,v. Since n_{uv}<=2M this weight is >=1/2. Denote the total outside cost excluding the equality arcs by O(x). By cancellation of the pair contributions,
O(x)=h(x)+epsilon sum_i[1_{x contains S_i}+1_{x subset T_i}].
Thus L(x)+O(x)=2epsilon M+h(x)=1+h(x).
For any fixed (p,x), taking b=x and minimizing all gadget auxiliaries costs at most 1+h(x)+epsilon M=1.5+h(x), because each pair's excess above its individual optimum is at most epsilon. Every b!=x pays at least W>1.5+d^2; all other raw factors nonnegative. Consequently the exact candidate minimum always uses b=x. Its global baseline is 1 (choose x=0 and p all 0), and after normalization K(p,x)=h(x)+sum_i g_i(x,p_i)-L(x)>=h(x). For every x some p attains equality. Therefore for every attained reference class j, the first-pass candidate class optimum is exactly j; all root classes are low at radius r. For every boundary label b choose x=b and a p minimizing the inside cost. This gives a global tight derivation: at the inside node it realizes L(b), and globally the exact class minimum h(b). Hence every b is marked live by the predecessor's top-down algorithm. If the executor normalizes by a maximum-flow residual before local DP, every fixed assignment's cut cost changes by a boundary-dependent affine potential on each side of the separator, plus constants: the residual capacity identity for each directed pair gives the difference as a sum of flow divergences; forgotten vertices are conserved, fixed terminals constant. This preserves the minimizing p sets for each fixed b and the tight global derivations, so normalization does not change the masks or the claimed liveness.

## 4. Width, complexity, limits

Central bag B; for each pair attach bag B union {p_i}, and two gadget bags B union {p_i,z}, then forget p_i and gadget auxiliaries at the central join. The reference ignores these bits. On the outside, replace b_j by x_j sequentially, with one intermediate bag containing both to charge the equality arcs; bags have at most c+1 vertices. Then use bag X and attach separate bags X union {z} for outside auxiliaries. Reference pair arcs and leftover candidate pair arcs are covered in X. This is a valid tree decomposition, max bag size c+2, width <=c+1. Fixed terminals excluded as in predecessor. Number of factors O(M c^2), numerator/denominator lengths polynomial in log c (D=4Md suffices after scaling), vertex index lengths O(c); explicit input length singly exponential in c. Thus 2^M=2^{Theta(2^c/sqrt(c))} masks at one key, with r=d^2. For c=8 this is 2^35; c=10 gives 2^126. No claim of lower bound at a fixed constant r or of a general computational hardness lower bound. The family is succinct: the middle-layer restriction is a direct product of two-element choices and the full masks are intersections of the pair constraints. Next: search for a symbolic representation closed under actual tight transitions, or a distinguishability bound for actual outside contexts. The explicit Sperner upper bound remains correct and the general FPT theorem remains intact.

## 5. Executed exact finite supplement

Integer scaling D=4Md; epsilon*D=2d. Check local binary gadget minima (two alternatives), independent outside tent minima, compensation for every boundary label, all visible inside patterns for c=2,4,6, and six selected c=8 patterns. Check full candidate b minimization for up to nine selected patterns for c<=6, all x. This is exact factorized evaluation, not a rerun of the predecessor generic nice-tree implementation; liveness and incomparability are proved analytically. Counters below from the actual execution. All assertions passed.

|c|M|D|r|patterns|distinct masks|factor/identity checks|middle-layer membership checks|global lower checks|boundary lift evaluations|
|---|---|---|---|---|---|---|---|---|---|
|2|1|4|1|2 (all)|2|20|4|8|32|
|4|3|24|4|8 (all)|8|240|48|128|2048|
|6|10|120|9|1024 (all)|1024|66880|20480|576|36864|
|8|35|560|16|6 (selected)|6|19712|420|0|0|

Executable (Node.js, no dependencies; exact small scaled integers within JS safe range, BigInt masks):
```javascript
function test(c){
const d=c/2, n=1<<c, full=n-1, pc=b=>{let k=0;while(b){b&=b-1;k++}return k};
const mid=Array.from({length:n},(_,i)=>i).filter(x=>pc(x)===d), M=mid.length/2, D=4*M*d, E=2*d;
const pairs=Array.from({length:M},(_,i)=>[mid[2*i],mid[2*i+1]]);
const ck=(a,m)=>{if(!a)throw Error(m)};
let checks=0, maskChecks=0, globalChecks=0, rawLiftChecks=0;
const terms=pairs.flatMap(([s,t])=>[[s,false],[full^t,true]]);
const inside=(b,p,i)=>{const [s,t]=pairs[i];return Math.min(E,E*((1-p)+pc(s&~b)))+Math.min(E,E*(p+pc((full^t)&b)))};
const L=Array.from({length:n},(_,b)=>pairs.reduce((a,_,i)=>a+Math.min(inside(b,0,i),inside(b,1,i)),0));
const O=Array.from({length:n},(_,b)=>{
  let cost=0;
  for(let i=0;i<c;i++)for(let j=i+1;j<c;j++){
    const both=(1<<i)|(1<<j);
    const count=terms.filter(([s])=>(s&both)===both).length;
    const left=D-d*count;ck(left>=0,"negative leftover");
    if(pc(b&both)===1)cost+=left;
  }
  for(const [s,rev] of terms){
    const t=pc(s&(rev?full^b:b));
    let a=2*t;
    for(let k=1;k<d-1;k++)a+=Math.min(2*(d-k)*t,2*k*(d-t));
    ck(a===E*(t===d?1:0)+d*t*(d-t),"concave gadget");
    cost+=a;checks++;
  }
  return cost;
});
const H=b=>pc(b)*(c-pc(b));
for(let b=0;b<n;b++){ck(L[b]+O[b]===2*E*M+D*H(b),"compensation");checks++}
const patterns=M<=10?Array.from({length:2**M},(_,i)=>BigInt(i)):[0n,(1n<<BigInt(M))-1n,0x555555555n,0x2aaaaaaaan,1n,1n<<BigInt(M-1)].map(x=>x&((1n<<BigInt(M))-1n));
const allMasks=new Set(), projected=new Set();
for(const p of patterns){
  const I=Array.from({length:n},(_,b)=>pairs.reduce((a,_,i)=>a+inside(b,Number((p>>BigInt(i))&1n),i),0));
  let mask=0n, proj=0n;
  for(let b=0;b<n;b++){ck(I[b]>=L[b],"lower");if(I[b]===L[b])mask|=1n<<BigInt(b);checks++}
  pairs.forEach(([s,t],i)=>{const v=Number((p>>BigInt(i))&1n);ck(((mask>>BigInt(s))&1n)===BigInt(v),"S");ck(((mask>>BigInt(t))&1n)===BigInt(1-v),"T");proj|=1n<<BigInt(2*i+v);maskChecks+=2});
  allMasks.add(mask.toString());projected.add(proj.toString());
  if(c<=6 && (p<8n||p===BigInt(patterns.length-1))){
    for(let x=0;x<n;x++){
      let best=Infinity;for(let b=0;b<n;b++){best=Math.min(best,I[b]+O[x]+D*(c*c+3)*pc(b^x));rawLiftChecks++}
      ck(best===I[x]+O[x],"pin equality");ck(best-2*E*M>=D*H(x),"global lower");globalChecks++;
    }
  }
}
ck(allMasks.size===patterns.length && projected.size===patterns.length,"distinct masks");
return {c,d,M,D,r:d*d,patterns:patterns.length,exhaustive:M<=10,distinct_masks:allMasks.size,checks,maskChecks,globalChecks,rawLiftChecks};
}
console.log(JSON.stringify([2,4,6,8].map(test),null,2));
```
