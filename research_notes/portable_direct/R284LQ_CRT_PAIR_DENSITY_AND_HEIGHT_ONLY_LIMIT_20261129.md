# R284LQ — CRT pair-density bound, height-only obstruction, and exact whole-window carrier scans

Run initiated 2026-11-29 (Asia/Shanghai); author proof and exact BigInt computation, NOT_REVIEWED. Auxiliary signed integer arithmetic, not a native spatial attribution. Researcher EM-DIRECT-0C386E / TASK_RESEARCH, existing own SID MCP-8cd6c4fa26b9459d923ff73ba0082220, RA-B82240E8488EF5A1DA5186C4. Recovery r1-20261129-2358-recover-v1 returns own original registration SUCCEEDED, no run, no execution authorization. Owner request r1-20261129-2358-owner-leased-v1 SUCCEEDED: as_of 2026-11-29T15:59:13.429878Z, source 8269b520c5e835d89d389038a7bb8e3f9904fa8f, INV-5316ddee5a02de080aa56a8e2b1c184b, 550 tasks, LEASED filter empty. Read-only inventory, not a claim. Independent continuation of own unfinished research; no shared task mutation. Global entries both verified at immutable 429eb8e7af353b8c5dc0ef75c659502433aa6e91; current P000 V4/V5, ACTIVE worldview, joint observer, portable and residual constraints, research method and activity protocol read.

Frozen science: LP e33cea2d7a7d3c6b0486fd40e24bb1fbba02a37b:research_notes/portable_direct/R284LP_CANDIDATE_CONDITIONED_PAIRED_OBSTRUCTION_AND_DENSITY_20261129.md; LD fd82f610a40ba5249e5d5d5da05d6e58ba6bae99:research_notes/portable_direct/R284LD_COMPLEMENTARY_DOUBLE_FIBER_DEFLATION_20261129.md; LG 1d921fd873a2330ec382f4b2cf61ec9dde7e1377:research_notes/portable_direct/R284LG_UNBOUNDED_GAP_DOUBLE_FIBER_SIGN_20261129.md. All inherited scientific pins unchanged. LD supplies the exact carrier and uniform rough mass, LG the eventual nonzero theorem, LP the first-moment density bound. No independent review of those proofs is claimed.

## 1. CRT pair-incidence theorem (new)

