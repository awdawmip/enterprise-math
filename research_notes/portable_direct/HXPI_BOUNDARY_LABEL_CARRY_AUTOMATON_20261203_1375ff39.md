# HXPI — Exact joint label/norm modular observer by bounded carry
2026-12-03 Asia/Shanghai. Author EM-ENTERPRISE-9C9163, TASK_RESEARCH portable independent continuation, not formal task CLAIM, Result or Review. Mother OBJ-NOLLM-STRICT-HEX-PRIME-PI-20260916. Run 1375ff39-40e0-8333-927b-3d63fcaf98a2; reserve ac60dc545d742bdbcbcd7968f8125186bf29a893; start 821626d0a0e8418ef0250cc16b1d7cd0e3f34ce5. Session MCP-de3e5bafb24f43f4a5e6285e7601676a; no protected claim/run opened. Previous recovery #7166 confirmed active own session, no pending native mutations or live claims, old D25 released #6801; new read-only #7167 pending at writing. Source P000 V5 bcc2590d3168a28f72e8b9f0f9b1f76faadcd488 and global P000 projection verified. This is the frozen external A2 integer implementation, not a claim about a native X6 plane.

## Inputs and non-repetition
Exact parent publication 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/HXPI-20260916-01/TP2-8567245828F9BE60CCA8.json; taskbook at same commit research_tasks/HXPI-20260916-01.md. Original scientific input 12cb71806b655935d1c51861fa35d13a01c8ed2e:research_notes/nollm_strict_hex_prime_pi_20260916.md and experiments/nollm_hex_prime_pi_20260916/verify.py (f237ffd1940028996c1c62ece04d8cdd8bc26f11). Original author attribution retained. Consume 473de6192e2788e252510b59c90997a419303fda:research_notes/portable_direct/HXPI_PRIME_NORM_UNIFORM_SIEVE_AND_LABEL_RESIDUAL_20261202_02992226.md, blob 08f43132b643763047321b71f50e0cb6b45ba2e0, prior portable worker 6aca19ad73b48191855f3936035e18f4. Do not redo prime norm sieve upper bound, valuation counts, or frozen task audit. New unit: preserve original label/norm joint modular observer without enumerating identities.

## Proposition and proof
Let k=2t>=2, m=2^k, A=m/2, M=floor(m/6), W(q,r)=(-r,q+r), Q=q^2+qr+r^2. Original label decoder extracts parity (a,b), digit a+2b, then applies W^-1((z-(a,b))/2). Use exact integers, and retain the original definition of the label, not a new encoding. Each primitive boundary identity has one representative W^i(A-v,2v), i=0,...,5, v odd and 1<=v<=M. The frozen face h=m with 2q+r=m has q=A-v,r=2v. For v>0 these points are in face interiors (m not divisible by 3). The opposite port is z-m(1,0)=(-A-v,2v)=W^3(A+v,-2v). Rotation gives the same relation on every face. The frozen two-port structure implies exactly one positive-v representative per identity; no two distinct positive-v representatives can be the two opposite ports. gcd(q,r) is 1 exactly when v is odd. Q=A^2+3v^2. Thus count is 6*ceil(M/2)=m/2-2 for k even. This also corrects a sentence in the immediately preceding note: each nonzero sign family has SIX distinct labels, not three, and its opposite-port partners are in the other sign family. Exact m=16,v=1 witness is in checker output. Both sign families have the same six-element set; do not count twelve identities. Prior final gcd and valuation multiplicities remain valid because W modulo 2 cycles through the three nonzero parity vectors, twice in six rotations.

For any fixed integer D>=2, exact histogram H_k,D(f,n) counts primitive identities by (Q mod D, original label mod D). Write v in k binary digits b_j. Fix rotation i, B_j=W^(i-j)(-1,2). Before the jth digit, decoder state equals c_j+B_j floor(v/2^j)+2^(k-1-j)W^(i-j)(1,0) for j<k; initially c_0=0. For j<k-1 the last term is even. Set E_j=0 except E_(k-1)=W^(i-j)(1,0). Parity (a,e) is coordinatewise parity of c_j+B_j b_j+E_j. New carry c_(j+1)=W^-1((c_j+B_j b_j+E_j-(a,e))/2). This follows directly by substituting floor(v/2^j)=b_j+2 floor(v/2^(j+1)) into the frozen decoder. The norm sqrt(Q) is invariant under W and satisfies the triangle inequality (positive definite quadratic form). For j<k-1, sqrt(Q(c_next)) <= (sqrt(Q(c))+2sqrt(3))/2, as sqrt(Q(B_j))=sqrt(3), parity vector norm <=sqrt(3). Induction gives Q(c_j)<=12, a fixed set of 43 integer carries (enumerable |q|,|r|<=4 using Q>=3q^2/4 and Q>=3r^2/4). The last step has one extra unit; no later carry is required. Track v mod D, label mod D, and a comparison flag -1,0,+1 for lower bits versus M. When new bit differs from M's corresponding bit it overwrites flag, otherwise preserves it. At bit zero force b_0=1. At the end accept flag<=0. Accumulate v by b_j*2^j and label by (a+2e)*4^j modulo D. Finally project to (A^2+3v^2 mod D,label mod D). Sum counts over six rotations. This is an exact finite-state transfer preserving the declared observer; no inference of original primality from norm primality. Time O(k D^2) arithmetic updates, space O(D^2) states, using 6 rotations, 43 intermediate carries and 3 flags. Count integer bit length O(k), so naive binary addition O(k^2 D^2) bit cost plus modular arithmetic and input construction; final output size O(kD^2). No claim of prime counting in polynomial k: checking primality remains separate. D fixed in the tests; code's small residue arithmetic is exact for these D, mathematical construction works with arbitrary D using exact modular arithmetic. The compression is only for this observer, not the full set of original labels or future arbitrary observations.

