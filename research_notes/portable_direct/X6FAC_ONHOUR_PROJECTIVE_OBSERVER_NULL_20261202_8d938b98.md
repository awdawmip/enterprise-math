# X6 factor layer — exact projective observer count, null calibration, and power-invariant block observers

Status: PORTABLE / AUTHOR_PROVED + EXACT AUTHOR_CHECKED / UNREVIEWED / NOT_ADMITTED. 2026-12-02 Hong Kong. Researcher EM-ENTERPRISE-9C9163, existing Activity RA-629C868A22A736334628BEFA. No formal Task claim, Result, review, native BRC execution or P000 promotion. Parent OBJ-X6-FACTOR-LAYER-20260906; reserved task locator X6-FAC-AUDIT-20260909 / TP2-A791A4490CC57388583C is context only.

## Exact source and non-repetition
- Frozen science 84ccdcba0525155be29e8a0f89a4b05885e76686:research_notes/20260906T122500+0800-x6-layer-frobenius-multiresolution-progress.md, blob b5154af019d4f7d437341562e4b22b0b2d327304, sections 9–12. Retain quotient map, total cyclotomic degree, finite claims and current generic negative verdict.
- Taskbook blob d8550bd3eaeec5ab23d805f45936ad900bbc9883, publication record blob 241c19b5febc7d480e11c108d8812d685cfa8356. Source handoff 5c5a4cef5223da4b40ab48bc0f9fb89f7300c319:research_artifacts/mcp/X6-FAC-AUDIT-20260909/MCP-c618a61189764f23846a391a08518a1a/4d86c67ec5e92bcea603/_checkpoint.json and X6_FAC_SMALL_96_PREFLIGHT_20261117.md (836f45ee4ea29ec5e2c701952f1e2d66fdf0afc8), x6_fac_finite_audit_summary.json (52842604cac6bf2302f8bd3dcb99da710129e1b1). Prior author EM-EMF6D046-5A2844. Consume 96 small trials and 16 baselines, not rerun or claim independent review of them. Their scale extrapolation remains open.
- #7120 recovery confirmed no own pending mutations, runs or unopened claims; same original session MCP-de3e5bafb24f43f4a5e6285e7601676a, prior contribution EM-DIRECT-B63A06. #7119 old read remains WAITING_RESOURCE and is not a mutation. #7121 exact continuation queued at time of reading. Native public read original onhour-8d938b98-x6fac-readonly-observe SUCCEEDED at 17:07:18Z, observed NEEDS_DISPATCH/HANDOFF_READY, actor=null, claim_id=null, prior owner released; source f8236b1994afbbdd1fed2c401b79f5989f220af8. No authority claimed from this read. Independent nonoverwriting portable research under docs/PORTABLE_RESEARCH_PROTOCOL.md and docs/RESEARCH_CONSOLE_FALLBACK.md; no original RETURN.md write. Budget reserve immutable f8236b1994afbbdd1fed2c401b79f5989f220af8, start 5e02dd5cdfdb80bd266a27c306245937a1e23a62.
- Global canonical snapshot 275227afda80da380aa8da9cb3e30a3dd0cf8fe6; P000 V4 projection checked against blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc. Source foundation package read e187042f8b16f974c962609b9c69c457e6a84a02, applicable ACTIVE worldview and typed constraints unchanged. This is the external cyclic arithmetic observer of the frozen note, not an execution of the native physical X6 carrier or BRC–Shor. Retain signed integer rows, branch indices and multiplicities; do not infer original path provenance from coefficient state.

## 1. Exact observer projective census
Let N=pq, distinct primes p,q, gcd(N,R)=1. Work over A=(Z/NZ)[x]/(x^R-1). Fine state c=(c_0,...,c_{R-1}) retained exactly. Each divisor observer (r,j), r|R, 0<=j<r, is the integer row a_k=1_{k=j mod r}; each cyclotomic observer (d,j), d|R, 0<=j<phi(d), is b_k=[x^j](x^k mod Phi_d). Rows are retained signed, not absolute mass. A proper gcd witness is exactly XOR of zero flags in F_p and F_q. Define sigma(R)=sum_{r|R} r.

