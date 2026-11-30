# R284MQ — Division-free block polynomial evaluation of the scalar moment at arbitrary prime-power precision

2026-12-01. Author proof and executed exact crosschecks; NOT_REVIEWED. Inherits frozen scientific input ba4cdbca901758143bda7add1524780ae37385b1:research_notes/portable_direct/R284MP_MOMENT_TELESCOPING_RESONANCE_REPAIR_20261201.md and its MO/MN predecessors. This is an auxiliary arithmetic algorithm, not a native spatial/BRC execution. Existing own registration r1-20261124-0256-r284gd-session-v1 reread SUCCEEDED (EM-DIRECT-0C386E / TASK_RESEARCH, RA-B82240E8488EF5A1DA5186C4). Read-only owner query r1-20261201-0256-owner-readonly: SUCCEEDED COMPLETE; {"authority":"EXISTING_CANONICAL_SOURCE_PROGRAM","event_collection":{"atomic_snapshot_proved":false,"frozen_scientific_evidence_rebased":false,"kind":"COMPLETE_BYTES_REVALIDATED_AS_OF_LIST","live_write_authority":false,"read_snapshot":{"admitted_at":1796065027.3343763,"complete_event_pages_revalidated":true,"completed_at":1796065151.6331353,"issue_unchanged_at_completion":true,"latest_source_sha":"5d942a3b62e34af65922849083304257d5d4d317","policy":"LATEST_AT_ADMISSION_READ_V1","requires_fresh_write_authorization":true,"source_sha":"5d942a3b62e34af65922849083304257d5d4d317","source_unchanged_at_completion":true,"source_was_current_at_admission":true},"runtime_route_enabled":true,"source_is_current_head_asserted":false,"source_policy":"FOLLOW_CURRENT_CONTROL_READ_V1","source_sha":"5d942a3b62e34af65922849083304257d5d4d317"},"events_sha256":"d0564f3cfab8dddddc0a976ebc8fb0bb76e0805e84439316fbdff8a112cd5e57","execution_code_sha":"377d036316e10ade56d6c555358cd394e73a6e90","observed_at":"2026-11-30T18:59:10.727237+00:00","result":{"as_of":"2026-11-30T18:57:52.077221+00:00","counts":{"BLOCKED":38,"COMPLETE":145,"DORMANT":20,"NEEDS_DISPATCH":349},"execution_authorized":false,"next_cursor":null,"observed_at":"2026-11-30T18:57:52.077221+00:00","schema":"ENTERPRISE_MATH_CONTINUATION_INVENTORY_V1","snapshot_id":"INV-98a72e071c2de388d76a72f8bb9582cf","snapshot_policy":"FIXED_SOURCE_EVENTS_TIME_PROJECTION_NEW_REQUEST_WITHOUT_CURSOR_REFRESHES","snapshot_version":"df3e2009244241b72a27e6e7564d6d94bc08ff606bd7b55a645a0704e84de3eb","source_commit":"5d942a3b62e34af65922849083304257d5d4d317","tasks":[],"total":552},"server_comments":1781,"source_sha":"5d942a3b62e34af65922849083304257d5d4d317"}. No shared claim/task mutation. Global entries read and immutable main fa38389f73efdb920215845b4b2be9219175f156 checked. P000 V4/V5, active worldview, joint observer preservation and portable research rules consumed. No new novelty claim about general matrix factorial/multipoint algorithms; this is their explicit prime-power safe specialization and integration with MP.

## 1. Statement

MP legal labels: prime p>d>=4, p>5; r0=2d+2-p-h; ceil((d+2)/3)<=r0<=floor(d/2), 0<=h<r0; r=r0+p, m=d-2r0-2p. Set t_s=R_s M_s as MP, t_0=1. For arbitrary integer n in [0,h] and precision k>=1, compute both t_n and S_n=sum_{s=0}^{n-1}t_s modulo q=p^k. The bit-complexity upper bound with fast integer arithmetic is soft-O((sqrt(n)+1) k log p), including block construction, multipoint evaluation, remainder steps and the final inversion. Here soft-O suppresses polylog factors in n and q bit length; no claim of a measured speedup or a bound for whole mother-problem search. The scalar X0=S_h+t_h and interval sums S_v+t_v-S_l follow. No assumption that numerators or t_s are units.

## 2. Polynomial block proof

