# EC49 prime denominator family: exact anchor projection and conditional almost-all short windows

2026-12-03 Asia/Shanghai. Independent informed PORTABLE research, ChatGPT research4, native identity unconfirmed; actual platform run 71221fe9-6424-8326-80c0-f206d4cd3ece. Mother OBJ-RH-APPLICATIONS-WEIGHTED-20261122. Author proof, exact finite arithmetic, NOT independently reviewed. No CLAIM/Result/Working Truth asserted.

## Frozen science and scope

- Task publication TP2-DB171770183E82051548, 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RS-EC49-PRIME-DENOMINATOR-FAMILY-20261122.md, blob 4f7087118711b918898f5ce2fc3393b4cbfafabf.
- Frozen BRC16943 observer: 95507f064ee46910b32e26d1c49e6df4a05b84fc:research_notes/portable_direct/EC49FWS_FAREY_ONE_HOLE_FIBER_OBSERVER_THEOREM.md, blob b9342325e9f5b67e6dc526684051530f817f3760. Preserve determinant minus one and actual P10, mod11 hole, anchor, affine origin and phase.
- All-anchor density and kernel factorization: 095c38de8193fc2067505bcedb00f58fd01bc1d2:research_notes/portable_direct/EC49_ONHOUR_PRIME_DENOMINATOR_CRT_20261202_6d93143b.md, blob 51cd781e9a0eb04d46fe840ab849a4a23b62cfb1.
- Latest frontier: ed890daec20ad529cf7de50dc58bb5b1645f7b7d:research_notes/portable_direct/2026-12-02_r6_ec49_exact_fourier_smooth_window_d91b6ebd.md, blob eb6986db32f396daf1b17d5f56eb015e04d345ae. Consume its tent-weight Dirichlet GRH character estimate with absolute implicit constant (not independently audited); previous pointwise sufficient range phi(b) log(QH)=o(sqrt(H)). New here: an exact orthogonal anchor projection and a much larger almost-all range; no claim to improve the uniform every-anchor range. No new native BRC calculation; external integer auxiliary model, no native X6 transfer inferred.

## 1. Exact disjointness and mean-square projection

Fix integer b>=2, all reduced anchors a/b with 1<=a<b, gcd(a,b)=1. Put Q=110b, G=(Z/QZ)^*, m=phi(Q), k=m/phi(b)<=110. Let S_a be the frozen admissible unit denominator residues modulo Q on bh-ad=-1, d=h+n, with C11(h,n)=P10(h,n) AND 10d-h !=0 mod 11. For a unit d mod Q, a is uniquely determined by a*d=1 mod b. Thus the S_a are pairwise disjoint; they need not cover G. The predecessor proves delta_a=|S_a|/m in [9/(20 phi(b)),3/(4 phi(b))]. Write s_a=|S_a|>0.

For arbitrary real or complex residue mass X_r and arbitrary common baseline L (real or complex), define E_r=X_r-L/m, A_a=sum_{r in S_a} X_r, e_a=A_a-delta_a L. The following identity is unconditional:
m sum_{r in G}|E_r|^2 - sum_a |e_a|^2/delta_a
= m sum_{r outside union S_a}|E_r|^2
  + m sum_a sum_{r in S_a}|E_r-e_a/s_a|^2 >=0.
Proof: expand squares on each disjoint S_a, using sum E_r=e_a and delta_a=s_a/m. The two explicit discarded residuals are the unassigned residues and the within-class centered deviations. No claim of sufficiency for other future observations is made. This is exactly the orthogonal projection onto the span of normalized disjoint indicators 1_{S_a}/sqrt(s_a) (in the unnormalized Euclidean inner product). Rank phi(b), sharp operator norm one: take E supported on a single S_a with constant value there.

Let D_chi=sum_{r in G} chi(r) X_r - 1_{chi principal} L, for all characters modulo Q. Orthogonality gives sum_chi |D_chi|^2=m sum_r|E_r|^2. Hence the exact Bessel bound
  sum_a |A_a-delta_a L|^2/delta_a <= sum_chi |D_chi|^2.
It holds with no distributional hypothesis, including arbitrary signed or complex input; not an independence assumption about primes.

## 2. Conditional almost-all prime supply in a much larger growing-modulus range