Claim: for each field F_l with l not dividing R, the divisor family has exactly sigma(R) distinct nonzero projective rows; the full cyclotomic family has R; their only cross-family proportionality is the all-ones row (r=1,d=1). Consequently the combined family has exactly M=sigma(R)+R-1 distinct projective rows in each characteristic and exactly the same duplicate relation in the two characteristics. One can omit precisely the repeated observer without losing any gcd witness; no other pair has identical zero hyperplane over either field.

Proof: divisor supports are nonempty distinct congruence classes (cardinality R/r distinguishes different r), so their binary rows cannot be proportional unless identical. Since l does not divide R, x^R-1 is squarefree in F_l[x], and the reduced Phi_d are monic pairwise coprime; Chinese remainder therefore makes the R cyclotomic coordinate rows a basis of the dual of F_l^R. In particular they are nonzero and pairwise nonproportional. A divisor row on the all-ones vector evaluates to R/r, nonzero modulo l. For d>1, sum_{k=0}^{R-1}x^k is divisible by Phi_d over Z[x], so every cyclotomic row from d>1 evaluates to zero on that vector. This separates those rows from every divisor row. For d=1 the sole coordinate evaluates at x=1 and is the all-ones row, identical to r=1. The result includes R=1. If gcd(N,R)>1, the simple gcd may itself give a proper factor; the theorem makes no assertion for that case.

## 2. Exact null model, not an actual Frobenius hit-rate theorem
Take c uniformly from (Z/NZ)^R, independent CRT components. For each distinct projective row a let I_a indicate a proper gcd witness. Then t=E I_a=1/p+1/q-2/(pq). For distinct rows, the pair of dot products is uniform in F_l^2 for each characteristic because the two rows are linearly independent. Since the CRT components are independent, I_a,I_b are independent in pairs. Higher independence is not asserted. Thus S=sum I_a has E S=M t and E S^2=M t+M(M-1)t^2. The probability H=P(S>0) obeys the exact rational bounds
max(0, M t - binom(M,2)t^2, M t/(1+(M-1)t)) <= H <= min(1,M t).
Proof: union and two-term Bonferroni; Cauchy-Schwarz on S times 1_{S>0}. Same formulas apply to all divisor rows with M=sigma(R). For the fine basis or the full cyclotomic basis alone there is full independence under this null, and H=1-(1-t)^R exactly. Combined higher-order dependence can be evaluated from characteristic-specific zero masks; P(no witness)=sum_{mask} P_p(mask)P_q(mask), not a product over M rows. Added cyclotomic observations contribute exactly (R-1)t to expected witness count, not a theorem of improved actual success rate.

Null scale obstruction: with p<=q, t<=2/p and sigma(R)/R=sum_{d|R}1/d<=1+log R. Thus any constant null success >=epsilon>0 requires R(2+log R)>=epsilon p/2. In particular R=Omega(p/log p) for p growing (if R>p trivial; otherwise replace log R by log p). This is rigorous for uniform c only; actual f^N cyclic vectors are not proved uniform. It cannot establish the actual R~p scale wall, but is a calibrated baseline for comparing equal observer counts instead of crediting an expanded family as extra information. For a fixed vector c nonzero modulo each prime, independently uniform random rows in (Z/NZ)^R give the same t and independent trials; this is a different null (random rows, fixed input), not a claim that the structured rows are jointly independent.