Work in R=Z/qZ. Write A(s)=(h-s)(m-s), C(s)=(s+1-r)(m+s+3). MP/MN show C(s) is a p-unit for 0<=s<h. In state (t_s,S_s) the step is
(t_{s+1},S_{s+1}) = C(s)^(-1) [[A(s),0],[C(s),C(s)]] (t_s,S_s).
Represent the numerator matrix by triple (A,B,C), with B=C initially. Ordered composition of a left/earlier L and right/later R is (A_R A_L, B_R A_L+C_R B_L, C_R C_L). Do not commute these matrices. For b=ceil(sqrt(n)), form the polynomial triple P_b(X) by the ordered product of b steps at X+j, j=0..b-1. Each component has degree <=2b. Build via balanced product tree, using the explicit degree-two polynomials. Evaluate all three at X=ib, 0<=i<floor(n/b), with a single common monic product/remainder tree. Combine evaluated triples in order and then fewer than b individual remainder steps. The final C is a unit, since all factors are genuine C(s) with s<n<=h. One inversion gives t_n=A/C, S_n=B/C. For n=0 the answer is (1,0). The proof does not use any interpolation denominator or invert t_s, hence works even across MP's singular moment pivots and MN's p-divisible tail. No step at s=h is needed.

The monic remainder tree works over a ring with zero divisors: reverse a monic divisor and use its constant term 1 to compute inverse power series by g -> g(2-fg) modulo doubling powers of X; then reverse the quotient and subtract. The constant-term normalization avoids all nonunit divisions. A remainder at (X-x) is evaluation at x. This construction requires no distinct-point-difference inverses, nor a root of unity. Polynomial multiplication via packed nonnegative representatives and exact integer multiplication is valid: choose radix exceeding min(len A,len B)*(q-1)^2 so coefficients cannot carry across digits, then reduce each unpacked coefficient modulo q. The executed code uses a power of 16 with ample guard bits.

Complexity: let L=ceil(log2 q). For polynomials of length N, packing uses O(N(L+log N)) bits; fast integer multiplication and modular reduction give soft-O(N(L+log N)) bit operations, including packing/unpacking. A balanced polynomial product tree with fixed matrix dimension has O(log b) levels of O(b) total degree. The monic point product tree and all remainders cost soft-O((b+floor(n/b))(L+log n)); Newton reversal division has soft-linear cost in degrees. Scalar composition, remaining steps, and one fast extended gcd add soft-O((b+floor(n/b))L). Since n<=h<p, log n<=log p, so bound follows, using fast arithmetic in the theoretical implementation. The reference BigInt code proves exactness but does not assert its runtime meets a particular integer multiplication complexity or benchmark speed.

## 3. Integration with the actual observer and precision accounting

MP already reconstructs all X_j,Y_j (j<=4), V,Q,A from one interval scalar and constant many boundary ports. Each t_i and prefix S_i above is an exact pair; b_s for s>=1 is t_(s-1)*(h-s+1)/(s-r), and b_0=0. This denominator is a unit (the R recurrence); do NOT recover b_s by division by m-s+1 at MN's nonunit transition. Thus a constant number of prefix evaluations provides the full MP boundary data for any interval [l,v] (and scale c=1 or p in the normalized tail). For target p^k, compute unscaled inputs modulo p^(k+e+delta) where e=1 on the normalized tail else 0, delta=1 when an MP pivot resonates else 0; divide exactly by p on scaled tails and apply MP's one-digit repair. Costs remain soft-O((sqrt(h)+1)(k+2) log p) for all three readouts, with O(1) extra exact ring operations of fixed degree. Recombine via MO's quadratic formula with appropriate precision. The bound applies to computing the declared fixed-label observer, not to retaining all intermediate history, enumerating p,d,h or determining a same-budget nonzero witness. Finite-field termination can still be preferable for small m0; this bound is a complementary route for both h and m0 large and arbitrary precision. This gives a genuine asymptotic reduction in h for the isolated scalar and joint observer relative to an O(h) streamed recurrence, not a polynomial-in-log(p) factorization result. The end-to-end integration with MP was proved by the above identities; the newly executed code validates the scalar and prefix endpoints, not a separately implemented combined observer pipeline.

## 4. Executed verification