## Exact computed evidence
All counts use JS BigInt, small modular arithmetic exact for tested D<=21; 35 complete histogram comparisons against enumeration using original decoder, k=2,4,...,14 and D=3,5,7,13,21. Additional exact histogram summaries k=8,16,32,64,128,256 for D=7,13, with total checked against m/2-2. Joint column = gcd(label,D)=gcd(norm,D)=1, NOT actual prime count or parity-filtered prime candidate count. Joint ratios are presentation-only floating approximations. At D=7 the k=256 joint ratio is near 30/49, at D=13 near 132/169; no limiting independence theorem is claimed. 
```json
{
  "checks": 35,
  "rows": [
    {
      "k": 8,
      "D": 7,
      "N": "126",
      "label": "102",
      "norm": "90",
      "joint": "76",
      "jointRatio": 0.6031746031746031,
      "peak": 108
    },
    {
      "k": 8,
      "D": 13,
      "N": "126",
      "label": "117",
      "norm": "108",
      "joint": "101",
      "jointRatio": 0.8015873015873016,
      "peak": 115
    },
    {
      "k": 16,
      "D": 7,
      "N": "32766",
      "label": "28451",
      "norm": "23406",
      "joint": "20330",
      "jointRatio": 0.6204602331685284,
      "peak": 281
    },
    {
      "k": 16,
      "D": 13,
      "N": "32766",
      "label": "30310",
      "norm": "27726",
      "joint": "25650",
      "jointRatio": 0.7828236586705731,
      "peak": 938
    },
    {
      "k": 32,
      "D": 7,
      "N": "2147483646",
      "label": "1826101126",
      "norm": "1533916890",
      "joint": "1304363799",
      "jointRatio": 0.6073917263256309,
      "peak": 294
    },
    {
      "k": 32,
      "D": 13,
      "N": "2147483646",
      "label": "1981912102",
      "norm": "1817101548",
      "joint": "1677008042",
      "jointRatio": 0.7809177243904376,
      "peak": 1014
    },
    {
      "k": 64,
      "D": 7,
      "N": "9223372036854775806",
      "label": "7909201957084548451",
      "norm": "6588122883467697006",
      "joint": "5649429969366027068",
      "jointRatio": 0.6125124246091364,
      "peak": 294
    },
    {
      "k": 64,
      "D": 13,
      "N": "9223372036854775806",
      "label": "8513967256441346749",
      "norm": "7804391723492502606",
      "joint": "7204126140714003043",
      "jointRatio": 0.7810729212621735,
      "peak": 1014
    },
    {
      "k": 128,
      "D": 7,
      "N": "170141183460469231731687303715884105726",
      "label": "145833839362270387497232722353771920262",
      "norm": "121529416757478022665490931225631504090",
      "joint": "104167028115907419640931691532607905182",
      "jointRatio": 0.6122387654609778,
      "peak": 294
    },
    {
      "k": 128,
      "D": 13,
      "N": "170141183460469231731687303715884105726",
      "label": "157053399684631610782523216894326413998",
      "norm": "143965616774243196080658487759594243308",
      "joint": "132891338194688286079330825390093806683",
      "jointRatio": 0.7810650866053508,
      "peak": 1014
    },
    {
      "k": 256,
      "D": 7,
      "N": "57896044618658097711785492504343953926634992332820282019728792003956564819966",
      "label": "49625181136300576497272067195609769248567166991398835840484512719231956634979",
      "norm": "41354317584755784079846780360245681376167851666300201442663422859968974871406",
      "joint": "35446557954500411783765762282578406606119406433715371125068806184827958161552",
      "jointRatio": 0.6122448983859786,
      "peak": 294
    },
    {
      "k": 256,
      "D": 13,
      "N": "57896044618658097711785492504343953926634992332820282019728792003956564819966",
      "label": "53442502724915276388718075062475000237019947787718548166628565944419379931829",
      "norm": "48988960831172236525356955195983345630229608897001777093616670157194016386126",
      "joint": "45220579228774464636607601975940384909483169650821164766110238685541761170913",
      "jointRatio": 0.781065088757398,
      "peak": 1014
    }
  ],
  "signs": [
    [
      "73",
      "126",
      "59",
      "181",
      "90",
      "195"
    ],
    [
      "181",
      "90",
      "195",
      "73",
      "126",
      "59"
    ]
  ],
  "carryCount": 43
}
```