## 3. Power-invariant block and rank observations
For any r|R divisor quotient, or d|R cyclotomic quotient g=Phi_d, let B_l=F_l[x]/g, using g=x^r-1 for divisor quotients. Because l does not divide R, g is squarefree; B_l is a product of finite fields. For any f,h in B_l and positive integer e, f^e has exactly the same zero field-component support as f. In particular h f^e=0 iff h f=0, and the ideals (f^e)=(f), and multiplication maps have the same kernel, image, and rank. Proof componentwise in fields; nonzero elements are units. Therefore for squarefree N=pq, gcd(N, all coefficients of h f^e mod g) equals gcd(N, all coefficients of h f mod g): each prime divides the gcd iff its entire block is zero. The same conclusion holds for gcd(N, all k-by-k minors of the multiplication matrix M_{f^e}) vs M_f for any k>=1 within dimension, because the prime divides all minors iff rank<k. This concerns the complete determinantal ideal, not a selected individual minor. At x=1 or x=-1 (when d=2 divides R), the one-dimensional observer is therefore redundant with gcd(N,f(±1)) before exponentiation. Whole-block annihilation and rank differences cannot acquire new factor information by powering in this separable quotient. Individual coordinate zero patterns can change, so the actual coefficientwise witness mechanism survives this obstruction. No complexity gain is asserted for computing all minors; the rank statement is a structural equivalence.

## 4. Actual author-side exact checks
The attached inlined JS was executed in the code-mode V8 using BigInt for integer polynomials, CRT zero masks, gcd and modular rank. It does not use unknown factors to choose observers for an actual factoring query; the p,q are public synthetic calibration parameters, not blind production factors. No original 96/16 trials are repeated. The source task's real finite success-rate reproduction and end-to-end benchmark remain unfinished. Counts: 362 field/width census cases R<=64 (30,145 raw rows), 512 synthetic cyclic seed vectors on eight widths (1,024 modular multiplication-rank comparisons; 6,912 block zero checks), three complete uniform null zero-mask enumerations and 24 additional larger-width rational calibration rows. The finite tests check the exact statements; proofs above are general. Decimal columns are presentation only; fractions and counts are exact. Full output and replay below.

## 5. Continuation
Keep all prior authors' artifacts, 96/16 finite data, exact quotient/CRT proofs and historical scale verdict; do not relabel the new null as original reproduction. Next: on lawful allocation and exact continuation, take the actual blind Frobenius seed/semiprime data and compare matched width and distinct observer budget to this null, separate near-factor clusters, use confidence intervals with fixed seed selection, and charge exponentiation, projection, gcd, preprocessing and bit costs; preserve actual native task and owner gates. No current claim or open native run to release for this independent unit. Pending #7121 read must be consumed under original ID; #7119 old read likewise. No new formal Result. Save only this non-overwriting proof/checker/output; Activity and budget finish follow separate readback.
 