Exact BigInt block evaluation compared against independent term-by-term R and M updates with modular inversions. All legal labels p<=101, k in {1,2,3}, endpoints n=h and floor(h/2) where h>0. Additional larger legal labels and k in {1,3,5}, including small and growing m0. Initial large-case test used illegal d=p-2, r=floor(d/2) and raised nonunit; corrected generator to d=p-4 and explicitly asserted the original legal domain in every check. No claim beyond that domain. Actual final output:
```json
{
  "labels": 2130,
  "checks": 12579,
  "resonantLabels": 281,
  "larger": 30,
  "maxH": 49998,
  "largeCases": [
    [
      349,
      345,
      171,
      1
    ],
    [
      349,
      244,
      59,
      80
    ],
    [
      1223,
      1219,
      608,
      1
    ],
    [
      1223,
      856,
      205,
      284
    ],
    [
      10007,
      10003,
      5000,
      1
    ],
    [
      10007,
      7004,
      1667,
      2332
    ],
    [
      65537,
      65533,
      32765,
      1
    ],
    [
      65537,
      45875,
      10922,
      15289
    ],
    [
      100003,
      99999,
      49998,
      1
    ],
    [
      100003,
      70002,
      16668,
      23332
    ]
  ]
}
```
Executed code:
```js
function fastScalarEvidence(){
function mod(a,q){return (a%q+q)%q}
function inv(a,q){let b=q,u=1n,v=0n;a=mod(a,q);while(b){let t=a/b;[a,b]=[b,a-t*b];[u,v]=[v,u-t*v]}if(a!==1n)throw Error("nonunit");return mod(u,q)}
function engine(q){
const norm=a=>mod(a,q),trim=a=>{while(a.length>1&&a[a.length-1]===0n)a.pop();return a.length?a:[0n]};
const add=(a,b)=>trim(Array.from({length:Math.max(a.length,b.length)},(_,i)=>norm((a[i]??0n)+(b[i]??0n))));
const sub=(a,b)=>trim(Array.from({length:Math.max(a.length,b.length)},(_,i)=>norm((a[i]??0n)-(b[i]??0n))));
function mul(a,b){
 if(a.length===1&&a[0]===0n||b.length===1&&b[0]===0n)return [0n];
 const w=Math.ceil((2*q.toString(2).length+Math.ceil(Math.log2(Math.min(a.length,b.length)))+1)/4);
 const pack=a=>BigInt("0x"+a.slice().reverse().map(x=>x.toString(16).padStart(w,"0")).join(""));
 const n=a.length+b.length-1,z=(pack(a)*pack(b)).toString(16).padStart(w*n,"0");
 return trim(Array.from({length:n},(_,i)=>BigInt("0x"+z.slice(w*(n-i-1),w*(n-i)))%q));
}
function seriesInv(a,n){
 if(a[0]!==1n)throw Error("not monic reversed");
 let g=[1n],k=1;
 while(k<n){k=Math.min(2*k,n);g=mul(g,sub([2n%q],mul(a.slice(0,k),g).slice(0,k))).slice(0,k)}
 return g;
}
function rem(a,b){
 if(a.length<b.length)return a;
 if(b[b.length-1]!==1n)throw Error("not monic");
 const n=a.length-b.length+1;
 const z=mul(a.slice().reverse().slice(0,n),seriesInv(b.slice().reverse(),n)).slice(0,n);
 while(z.length<n)z.push(0n);
 const r=sub(a,mul(z.reverse(),b));
 if(r.length>=b.length&&!(r.length===1&&r[0]===0n))throw Error("remainder degree");
 return r;
}
function tree(x,l=0,r=x.length){
 if(r-l===1)return {p:[norm(-x[l]),1n],i:l};
 const m=Math.floor((l+r)/2),a=tree(x,l,m),b=tree(x,m,r);
 return {p:mul(a.p,b.p),a,b};
}
function evalAll(f,T,n){
 const out=Array(n);
 function visit(g,t){const z=rem(g,t.p);if(t.i!==undefined)out[t.i]=z[0]??0n;else{visit(z,t.a);visit(z,t.b)}}
 visit(f,T);return out;
}
return {norm,add,mul,tree,evalAll};
}
function fast(p,d,h,k,n){
 const q=BigInt(p)**BigInt(k),H=BigInt(h),D=BigInt(d),P=BigInt(p),r0=2n*D+2n-P-H,r=r0+P,m=D-2n*r0-2n*P;
 const E=engine(q),{norm,add,mul}=E;
 const compose=(L,R)=>[mul(R[0],L[0]),add(mul(R[1],L[0]),mul(R[2],L[1])),mul(R[2],L[2])];
 function leaf(j){const s=BigInt(j),a=[norm((H-s)*(m-s)),norm(2n*s-H-m),1n],c=[norm((s+1n-r)*(m+s+3n)),norm(2n*s+m+4n-r),1n];return [a,c,c]}
 function build(l,v){if(v-l===1)return leaf(l);let z=Math.floor((l+v)/2);return compose(build(l,z),build(z,v))}
 if(n===0)return [1n,0n];
 const b=Math.ceil(Math.sqrt(n)),blocks=Math.floor(n/b),x=Array.from({length:blocks},(_,i)=>BigInt(i*b)),T=E.tree(x);
 const pol=build(0,b),values=pol.map(f=>E.evalAll(f,T,blocks));
 let a=1n,B=0n,c=1n;
 function step(aa,bb,cc){B=norm(bb*a+cc*B);a=norm(aa*a);c=norm(cc*c)}
 for(let i=0;i<blocks;i++)step(values[0][i],values[1][i],values[2][i]);
 for(let i=blocks*b;i<n;i++){let s=BigInt(i),aa=norm((H-s)*(m-s)),cc=norm((s+1n-r)*(m+s+3n));step(aa,cc,cc)}
 const z=inv(c,q);return [norm(a*z),norm(B*z)];
}
function slow(p,d,h,k,n){
 const P=BigInt(p),q=P**BigInt(k),D=BigInt(d),H=BigInt(h),r0=2n*D+2n-P-H,r=r0+P,m=D-2n*r0-2n*P;
 let R=1n,M=1n,S=0n;
 for(let i=0;i<n;i++){let s=BigInt(i);S=mod(S+R*M,q);R=mod(R*(H-s)*inv(s+1n-r,q),q);M=mod(M*(m-s)*inv(m+s+3n,q),q)}
 return [mod(R*M,q),S];
}
function prime(p){for(let i=2;i*i<=p;i++)if(p%i===0)return false;return p>=2}
let labels=0,checks=0,res=0,maxH=0;
function check(p,d,h,k,n){const r=2*d+2-p-h;if(!(d>=4&&d<p&&r>=Math.ceil((d+2)/3)&&r<=Math.floor(d/2)&&h>=0&&h<r&&n>=0&&n<=h))throw Error("illegal label");const a=fast(p,d,h,k,n),b=slow(p,d,h,k,n);if(a.some((x,i)=>x!==b[i]))throw Error(JSON.stringify({p,d,h,k,n}));checks++;maxH=Math.max(maxH,h)}
for(let p=7;p<=101;p++)if(prime(p))for(let d=4;d<p;d++)for(let r=Math.ceil((d+2)/3);r<=Math.floor(d/2);r++){
 const h=2*d+2-p-r;if(h<0||h>=r)continue;labels++;
 const m=d-2*r;
 if([1,3].some(j=>d+3*m+4-j===p))res++;
 for(let k of [1,2,3]){check(p,d,h,k,h);if(h>0)check(p,d,h,k,Math.floor(h/2))}
}
let larger=0,largeCases=[];
for(let p of [349,1223,10007,65537,100003]){if(!prime(p))throw Error("p");
 for(let [d,r] of [[p-4,Math.floor((p-4)/2)],[Math.floor(0.7*p),Math.ceil((Math.floor(0.7*p)+2)/3)]]){
 const h=2*d+2-p-r;for(let k of [1,3,5]){check(p,d,h,k,h);larger++}largeCases.push([p,d,h,d-2*r]);}
}
return {labels,checks,resonantLabels:res,larger,maxH,largeCases};
}
console.log(fastScalarEvidence());
```

## 5. Next

Measure crossover of fast block versus finite-field terminated and ordinary recurrence, and implement the combined MP observer reconstruction including normalized interval ports and both resonances. For science rather than speed alone, use the faster fixed-label oracle to probe new high-order cofactor H(pk) cases from MO's 15 valuation-two anchors, keeping H(-p) distinct. Same-budget unbounded witness and triple nonzero remain open; mother finite range d<=5100 unchanged. Independent review NOT_REVIEWED.