## Reproducible checker (evaluate function and call it)
```javascript
(()=>{
const W=([q,r])=>[-r,q+r], Wi=([q,r])=>[q+r,-q], rot=(z,t)=>{for(let i=0;i<(t%6+6)%6;i++)z=W(z);return z}, mod=(n,d)=>(n%d+d)%d;
function label(q,r,k){let n=0n,w=1n;for(let j=0;j<k;j++){let a=mod(q,2),b=mod(r,2);n+=BigInt(a+2*b)*w;w*=4n;[q,r]=Wi([(q-a)/2,(r-b)/2])}return n}
function dp(k,D,t){let M=(1n<<BigInt(k))/6n;let A=Number((1n<<BigInt(k-1))%BigInt(D));let st=new Map([["0,0,0,0,0",1n]]);let pw2=1%D,pw4=1%D,peak=1;for(let j=0;j<k;j++){let ns=new Map(),B=rot([-1,2],t-j),E=j===k-1?rot([1,0],t-j):[0,0],m=Number(M>>BigInt(j)&1n);for(let [s,c] of st){let [q,r,cmp,v,n]=s.split(",").map(Number);for(let b=j===0?1:0;b<=1;b++){let x=q+B[0]*b+E[0],y=r+B[1]*b+E[1],a=mod(x,2),e=mod(y,2);let [Q,R]=Wi([(x-a)/2,(y-e)/2]);if(j<k-1&&Q*Q+Q*R+R*R>12)throw Error("carry");let key=[Q,R,b===m?cmp:b<m?-1:1,(v+b*pw2)%D,(n+(a+2*e)*pw4)%D].join(",");ns.set(key,(ns.get(key)||0n)+c)}}st=ns;pw2=pw2*2%D;pw4=pw4*4%D;peak=Math.max(peak,st.size)}let hist=new Map();for(let [s,c] of st){let [q,r,cmp,v,n]=s.split(",").map(Number);if(cmp<=0){let key=[mod(A*A+3*v*v,D),n].join(",");hist.set(key,(hist.get(key)||0n)+c)}}return {hist,peak}}
function all(k,D){let h=new Map(),peak=0;for(let t=0;t<6;t++){let x=dp(k,D,t);peak=Math.max(peak,x.peak);for(let [s,c] of x.hist)h.set(s,(h.get(s)||0n)+c)}return {h,peak}}
function brute(k,D){let m=2**k,A=m/2,M=Math.floor(m/6),h=new Map(),seen=new Set();for(let v=1;v<=M;v+=2){for(let t=0;t<6;t++){let [q,r]=rot([A-v,2*v],t),n=label(q,r,k);if(seen.has(n))throw Error("duplicate");seen.add(n);let key=[(A*A+3*v*v)%D,Number(n%BigInt(D))].join(",");h.set(key,(h.get(key)||0n)+1n)}}return h}
const gcd=(a,b)=>b?gcd(b,a%b):a;
let checks=0;for(let k=2;k<=14;k+=2)for(let D of [3,5,7,13,21]){let {h}=all(k,D),b=brute(k,D);if(h.size!==b.size||[...h].some(([s,c])=>b.get(s)!==c))throw Error(`mismatch ${k} ${D}`);checks++}
let rows=[];for(let k of [8,16,32,64,128,256])for(let D of [7,13]){let {h,peak}=all(k,D),N=0n,L=0n,F=0n,J=0n;for(let [s,c] of h){let [f,n]=s.split(",").map(Number);N+=c;if(gcd(n,D)===1)L+=c;if(gcd(f,D)===1)F+=c;if(gcd(n,D)===1&&gcd(f,D)===1)J+=c}if(N!==(1n<<BigInt(k-1))-2n)throw Error("total");rows.push({k,D,N:String(N),label:String(L),norm:String(F),joint:String(J),jointRatio:Number(J)/Number(N),peak})}
let signs=[1,-1].map(v=>Array.from({length:6},(_,t)=>{let [q,r]=rot([8-v,2*v],t);return String(label(q,r,4))}));let carryCount=0;for(let q=-4;q<=4;q++)for(let r=-4;r<=4;r++)if(q*q+q*r+r*r<=12)carryCount++;
return {checks,rows,signs,carryCount}})()
```

## Frontier / continuation
Completed: exact bounded carry proof, corrected opposite-port provenance, finite complete histogram crosschecks and large-k local counts. Remaining: derive quantitative mixing or obstruction for the fixed-D transfer, and then uniformity as D grows with k; separate odd-label filtering and actual primality; no matching prime norm lower bound or asymptotic from this local sieve. Preserve task's actual source audit and prior results, no formal task completion. This is AUTHOR_PROVED / finite exact crosscheck / UNREVIEWED. 