### Executed checker (body for new Function; no IO)
```javascript
function divs(n){return Array.from({length:n},(_,i)=>i+1).filter(i=>n%i===0)}
function polys(R){let ps={};for(const d of divs(R)){let a=Array(d+1).fill(0n);a[0]=-1n;a[d]=1n;for(const e of divs(d).filter(e=>e<d)){let b=ps[e],k=b.length-1,out=Array(a.length-k).fill(0n);for(let i=a.length-1;i>=k;i--){let t=a[i];out[i-k]=t;for(let j=0;j<=k;j++)a[i-k+j]-=t*b[j]}if(a.some(x=>x!==0n))throw Error("division");a=out}ps[d]=a}return ps}
function rows(R){let rr=[],ps=polys(R),dim=0;for(let d of divs(R)){for(let j=0;j<d;j++)rr.push({kind:"div",d,j,a:Array.from({length:R},(_,k)=>BigInt(k%d===j))});let g=ps[d],m=g.length-1,v=Array(m).fill(0n),z=Array.from({length:m},(_,j)=>({kind:"cyc",d,j,a:[]}));dim+=m;v[0]=1n;for(let k=0;k<R;k++){for(let j=0;j<m;j++)z[j].a.push(v[j]);let t=v[m-1];v=[0n,...v.slice(0,m-1)].map((u,j)=>u-t*g[j])}if(v[0]!==1n||v.slice(1).some(x=>x!==0n))throw Error("cycle");rr.push(...z)}if(dim!==R)throw Error("dim");return rr}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a<0n?-a:a}
function mod(x,p){return(x%p+p)%p}
function prime(p){if(p<2n)return false;for(let k=2n;k*k<=p;k++)if(p%k===0n)return false;return true}
function nextPrime(p){while(!prime(p))p++;return p}
function inv(x,p){let a=p,b=x,u=0n,v=1n;while(b){let q=a/b;[a,b]=[b,a%b];[u,v]=[v,u-q*v]}if(a!==1n)throw Error("unit");return mod(u,p)}
function key(a,p){let b=a.map(x=>mod(x,p)),x=b.find(x=>x!==0n);if(x===undefined)throw Error("zero row");let z=inv(x,p);return b.map(t=>mod(t*z,p)).join(",")}
function dot(a,b,p){return mod(a.reduce((s,x,i)=>s+x*b[i],0n),p)}
function mul(a,b,N){let c=Array(a.length).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<a.length;j++)c[(i+j)%a.length]+=a[i]*b[j];return c.map(x=>mod(x,N))}
function pow(a,N){let e=N,b=a,c=Array(a.length).fill(0n);c[0]=1n;while(e){if(e&1n)c=mul(c,b,N);e>>=1n;if(e)b=mul(b,b,N)}return c}
function rank(a,p){let R=a.length,A=Array.from({length:R},(_,i)=>Array.from({length:R},(_,j)=>mod(a[(i-j+R)%R],p))),k=0;for(let j=0;j<R;j++){let i=k;while(i<R&&A[i][j]===0n)i++;if(i===R)continue;[A[k],A[i]]=[A[i],A[k]];let u=inv(A[k][j],p);for(let l=j;l<R;l++)A[k][l]=mod(A[k][l]*u,p);for(let i=k+1;i<R;i++){let t=A[i][j];for(let l=j;l<R;l++)A[i][l]=mod(A[i][l]-t*A[k][l],p)}k++;}return k}
function allZeroByBlock(rr,c,p){let m=new Map;for(let row of rr){let k=row.kind+":"+row.d;m.set(k,(m.get(k)??true)&&dot(row.a,c,p)===0n)}return [...m.values()]}
function exactMasks(rr,R,p){let count=new Map(),P=Number(p),n=P**R;for(let k=0;k<n;k++){let j=k,a=[];for(let i=0;i<R;i++){a.push(BigInt(j%P));j=Math.floor(j/P)}let mask=0n;for(let i=0;i<rr.length;i++)if(dot(rr[i].a,a,p)===0n)mask|=1n<<BigInt(i);count.set(mask,(count.get(mask)||0n)+1n)}return count}
let cert=[],rankChecks=0,blockChecks=0,vectorChecks=0,maskTests=[],table=[];
for(let R of [2,3,4,5,6,8,10,12]){let rr=rows(R);let p=nextPrime(BigInt(R+1)),q=nextPrime(p+2n),N=p*q;for(let z=0;z<64;z++){let a=Array.from({length:R},(_,i)=>mod(BigInt((z+1)*(i+3)*(i+7)+z*z+17*i*i),N));if(z%7===0)a.fill(0n);if(z%5===0)a[0]=p;let b=pow(a,N);for(let l of [p,q]){if(rank(a,l)!==rank(b,l))throw Error("rank mismatch");rankChecks++;let A=allZeroByBlock(rr,a,l),B=allZeroByBlock(rr,b,l);if(A.some((v,i)=>v!==B[i]))throw Error("block mismatch");blockChecks+=A.length}vectorChecks++}}
for(let R of [2,3,4]){let p=nextPrime(BigInt(R+1)),q=nextPrime(p+2n),N=p*q,rr=rows(R);let map=new Map;for(let row of rr)map.set(key(row.a,p)+"|"+key(row.a,q),row);rr=[...map.values()];let M=BigInt(rr.length),a=exactMasks(rr,R,p),b=exactMasks(rr,R,q);let pairs=0n;for(let [mask,n]of a)pairs+=n*(b.get(mask)||0n);let den=N**BigInt(R),hit=den-pairs;let tn=p+q-2n,meanNum=M*tn,DD=N*N,low1=meanNum*N-M*(M-1n)/2n*tn*tn,low2Num=meanNum*meanNum,low2Den=meanNum*N+M*(M-1n)*tn*tn;if(hit*N>meanNum*den||hit*DD<low1*den||hit*low2Den<low2Num*den)throw Error("bound");maskTests.push({R,p:String(p),q:String(q),M:String(M),hit:String(hit),total:String(den),distinctMasks:[a.size,b.size]})}
for(let R=1;R<=64;R++){let rr=rows(R);for(let p of [2n,3n,5n,7n,11n,13n,17n]){if(BigInt(R)%p===0n)continue;let k=new Set(rr.map(row=>key(row.a,p)));let expected=divs(R).reduce((a,b)=>a+b,0)+R-1;if(k.size!==expected)throw Error("duplicate");cert.push([R,Number(p),rr.length,k.size])}}
function frac(a,b){let g=gcd(a,b);return(a/g)+"/"+(b/g)}
for(let R of [120,180,240,360])for(let [p0,q0]of [[2600n,5000n],[26044n,33000n],[128589n,150000n]]){let p=nextPrime(p0),q=nextPrime(q0),N=p*q,t=p+q-2n,rr=rows(R);for(let mode of ["div","combined"]){let a=rr.filter(row=>mode==="combined"||row.kind==="div");let M=BigInt(new Set(a.map(row=>key(row.a,p))).size),nq=new Set(a.map(row=>key(row.a,q))).size;if(M!==BigInt(nq)||M!==BigInt(divs(R).reduce((s,d)=>s+d,0)+(mode==="combined"?R-1:0)))throw Error("row count");let D=N*N,mu=M*t*N,pair=M*(M-1n)/2n*t*t,lo1=mu-pair,lo2n=mu*mu,lo2d=D*(mu+2n*pair);table.push({R,p:String(p),q:String(q),mode,raw:a.length,M:String(M),expect:frac(mu,D),bonferroni:frac(lo1,D),secondMoment:frac(lo2n,lo2d),lower:Math.max(0,Number(lo1)/Number(D),Number(lo2n)/Number(lo2d)),upper:Math.min(1,Number(mu)/Number(D))})}}
return {vectorChecks,rankChecks,blockChecks,maskTests,projectiveChecks:cert.length,projectiveRows:cert.reduce((s,x)=>s+x[2],0),maxR:64,table}
```