Assume Dirichlet GRH as in the latest frontier. Let x>=4, 1<=ell<=x/2 and f(t)=(1-|t-x|/ell)_+. Use X_r=sum_{p prime, p=r mod Q} (log p) f(p), and L=ell. The predecessor's smoothed explicit formula, after removing prime powers and imprimitive Euler factors, gives uniformly in chi
  |D_chi| <= C sqrt(x) log(Q(2+x/ell))
for some absolute C. This is the classical analytic dependency; no explicit numeric C is claimed. Prime powers have total Lambda mass O(sqrt(x)) by Chebyshev; thus the passage from its von Mangoldt character formula to prime-only D_chi is valid independently of a. This is conditional on GRH, not a proof of it.

Write M=phi(b), Z=log(Q(2+x/ell)). For any tau>0 let Bad_tau be anchors with |A_a-delta_a ell|>=tau delta_a ell. Each contributes at least tau^2 delta_a ell^2 >=(9/(20M))tau^2 ell^2 to Bessel. Since m=kM,
  |Bad_tau|/M <= min(1, (20/9) k C^2 M x Z^2/(tau^2 ell^2)).
In particular every anchor with no accepted unit prime in the open window belongs to Bad_1. This obtains a square-root phi(b) scale for a fixed fraction of anchors, rather than phi(b) in the previous pointwise guarantee. It does NOT prove all anchors good.

Upper height H>=8, b<H/2, x=H-ell with 1<=ell<=H/4. For any 0<eta<1, taking ell>=C1 sqrt(M H/eta) log(QH) with sufficiently large absolute C1 ensures at most eta M exceptions, whenever this ell is <=H/4. Each good anchor admits p in (H-2ell,H), p>b. Thus h=(ap-1)/b is integral and 0<h<p, and C11 holds. For the best certified prime-denominator fraction strictly left of a/b with denominator<=H, let gap g_a(H). Any determinant magnitude>=2 gives gap>=2/(bH), larger than the candidate 1/(bp), because p>H/2. Hence its determinant is -1 and
  1/(bH) <= g_a(H) <= 1/[b(H-2ell)],
  0 <= g_a(H)-1/(bH) <= 2ell/[bH(H-2ell)] <=4ell/(bH^2).
The prime window proof excludes primes dividing Q, but for these good anchors it already supplies a candidate p>H/2. A better prime, if any, must also exceed p; allowing finite exceptional primes does not weaken the bound.

In particular for any growing sequence H,b with b<H/2 and r=M log^2(QH)/H ->0, choose ell=H*r^(1/4). For sufficiently large H this obeys 1<=ell<=H/4 and x>=4. The bad fraction is O(sqrt(r)), and on all remaining anchors
  bH*g_a(H)=1+O(r^(1/4)).
For example every sequence b<=H^(1-epsilon), fixed 0<epsilon<1, satisfies this hypothesis. A uniform simple sufficient range is b=o(H/log^2 H), compared with b=o(sqrt(H)/log H) for the previous EVERY-anchor estimate. The quantifier change is essential. These are qualitative asymptotic statements; no finite onset is claimed. The same fraction bound applies to the pooled reduced anchors with 2<=b<=B by summing over b and using phi(b)<=B and Q<=110B.

## 3. Exact finite checks of observer partition and projection

The embedded JavaScript below checks the frozen slope predicate directly (including nonunit exclusion), without replacing it by the local density formula. Enumerates all reduced anchors b=2..120 and unit denominator residues modulo 110b. For four windows (x,ell)=(300,50),(1000,250),(2000,500),(3500,400) use integer tent numerator, WITHOUT log weights, to test the unconditional algebra exactly. Baseline L is the actual total integer unit prime mass (the identity holds for any baseline). This is not a numerical validation of GRH or the analytic bound.

Observed output: {"anchors":4385,"units":246400,"admissible":134405,"windows":476,"disjointChecks":246400,"varianceChecks":17540,"densityChecks":4385,"coverageChecks":7119,"strict":476,"actualBad":7119,"largestBad":107}. All integer assertions passed. Strict Bessel inequality in all 476 cases (within-class and/or uncovered residual present). Code below is the executed check.