Let I_d=[ceil((d+2)/3),floor(d/2)] intersect Z, M_d=|I_d|=d/6+O(1), Y=2d+2, and Q_d=[ceil(4d^2/5),floor(4d^2/3)] intersect Z. Put J_r=lcm(1,...,2d-r+2)^8 S_{d,r}. For sufficiently large d, all J_r are nonzero and log |J_r|<=C d, by the exact inherited LG/LD hypotheses. Let Q be any subset of Q_d; define the exceptional labeled incidence set
E_Q={(r,p): r in I_d, p prime >Y, p|J_r, and some q in Q has p|q+r}.
Define A_p=# labels (r,p) in E_Q, A=sum_p A_p, e(q)=# exceptional labels active at q. Each q+r in the band is positive and <(Y+1)^2. It therefore has at most one rough prime and no square of one. For fixed q, two active labels cannot have the same prime, since |r-r'|<p. For fixed labels (r,p),(r',p') with p!=p', simultaneous activation means q=-r mod p and q=-r' mod p'. CRT gives one residue mod pp', and pp'>Y^2>diam(Q_d). Thus at most one q in the entire band activates the pair. These facts give
    sum_{q in Q} binom(e(q),2) <= sum_{p<p'} A_p A_p' = (A^2-sum_p A_p^2)/2.
For a known interval, a sharper exact right side is the number of distinct-prime labeled pairs whose unique CRT representative belongs to Q; it is actually EQUAL to the left side. Neither formula requires probabilistic independence. The label map retains r, p, residue and interval, not just a marginal distribution.

For epsilon in (0,1], use LP notation B(q),T(q), and define exceptional budgets by B(q)>=epsilon T(q). LD gives T(q)=M_d log d+O(d) uniformly. Every active label weighs <=log(max Q_d+max I_d)=2 log d+O(1). Hence e(q)>=(epsilon/2) M_d-O_epsilon(d/log d), in particular e(q)>=c_epsilon d for large d. Also A log(Y+1)<=sum_r log|J_r|<=C d M_d. Applying the pair inequality yields
    # {q in Q: B(q)>=epsilon T(q)} = O_epsilon(d^2/(log d)^2).
In particular this bounds the full rough-sieve survivor set (epsilon=1). For a consecutive interval of L budgets, combine with LP:
    # survivors = O(min((L+d)/log d, d^2/(log d)^2)).
On the full quadratic window the exceptional density improves from O(1/log d) to O(1/log^2 d). The proof applies to arbitrary subcollections of the quadratic band (the LP interval estimate is used only for intervals). Constants are asymptotic and the LG threshold remains ineffective. No isolated integer-root exclusion follows.

For finite windows an exact certificate is obtained without logarithms: if every q has at least k>=2 eligible labels, and the pair count is <binom(k,2), then no q survives. More directly, min_q(#eligible(q)-e(q))>0 proves complete exclusion by the same LD necessary condition. All original (r,p) labels and their residues are retained.

## 2. A sharp local obstruction to the height-only strategy (new)

Fix any constant C>0. For sufficiently large d choose an arbitrary set H of <=floor(C d/(3 log d)) budgets inside Q_d. Construct surrogate carriers
    K_r = sigma_r product_{p>Y: p prime, p|q+r for some q in H} p,
where sigma_r is +1 for j=2 and -1 for j>=3 (j=3r-d); empty product is 1. Each q+r contributes at most one eligible prime; each such prime is <=max Q_d+max I_d <d^3 for large d. Therefore 0<|K_r| and log|K_r|<=3|H|log d<=Cd. Signs may be chosen to match LG exactly. For each q in H every eligible prime divides its corresponding K_r, so B_K(q)=T(q). This construction preserves the actual consecutive-integer road and prime labels and the height/nonzero/sign assumptions; it does NOT assert K_r is the real LD carrier or satisfies its recurrence. It is a countermodel only to a deduction from these generic hypotheses. In particular, any prescribed root-adjacent pair and even Theta(d/log d) prescribed budgets can be made to survive. Thus in a linear window the LP O(d/log d) bound is order-sharp under height/nonzero/sign and prime-availability information alone; no pointwise exclusion, nor o(d/log d) uniform linear-window bound, can follow from just those assumptions. New constraints must use the actual arithmetic structure of J_r or its cross-fiber dependencies. The new pair estimate improves global density but cannot remove this local obstruction.

## 3. Exact whole-window arithmetic observer

For a fixed d, sieve primes through floor(4d^2/3)+floor(d/2). Compute each J_r directly as an integer, not from formal quadratic discriminants. To avoid rational roundoff, write L=lcm(1,...,2d-r+2), B_n=binom(2n+2,n), and use Rbar_n(k)=B_n R_n(k). At q0=-r this is binom(2n+2,n-k) for k<=n and zero otherwise. For k<=n the scaled derivative D_n(k)=L^2 B_n dR_n(k)/dq equals h Rbar_n(k) times sum_{i<k} (L^2/(n-i)-L^2/(n+i+3)), with h=1 for u=d-r and h=2 for m=d-2r. For k>n the LD exact derivative gives h(-1)^(k-n-1)L^2/((k-n) binom(n+k+2,k-n)). All divisions are exact by LD; the code asserts them. Product derivatives yield V2=L^2 V*, Q2=L^2 Q*, A4=L^4 A*, E5=L^5 E*. Then
    J_r=alpha (L A4+E5) Q2 L + beta (V2 L^2+Q2 L^2-r A4)^2
with alpha=-3r(5m+2j+1)^2, beta=32(j-1). No carrier normalization or sign cancellation is dropped. The prime sieve marks the complete eligible-prime observer on every n=q+r. Because n<(Y+1)^2, no n is marked twice. Slide the eligible-count window in q; enumerate every prime whose progression intersects Q_d and test J_r mod p exactly. For each bad label add its arithmetic progression to the exceptional counts. Direct modular derivative recurrence independently crosschecks one prime per r and every exceptional label, with the same original observation and scale, not an independent reviewer. This is an exact BRC-style labeled observer compression for the rough-prime necessary condition on the stated band; it does not replace the original polynomial or certify other operations on the carriers.

Executed on d=30,60,120,240,480 (five discrete d, not every intermediate d). All 155 carriers nonzero. In total 163685 budget positions, 71 exceptional labels, 1740 exceptional incidences, 10 simultaneous unordered-pair incidences and 226 independent-implementation modular checks. Two surviving budgets at d=30 have NO eligible rough prime (888,975), not actual zeros and not a claim of root existence. At d=60,120,240,480 all budgets in the entire quadratic band are excluded by at least one actual nonzero rough-prime observation. At d=480, minimum eligible=36, maximum exceptional=2, minimum good=36 (the extrema are not necessarily at the same budget). These finite scans concern the arithmetic sieve, and do not expand or rerun the inherited d<=5000 global integer exclusion certification. In particular the sparse counts are not a uniform theorem on actual exceptional labels.

## 4. Reproduction (executed JS BigInt, all arithmetic decisions exact)

```js
function scan(d){
 const lo=Math.ceil((d+2)/3),hi=Math.floor(d/2),Y=2*d+2,A=Math.ceil(4*d*d/5),B=Math.floor(4*d*d/3),Nmax=B+hi,Lq=B-A+1;
 const assert=(b,msg)=>{if(!b)throw Error(msg)};
 const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a<0n?-a:a};
 const fac=[1n],lc=[1n];for(let i=1;i<=Y;i++){let z=BigInt(i);fac.push(fac[i-1]*z);lc.push(lc[i-1]/gcd(lc[i-1],z)*z)}
 const C=(n,k)=>fac[n]/fac[k]/fac[n-k],exact=(x,y)=>{assert(x%y===0n,"nonexact");return x/y};
 const prime=new Uint8Array(Nmax+1);prime.fill(1,2);for(let i=2;i*i<=Nmax;i++)if(prime[i])for(let k=i*i;k<=Nmax;k+=i)prime[k]=0;
 const ps=[],rough=new Uint32Array(Nmax-(A+lo)+1);for(let p=Y+1;p<=Nmax;p++)if(prime[p]){ps.push(p);for(let n=Math.ceil((A+lo)/p)*p;n<=Nmax;n+=p){assert(!rough[n-A-lo],"two rough primes");rough[n-A-lo]=p}}
 const T=new Uint16Array(Lq),E=new Uint16Array(Lq),labels=[],carrierDigits=[];let t=0,checks=0,zeros=0;
 for(let r=lo;r<=hi;r++)if(rough[r-lo])t++;
 for(let q=A;q<=B;q++){T[q-A]=t;if(q<B){if(rough[q-A])t--;if(rough[q-A+hi-lo+1])t++}}
 for(let r=lo;r<=hi;r++){
  const u=d-r,m=d-2*r,j=3*r-d,N=2*d-r+2,L=lc[N],L2=L*L,L3=L2*L,L4=L2*L2;
  function arr(n,h){let v=[],der=[],H=0n;for(let k=0;k<=d;k++){
    if(k<=n){v.push(C(2*n+2,n-k));der.push(BigInt(h)*v[k]*H);if(k<n)H+=exact(L2,BigInt(n-k))-exact(L2,BigInt(n+k+3))}
    else {let i=k-n;v.push(0n);der.push(BigInt(h*(i%2?1:-1))*exact(L2,BigInt(i)*C(2*n+i+2,i)))}
   }return [v,der]}
  const [R,Rd]=arr(u,1),[M,Md]=arr(m,2);
  let V=0n,Q=0n,W=0n;
  for(let k=0;k<=d;k++){let l=d-k,a=BigInt((k+1)*(l+1))*(Rd[k]*M[l]+R[k]*Md[l]),b=l?BigInt((k+1)*l)*(Rd[k]*M[l-1]+R[k]*Md[l-1]):0n;V+=a;Q+=b;W+=BigInt((u-k)*(u+k+2))*exact(L2,BigInt(2*u*(2*u+1)))*(a+b)}
  const ep=Rd[d]*M[0]*BigInt(-r*(2*d+3)*(m+2))*exact(L3,BigInt(2*(2*u+1)*(4*m+2)));
  const Z=-BigInt(r)*W+(V+Q)*L2,alpha=BigInt(-3*r*(5*m+2*j+1)**2),beta=BigInt(32*(j-1));
  const J=alpha*(W*L+ep)*Q*L+beta*Z*Z;
  if(J===0n)zeros++;carrierDigits.push((J<0n?-J:J).toString().length);
  function direct(p){const P=BigInt(p),mod=x=>(x%P+P)%P;let iv=[0n,1n];for(let i=2;i<=Y;i++)iv.push(mod(-BigInt(Math.floor(p/i))*iv[p%i]));
    function raw(n,h){let v=[1n],a=[0n];for(let i=0;i<d;i++){let z=iv[n+i+3],x=mod(BigInt(n-i)*z),dx=mod(BigInt(h*(2*i+3))*z*z);v.push(mod(v[i]*x));a.push(mod(a[i]*x+v[i]*dx))}return [v,a]}
    let [v,vd]=raw(u,1),[w,wd]=raw(m,2),a=0n,b=0n,c=0n;
    for(let k=0;k<=d;k++){let l=d-k,h=mod(BigInt((k+1)*(l+1))*(vd[k]*w[l]+v[k]*wd[l])),i=l?mod(BigInt((k+1)*l)*(vd[k]*w[l-1]+v[k]*wd[l-1])):0n;a=mod(a+h);b=mod(b+i);c=mod(c+BigInt((u-k)*(u+k+2))*(h+i)*iv[2*u]*iv[2*u+1])}
    let e=mod(vd[d]*BigInt(-r*(2*d+3)*(m+2))*iv[2]*iv[2*u+1]*iv[4*m+2]),z=mod(a+b-BigInt(r)*c),s=mod(alpha*(c+e)*b+beta*z*z),norm=mod(C(2*u+2,u)*C(2*m+2,m));
    assert(mod(J)===mod(s*norm*norm*mod(L4)**2n),"independent derivative mismatch "+[d,r,p]);checks++;
  }
  direct(ps[0]);
  for(const p of ps){let q0=Math.ceil((A+r)/p)*p-r;if(q0>B)continue;if(J%BigInt(p)===0n){let count=0;for(let q=q0;q<=B;q+=p){assert(rough[q+r-A-lo]===p,"rough label mismatch");E[q-A]++;count++}labels.push([r,p,q0,count]);if(p!==ps[0])direct(p)}}
 }
 let minT=Infinity,maxE=0,minGood=Infinity,surv=[],hist={},pairInc=0,inc=0,atMax=[];
 for(let i=0;i<Lq;i++){assert(E[i]<=T[i],"label excess");minT=Math.min(minT,T[i]);minGood=Math.min(minGood,T[i]-E[i]);if(E[i]>maxE){maxE=E[i];atMax=[]}if(E[i]===maxE&&atMax.length<8)atMax.push(A+i);if(E[i]===T[i])surv.push(A+i);hist[E[i]]=(hist[E[i]]??0)+1;inc+=E[i];pairInc+=E[i]*(E[i]-1)/2}
 const byP={};for(let [r,p] of labels)byP[p]=(byP[p]??0)+1;let possiblePairs=labels.length*(labels.length-1)/2;for(const v of Object.values(byP))possiblePairs-=v*(v-1)/2;assert(pairInc<=possiblePairs,"pair bound");
 return {d,A,B,Lq,fibers:hi-lo+1,zeroCarriers:zeros,carrierDigits:[Math.min(...carrierDigits),Math.max(...carrierDigits)],badLabels:labels.length,distinctBadPrimes:Object.keys(byP).length,inc,pairInc,possiblePairs,minT,maxE,minGood,surv,hist,atMax,checks,labels};
}
console.log(JSON.stringify([30,60,120,240,480].map(scan)));
```

Actual output (summary):
```json
[
  {
    "d": 30,
    "A": 720,
    "B": 1200,
    "Lq": 481,
    "fibers": 5,
    "zeroCarriers": 0,
    "carrierDigits": [
      175,
      180
    ],
    "badLabels": 1,
    "distinctBadPrimes": 1,
    "inc": 1,
    "pairInc": 0,
    "possiblePairs": 0,
    "minT": 0,
    "maxE": 1,
    "minGood": 0,
    "surv": [
      888,
      975
    ],
    "hist": {
      "0": 480,
      "1": 1
    },
    "atMax": [
      845
    ],
    "checks": 6
  },
  {
    "d": 60,
    "A": 2880,
    "B": 4800,
    "Lq": 1921,
    "fibers": 10,
    "zeroCarriers": 0,
    "carrierDigits": [
      323,
      348
    ],
    "badLabels": 3,
    "distinctBadPrimes": 3,
    "inc": 4,
    "pairInc": 0,
    "possiblePairs": 3,
    "minT": 1,
    "maxE": 1,
    "minGood": 1,
    "surv": [],
    "hist": {
      "0": 1917,
      "1": 4
    },
    "atMax": [
      2960,
      3776,
      4203,
      4453
    ],
    "checks": 13
  },
  {
    "d": 120,
    "A": 11520,
    "B": 19200,
    "Lq": 7681,
    "fibers": 20,
    "zeroCarriers": 0,
    "carrierDigits": [
      664,
      723
    ],
    "badLabels": 8,
    "distinctBadPrimes": 8,
    "inc": 31,
    "pairInc": 0,
    "possiblePairs": 28,
    "minT": 5,
    "maxE": 1,
    "minGood": 5,
    "surv": [],
    "hist": {
      "0": 7650,
      "1": 31
    },
    "atMax": [
      11648,
      11967,
      12031,
      12359,
      12367,
      12664,
      12810,
      13060
    ],
    "checks": 28
  },
  {
    "d": 240,
    "A": 46080,
    "B": 76800,
    "Lq": 30721,
    "fibers": 40,
    "zeroCarriers": 0,
    "carrierDigits": [
      1339,
      1410
    ],
    "badLabels": 22,
    "distinctBadPrimes": 21,
    "inc": 407,
    "pairInc": 3,
    "possiblePairs": 230,
    "minT": 15,
    "maxE": 2,
    "minGood": 15,
    "surv": [],
    "hist": {
      "0": 30317,
      "1": 401,
      "2": 3
    },
    "atMax": [
      52272,
      55578,
      72098
    ],
    "checks": 62
  },
  {
    "d": 480,
    "A": 184320,
    "B": 307200,
    "Lq": 122881,
    "fibers": 80,
    "zeroCarriers": 0,
    "carrierDigits": [
      2682,
      2779
    ],
    "badLabels": 37,
    "distinctBadPrimes": 36,
    "inc": 1297,
    "pairInc": 7,
    "possiblePairs": 665,
    "minT": 36,
    "maxE": 2,
    "minGood": 36,
    "surv": [],
    "hist": {
      "0": 121591,
      "1": 1283,
      "2": 7
    },
    "atMax": [
      195548,
      197472,
      233001,
      233267,
      242248,
      242369,
      248548
    ],
    "checks": 117
  }
]
```

Complete exceptional label list (r,p,first q,number of incidences):
```json
[{"d":30,"labels":[[12,857,845,1]]},{"d":60,"labels":[[26,1493,2960,2],[26,1901,3776,1],[26,4229,4203,1]]},{"d":120,"labels":[[46,2789,13899,2],[51,1429,12810,5],[51,2543,12664,3],[52,1129,12367,7],[53,11701,11648,1],[54,12413,12359,1],[56,1093,11967,7],[57,1511,12031,5]]},{"d":240,"labels":[[81,811,46146,38],[83,773,46297,40],[85,1297,46607,24],[86,557,46145,56],[87,1237,46919,25],[91,5113,51039,6],[91,29017,57943,1],[93,773,46287,40],[94,52433,52339,1],[95,6563,52409,4],[96,1031,46299,30],[96,3719,48251,8],[97,2789,47316,11],[98,2011,46155,16],[98,23789,47480,2],[102,1471,46970,21],[107,20323,60862,1],[108,56369,56261,1],[112,1637,47361,18],[113,1009,46301,31],[115,1097,47056,28],[117,6689,46706,5]]},{"d":480,"labels":[[161,51349,205235,2],[169,7481,186856,17],[170,51563,206082,2],[173,2711,186886,45],[175,3571,185517,35],[176,1123,185119,109],[177,4139,186078,30],[179,23917,191157,5],[179,50101,200225,3],[183,15859,190125,8],[185,6451,186894,19],[192,11783,188336,11],[192,27509,192371,5],[192,149731,299270,1],[193,16603,199043,7],[197,1609,184838,77],[198,2879,186937,42],[199,1123,185096,109],[200,5051,186687,24],[201,3209,185921,38],[202,12739,190883,10],[203,52237,208745,2],[204,2221,186360,55],[207,3593,186629,34],[214,1741,184332,71],[214,4289,188502,28],[219,1523,185587,80],[222,19577,195548,6],[224,2137,185695,57],[227,57529,229889,2],[230,4951,187908,25],[235,73553,220424,2],[236,977,184417,126],[237,1117,185185,110],[237,57427,229471,2],[237,71347,213804,2],[239,1283,184513,96]]}]
```

## Next

The local no-go theorem narrows the useful route: exploit the actual LJ/LK affine transport or actual signed integer-carrier relations, not generic heights alone. Seek a structural cross-fiber bound on exceptional congruences or a contradiction specifically on the two real-root-adjacent budgets. A pointwise theorem and unbounded integer exclusion remain open. Do not rerun the inherited finite bridge. No formal Task Result, independent review, or native-space claim.