### Actual output
```json
{
  "vectorChecks": 512,
  "rankChecks": 1024,
  "blockChecks": 6912,
  "maskTests": [
    {
      "R": 2,
      "p": "3",
      "q": "5",
      "M": "4",
      "hit": "192",
      "total": "225",
      "distinctMasks": [
        5,
        6
      ]
    },
    {
      "R": 3,
      "p": "5",
      "q": "7",
      "M": "6",
      "hit": "37186",
      "total": "42875",
      "distinctMasks": [
        19,
        19
      ]
    },
    {
      "R": 4,
      "p": "5",
      "q": "7",
      "M": "10",
      "hit": "1457760",
      "total": "1500625",
      "distinctMasks": [
        68,
        68
      ]
    }
  ],
  "projectiveChecks": 362,
  "projectiveRows": 30145,
  "maxR": 64,
  "table": [
    {
      "R": 120,
      "p": "2609",
      "q": "5003",
      "mode": "div",
      "raw": 360,
      "M": "360",
      "expect": "2739600/13052827",
      "bonferroni": "32017244947200/170376292691929",
      "secondMoment": "2739600/15784817",
      "lower": 0.18792077489966835,
      "upper": 0.209885567318099
    },
    {
      "R": 120,
      "p": "2609",
      "q": "5003",
      "mode": "combined",
      "raw": 480,
      "M": "479",
      "expect": "3645190/13052827",
      "bonferroni": "40950199332030/170376292691929",
      "secondMoment": "3645190/16690407",
      "lower": 0.24035151067687174,
      "upper": 0.27926440762602617
    },
    {
      "R": 120,
      "p": "26053",
      "q": "33013",
      "mode": "div",
      "raw": 360,
      "M": "360",
      "expect": "21263040/860087689",
      "bonferroni": "18062648439791040/739750832769360721",
      "secondMoment": "4252608/176258333",
      "lower": 0.0244172059559176,
      "upper": 0.024721944369093276
    },
    {
      "R": 120,
      "p": "26053",
      "q": "33013",
      "mode": "combined",
      "raw": 480,
      "M": "479",
      "expect": "28291656/860087689",
      "bonferroni": "23933931636596808/739750832769360721",
      "secondMoment": "28291656/888320281",
      "lower": 0.03235404487075302,
      "upper": 0.03289392042443244
    },
    {
      "R": 120,
      "p": "128591",
      "q": "150001",
      "mode": "div",
      "raw": 360,
      "M": "360",
      "expect": "100292400/19288778591",
      "bonferroni": "1929502585440986400/372056979532619945281",
      "secondMoment": "100292400/19388792401",
      "lower": 0.005186040557187875,
      "upper": 0.005199520515352676
    },
    {
      "R": 120,
      "p": "128591",
      "q": "150001",
      "mode": "combined",
      "raw": 480,
      "M": "479",
      "expect": "133444610/19288778591",
      "bonferroni": "2565098392650268410/372056979532619945281",
      "secondMoment": "133444610/19421944611",
      "lower": 0.006894369770653298,
      "upper": 0.006918250907927588
    },
    {
      "R": 180,
      "p": "2609",
      "q": "5003",
      "mode": "div",
      "raw": 546,
      "M": "546",
      "expect": "4155060/13052827",
      "bonferroni": "45618827556120/170376292691929",
      "secondMoment": "4155060/17200277",
      "lower": 0.26775337598527893,
      "upper": 0.31832644376578345
    },
    {
      "R": 180,
      "p": "2609",
      "q": "5003",
      "mode": "combined",
      "raw": 726,
      "M": "725",
      "expect": "5517250/13052827",
      "bonferroni": "56816679120750/170376292691929",
      "secondMoment": "5517250/18562467",
      "lower": 0.3334776113686473,
      "upper": 0.42268621196006045
    },
    {
      "R": 180,
      "p": "26053",
      "q": "33013",
      "mode": "div",
      "raw": 546,
      "M": "546",
      "expect": "32248944/860087689",
      "bonferroni": "27217874898907056/739750832769360721",
      "secondMoment": "32248944/892277569",
      "lower": 0.036793300788879324,
      "upper": 0.03749494895979147
    },
    {
      "R": 180,
      "p": "26053",
      "q": "33013",
      "mode": "combined",
      "raw": 726,
      "M": "725",
      "expect": "42821400/860087689",
      "bonferroni": "35914587418349400/739750832769360721",
      "secondMoment": "1712856/36114001",
      "lower": 0.04854957348800557,
      "upper": 0.04978724907664618
    },
    {
      "R": 180,
      "p": "128591",
      "q": "150001",
      "mode": "div",
      "raw": 546,
      "M": "546",
      "expect": "152110140/19288778591",
      "bonferroni": "2922471252742554240/372056979532619945281",
      "secondMoment": "152110140/19440610141",
      "lower": 0.007854902376549362,
      "upper": 0.007885939448284892
    },
    {
      "R": 180,
      "p": "128591",
      "q": "150001",
      "mode": "combined",
      "raw": 726,
      "M": "725",
      "expect": "201977750/19288778591",
      "bonferroni": "3875534728801505250/372056979532619945281",
      "secondMoment": "201977750/19490477751",
      "lower": 0.0104165086048647,
      "upper": 0.010471256593418583
    },
    {
      "R": 240,
      "p": "2609",
      "q": "5003",
      "mode": "div",
      "raw": 744,
      "M": "744",
      "expect": "5661840/13052827",
      "bonferroni": "57896345230080/170376292691929",
      "secondMoment": "5661840/18707057",
      "lower": 0.3398145617287671,
      "upper": 0.4337635057907379
    },
    {
      "R": 240,
      "p": "2609",
      "q": "5003",
      "mode": "combined",
      "raw": 984,
      "M": "983",
      "expect": "7480630/13052827",
      "bonferroni": "69691920439710/170376292691929",
      "secondMoment": "7480630/20525847",
      "lower": 0.4090470530763663,
      "upper": 0.5731042018713647
    },
    {
      "R": 240,
      "p": "26053",
      "q": "33013",
      "mode": "div",
      "raw": 744,
      "M": "744",
      "expect": "43943616/860087689",
      "bonferroni": "36831140181033408/739750832769360721",
      "secondMoment": "43943616/903972241",
      "lower": 0.049788575489872554,
      "upper": 0.05109201836279277
    },
    {
      "R": 240,
      "p": "26053",
      "q": "33013",
      "mode": "combined",
      "raw": 984,
      "M": "983",
      "expect": "58059912/860087689",
      "bonferroni": "48252853470220680/739750832769360721",
      "secondMoment": "58059912/918088537",
      "lower": 0.06522852200054899,
      "upper": 0.06750464254116303
    },
    {
      "R": 240,
      "p": "128591",
      "q": "150001",
      "mode": "div",
      "raw": 744,
      "M": "744",
      "expect": "207270960/19288778591",
      "bonferroni": "3976551902162729760/372056979532619945281",
      "secondMoment": "207270960/19495770961",
      "lower": 0.010688018558765102,
      "upper": 0.010745675731728865
    },
    {
      "R": 240,
      "p": "128591",
      "q": "150001",
      "mode": "combined",
      "raw": 984,
      "M": "983",
      "expect": "273853970/19288778591",
      "bonferroni": "5244848741642726970/372056979532619945281",
      "secondMoment": "273853970/19562353971",
      "lower": 0.014096896524374668,
      "upper": 0.014197579629421336
    },
    {
      "R": 360,
      "p": "2609",
      "q": "5003",
      "mode": "div",
      "raw": 1170,
      "M": "1170",
      "expect": "8903700/13052827",
      "bonferroni": "76614397493400/170376292691929",
      "secondMoment": "8903700/21948917",
      "lower": 0.44967757123306246,
      "upper": 0.6821280937838217
    },
    {
      "R": 360,
      "p": "2609",
      "q": "5003",
      "mode": "combined",
      "raw": 1530,
      "M": "1529",
      "expect": "11635690/13052827",
      "bonferroni": "84228281508030/170376292691929",
      "secondMoment": "11635690/24680907",
      "lower": 0.494366206572706,
      "upper": 0.8914306456371481
    },
    {
      "R": 360,
      "p": "26053",
      "q": "33013",
      "mode": "div",
      "raw": 1170,
      "M": "1170",
      "expect": "69104880/860087689",
      "bonferroni": "57050555123231280/739750832769360721",
      "secondMoment": "13820976/185826701",
      "lower": 0.07712131246903034,
      "upper": 0.08034631919955315
    },
    {
      "R": 360,
      "p": "26053",
      "q": "33013",
      "mode": "combined",
      "raw": 1530,
      "M": "1529",
      "expect": "90308856/860087689",
      "bonferroni": "73598357518394808/739750832769360721",
      "secondMoment": "90308856/950337481",
      "lower": 0.09949073966279844,
      "upper": 0.1049995915009545
    },
    {
      "R": 360,
      "p": "128591",
      "q": "150001",
      "mode": "div",
      "raw": 1170,
      "M": "1170",
      "expect": "325950300/19288778591",
      "bonferroni": "6234106772582020800/372056979532619945281",
      "secondMoment": "325950300/19614450301",
      "lower": 0.01675578504242372,
      "upper": 0.016898441674896198
    },
    {
      "R": 360,
      "p": "128591",
      "q": "150001",
      "mode": "combined",
      "raw": 1530,
      "M": "1529",
      "expect": "425964110/19288778591",
      "bonferroni": "8125664028669025410/372056979532619945281",
      "secondMoment": "425964110/19714464111",
      "lower": 0.02183983764765421,
      "upper": 0.02208351907770623
    }
  ]
}
```