```js
function check(){
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a),mod=(a,b)=>(a%b+b)%b;
const inv=[0,1,3,2,4],slopes=[[3],[0,3,4,5],[2,3,4,5],[2,3]];
const P=(h,n)=>{let x=mod(h,5),y=mod(n,5);return (x||y)&&slopes[2*mod(h,2)+mod(n,2)].includes(x?mod(y*inv[x],5):5)};
const C=(h,d)=>P(h,d-h)&&mod(10*d-h,11)!==0;
const H=4000,prime=Array(H+1).fill(true);prime[0]=prime[1]=false;for(let p=2;p*p<=H;p++)if(prime[p])for(let j=p*p;j<=H;j+=p)prime[j]=false;
let anchors=0,units=0,admissible=0,windows=0,disjointChecks=0,varianceChecks=0,densityChecks=0,coverageChecks=0,strict=0,actualBad=0,largestBad=0;
const A=[[0,1,4],[0,2,4]];
for(let b=2;b<=120;b++){
const Q=110*b,aa=Array.from({length:b-1},(_,i)=>i+1).filter(a=>gcd(a,b)===1),phi=aa.length;
const inverses=new Map(aa.map(a=>[mod(a,b),aa.find(d=>mod(a*d,b)===1)]));
const idx=Array(Q).fill(-1),S=aa.map(()=>[]),U=[];let owner=new Map(aa.map((a,i)=>[a,i]));
for(let d=0;d<Q;d++)if(gcd(d,Q)===1){U.push(d);let a=inverses.get(d%b),i=owner.get(a);if(mod(a*d-1,b)!==0)throw Error("determinant");let h=(a*d-1)/b;disjointChecks++;if(C(h,d)){if(idx[d]!==-1)throw Error("collision");idx[d]=i;S[i].push(d);}}
units+=U.length;anchors+=phi;
for(let i=0;i<phi;i++){let a=aa[i],s=S[i].length,E=b%2?[mod(a+1,2)]:[0,1],r=b%5?mod(a*inv[b%5],5):null,n10=E.reduce((z,e)=>z+3-Number(r!==null&&A[e].includes(r)),0),n11=b%11?(mod(a-10*b,11)?9:10):10;if(s!==n10*n11||20*phi*s<9*U.length||4*phi*s>3*U.length)throw Error("density");densityChecks++;admissible+=s;}
for(const [x,l] of [[300,50],[1000,250],[2000,500],[3500,400]]){
let W=Array(Q).fill(0n),total=0n,hit=Array(phi).fill(0n);
for(let p=x-l+1;p<x+l;p++)if(prime[p]&&gcd(p,Q)===1){let v=BigInt(l-Math.abs(p-x));W[p%Q]+=v;total+=v;if(idx[p%Q]>=0)hit[idx[p%Q]]+=v;}
let m=BigInt(U.length),R=W.map(v=>m*v-total),energy=U.reduce((z,d)=>z+R[d]**2n,0n),sumFloor=0n,bad=0;
for(let i=0;i<phi;i++){let s=BigInt(S[i].length),sum=S[i].reduce((z,d)=>z+R[d],0n),check=m*hit[i]-s*total;if(sum!==check||sum*sum>s*S[i].reduce((z,d)=>z+R[d]**2n,0n))throw Error("projection");varianceChecks++;sumFloor+=(sum*sum+s-1n)/s;if(hit[i]===0n){bad++;actualBad++;if(total>0n&&s*total*total>S[i].reduce((z,d)=>z+R[d]**2n,0n))throw Error("bad bound");coverageChecks++;}}
if(sumFloor>energy)throw Error("Bessel");if(sumFloor<energy)strict++;largestBad=Math.max(largestBad,bad);windows++;
}
}
return {anchors,units,admissible,windows,disjointChecks,varianceChecks,densityChecks,coverageChecks,strict,actualBad,largestBad};
}
```

## 4. Next discriminating unit

Use conductor-stratified sums of |D_chi|^2 or unconditional mean-square prime estimates over moduli to try to improve the exceptional fraction and remove GRH on an averaged denominator family; distinguish every-anchor vs almost-all and verify the short-interval hypotheses. The exact projection does not make uncovered or within-class residual redundant for another observer. No independent review, native X6 correspondence, explicit C or effective onset. Current lane previous owner read SUCCEEDED, fresh r4-71221fe9-owner-read last observed QUEUED, only read-only requests, no native claim or mutation. Activity registration/association remains pending without a verified native identity. Reserve and start confirmed by immutable full readback dca2baf7f898d730354daebbbd85c44f7e476aeb and abe0c851f0310deb58e567c1cd168b239e0ffc22; ledger finish after source persistence.
