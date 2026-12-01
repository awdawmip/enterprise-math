# R284MZ — Short-gap resultant exclusion and full-band extension through d=5303

2026-12-01. Author proof and exact modular calculation, NOT_REVIEWED. Classical auxiliary signed arithmetic in MY's declared observer scope, not native X6 or BRC-Shor attribution. Own registration r1-20261124-0256-r284gd-session-v1 SUCCEEDED; MCP-8cd6c4fa26b9459d923ff73ba0082220 / EM-DIRECT-0C386E / TASK_RESEARCH / RA-B82240E8488EF5A1DA5186C4. Original owner read r1-20261201-1102-owner-leased-read SUCCEEDED; as_of 2026-12-01T03:03:49.464945Z, 552 tasks, no LEASED, execution_authorized=false. No formal task mutation. Global canonical entry snapshot 6ec6265658516b0a89a88a6b1ff4bd247c60a967; P000 V4 projection checked against canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, Source V5 and companion/worldview/portable rules read.

Frozen predecessor MY@e9e165e6f4e4c92fd148916ee97a7f80285ba816:research_notes/portable_direct/R284MY_CONTIGUOUS_LABEL_MOMENT_TRANSFER_AND_FULL_BAND_5300_20261201.md (blob 5eaeda2d7f539ec2bf804ac88c9aba487a900574), retaining MY's MW/MP and earlier pins. MX@a8d07abdad35fd05e491229c19a4befc439586be is also read for local collision certificates. We do not replace the original root-band reduction. The result below concerns bad labels F=0 mod p, not the count of actual roots.

## 1. Resultant theorem for short gaps

Work in the ordinary auxiliary finite field. At fixed d,p, legal r in MY's interval, put m=d-2r, h=2d+2-p-r, u=d-r, lambda=r-h-2m-2. When the six pivots lambda+j (0<=j<=5) are units, the exact MY moment reconstruction defines a formal polynomial f_r(x) of degree at most two, equal to F at the actual scalar X0(r)=x. The six-moment transfer defines t_r(x)=alpha_r x+beta_r at every regular position having a legal successor. For a gap s>=1, compose these affine maps in order, T_{r,s}=t_{r+s-1} ... t_r. When every position from r through r+s is regular, two true zero labels imply
 f_r(x)=0 and f_{r+s}(T_{r,s}(x))=0
 at one common actual x. For two padded quadratic polynomials ax^2+bx+c and Ax^2+Bx+C their degree-(2,2) Sylvester determinant is
 (aC-cA)^2-(aB-bA)(bC-cB).
A common finite root forces this determinant to vanish even when a leading coefficient vanishes; the converse may fail in degenerate degree cases. Thus nonzero resultant excludes a simultaneous zero without computing the actual scalar. This statement retains the actual transfer and is not an independence assumption.

## 2. Uniform algebraic degree bound and specialization

Replace h by 2d+2-r (equivalent modulo p), and regard d,r,x as indeterminates over Z. All following degrees count d,r only. Set L_j=product_{i=0}^{j-1}(lambda+i), L_0=1. The triangular MY recurrence gives X_j=N_j/L_j with N_j affine in x and degree <=2j: the coefficients of its degree-(j+1) polynomial have parameter degree <=2; clearing to L_{j+1} and using deg N_i<=2i proves the induction. Let Yden=2(m+1)(r-m-1). The exact Y0 formula has numerator degree <=2; Y_j's recurrence gives denominator Yden L_j and numerator degree <=2j+2 (multiply by m+1, next pivot and, for the X terms, Yden as needed). These are unreduced representations; no cancellation is needed.

Let D=L4 Yden [2u(2u+1)] [2(2u+1)(4m+2)], degree <=10. The weight polynomials w=(d-s+1)(s+1), z=(d-s+1)s have coefficients of degree <=2-j at s^j. The A weights have total degree <=4. Therefore with denominator D the numerators for V,Q,A have parameter degree <=12, E <=11, and Z=-rA+Q+V <=13. Consequently f_r=U_r/D^2 with U_r a polynomial in x of degree <=2 and parameter degree <=27. In the transfer numerator the coefficient of s^j of the degree-six weight has degree <=6-j; clearing the X_j to L6 gives numerator degree <=12 and transfer denominator L6 times the six MY factors, degree <=12. Thus T_{r,s}=(A_s x+B_s)/C_s has coefficient/denominator degree <=12s by composition, with the shift r->r+i preserving parameter degree. For every legal regular chain these unreduced denominators are units (MY's unit proof, all six pivots, p>5).

Put G_{r,s}=C_s^2 U_{r+s}((A_s x+B_s)/C_s), polynomial of x-degree <=2, parameter degree <=27+24s. R_s(d,r)=Res_{2,2}(U_r,G_{r,s}) is an integer polynomial of total parameter degree <=108+48s, by homogeneity of the padded determinant in the two coefficient triples. At a legal regular chain its zero condition is necessary for a true zero pair. Denominator-clearing does not introduce false nonzero conclusions: it uses only factors known to be units there.

A fixed specialization over F_65537, d=4000,r=1, verifies all R_s(4000,1) nonzero for 1<=s<=1024. This specialization is formal, not a legal observation label. Primality checked by trial division through sqrt(p); all required denominators checked by exact inverses. Starting f coefficients (quadratic,linear,constant)=[58897,60246,11229]. Evaluate f and transported f at x=0,1,-1, reconstruct the two quadratics by exact field interpolation and evaluate the displayed determinant. Since denominators are units, nonzero determinants of the rational observations imply the corresponding cleared integer resultants nonzero modulo 65537. Output below has product 693 mod 65537, hence proves nonvanishing of all 1024 specializations. This is a finite exact computation proving a family of polynomial nonidentity statements, not evidence from sampling actual label zeros.

## 3. Unbounded packing corollary

Fix s in 1..1024, and H_s(d)=R_s(d,1), nonzero integer polynomial by the specialization. For sufficiently large integer d, H_s(d) is nonzero, of magnitude O_s(d^(108+48s)); hence at most O_s(1) distinct primes p>d divide H_s(d), since their product exceeds d to the number of such primes. (Finitely many small integer roots are outside the asymptotic claim.) For each other eligible p, R_s(d,r) modulo p is a nonzero polynomial in r, of degree <=108+48s, since its evaluation at r=1 is nonzero. The legal r interval has length <p. Thus at most 108+48s regular starting positions can have two true zeros at separation s. The irregular chains contribute at most 6(s+1) starts per p, because MY proved at most six singular positions in the entire interval. The O_s(1) exceptional primes may each contribute O(d) starts. It follows that the total number of same-prime true zero pairs with gap exactly s is O_s(d), and on nonexceptional primes it is O_s(d/log d). This is uniform over unbounded d for each of the 1024 certified gaps.

Write n_p for the number of legal labels at p, T_d=sum n_p, K_d the number of true zero labels. Partition each legal interval into consecutive blocks of length L+1 (last shorter), for L=1024. If a block contains k bad labels, k<=1+binom(k,2) and all its bad pairs have separation at most L. Summing,
 K_d <= sum_p ceil(n_p/(L+1)) + sum_{s=1}^L #same-prime bad pairs at separation s
     <= T_d/1025 + O_1024(d).
In particular limsup K_d/T_d <=1/1025 if T_d/d tends to infinity (as follows from the earlier prime interval label count, or directly restrict to a fixed interior prime interval and use PNT). This is an unconditional density improvement for the frozen finite-field bad-label population as d grows; constants can be very large and there is no numerical threshold claimed. It does not prove K_d=O(d/log d), nor does it compare distinct-prime bad multiplicities at the same q. The result is for 1024 fixed gaps; no all-gap or growing-gap uniform estimate is asserted. To reach K_d=o(T_d), a proof for arbitrary fixed L or effective growing gap is needed. To reach MW's pointwise closure still requires much stronger control than zero density alone.

## 4. Actual computation and finite band

The following independently translated JS modular kernel evaluated the formal witnesses and complete MY legal label intervals for d=5301,5302,5303. All arithmetic uses exact integers in the JS safe range for these inputs (p<=65537, products in the modular routines below 2^53; parameter cubic terms <10^12). Primality of witness p was checked, legal primes generated by Eratosthenes. Original direct recurrence used at reseeds and on the recorded sampled labels (first/last of each prime, every 997th global label), compared both scalar and F. This is algorithm crosschecking, not an independent derivation of the root-band reduction or an independent mathematical review. Supply obtained by clipped intervals, bad multiplicities by exact CRT pair intersections and recount, using pp'>diam(J_d). minS-maxbad positive certifies every budget in each row. Inherit contiguous certification through 5300 from MY; these three new bands extend that chain through 5303, conditional only on the inherited reduction. The nearPairs column counts true bad pairs in the same prime with gap <=1024; adjPairs counts gap 1. No claim that all such pairs are impossible.

Exact execution output:
```json
{
  "w": {
    "p": 65537,
    "d": 4000,
    "r": 1,
    "L": 1024,
    "f": [
      58897,
      60246,
      11229
    ],
    "zeros": [],
    "first": [
      42017,
      31866,
      17448,
      8008,
      8671,
      3568,
      27182,
      54576
    ],
    "last": [
      47301,
      50842,
      27654,
      2694,
      44106,
      11430,
      50374,
      42952
    ],
    "sum": 4166,
    "product": 693
  },
  "rows": [
    {
      "d": 5301,
      "N": 14986988,
      "labels": 216188,
      "K": 35,
      "seed": 1109,
      "res": 356,
      "checks": 1009,
      "minS": 9,
      "maxbad": 2,
      "margin": 7,
      "nearPairs": 4,
      "adjPairs": 0
    },
    {
      "d": 5302,
      "N": 14992642,
      "labels": 216477,
      "K": 25,
      "seed": 1110,
      "res": 356,
      "checks": 1011,
      "minS": 9,
      "maxbad": 2,
      "margin": 7,
      "nearPairs": 2,
      "adjPairs": 0
    },
    {
      "d": 5303,
      "N": 14998298,
      "labels": 216272,
      "K": 41,
      "seed": 1110,
      "res": 356,
      "checks": 1013,
      "minS": 9,
      "maxbad": 2,
      "margin": 7,
      "nearPairs": 0,
      "adjPairs": 0
    }
  ]
}
```

## 5. Executed source (JavaScript)

```js
function experiment(){
const mod=(x,p)=>((x%p)+p)%p;
function pow(a,n,p){let v=1;a=mod(a,p);while(n){if(n%2)v=v*a%p;a=a*a%p;n=Math.floor(n/2)}return v}
function iv(a,p){a=mod(a,p);if(!a)throw Error("zero divisor");return pow(a,p-2,p)}
function bin(n,k){let z=1;for(let i=1;i<=k;i++)z=z*(n-i+1)/i;return z}
function poly(a,c,b,p){const z=Array(a.length+1).fill(0);for(let i=0;i<a.length;i++){z[i]=mod(z[i]+a[i]*c,p);z[i+1]=mod(z[i+1]+a[i]*b,p)}return z}
function dot(a,b,p){return mod(a.reduce((s,x,i)=>s+x*b[i],0),p)}
function evalFT(d,r,h,x,p,inv= a=>iv(a,p)){const m=d-2*r,u=d-r,la=r-h-2*m-2;const X=[mod(x,p)];for(let j=0;j<6;j++){const c=Array(j+3).fill(0);for(let i=0;i<=j;i++){const b=bin(j,i);c[i]+=b*h*m;c[i+1]-=b*(h+m);c[i+2]+=b}c[j]+=r*(m+2);c[j+1]-=m+2-r;c[j+2]--;if(c[j+2]!==0||c[j+1]!==la+j)throw Error("coeff");let rhs=j===0?r*(m+2):0;for(let i=0;i<=j;i++)rhs=mod(rhs-mod(c[i],p)*X[i],p);X.push(mod(rhs*inv(la+j),p))}
const Y=[mod(mod(la*(m+2)-(h*m+r*(m+2)),p)*X[0]+r*(m+2)-h*(m+2)-la*(m+2),p)*inv(2*(m+1)*(r-m-1))%p];for(let j=0;j<4;j++)Y.push(mod((m+1)*Y[j]-(m+2)*(X[j]-(j===0?1:0))-X[j+1],p));
const w=[d+1,d,-1],z=[0,d+1,-1],aw=poly(poly(w,-r,1,p),h,-1,p),az=poly(poly(z,-r,1,p),h,-1,p);
const V=dot(w,X,p),Q=dot(z,Y,p),A=mod((dot(aw,X,p)+dot(az,Y,p))*inv(2*u*(2*u+1)),p),E=mod(mod(-r*(2*d+3)*(m+2),p)*inv(2*(2*u+1)*(4*m+2)),p),Z=mod(-r*A+Q+V,p),k=3*d-4*r+1;
const F=mod(mod(mod(-3*r,p)*mod(k*k,p),p)*mod((A+E)*Q,p)-mod(32*(d-3*r+1),p)*mod(Z*Z,p),p);
let P=[1];for(const [c,b] of [[h,-1],[r,-1],[m,-1],[m-1,-1],[m+1,1],[m+2,1]])P=poly(P,c,b,p);
let den=1;for(const v of [h,r,m,m-1,m+1,m+2])den=mod(den*v,p);
return {F,T:den===0?null:mod(dot(P,X,p)*inv(den),p)};
}
function coeff(v,p){const [c,f1,fm]=v;const b=mod((f1-fm)*iv(2,p),p);return [mod(f1-b-c,p),b,c]}
function resultant(f,g,p){const [a,b,c]=f,[A,B,C]=g;let l=mod(a*C-c*A,p),j=mod(a*B-b*A,p),k=mod(b*C-c*B,p);return mod(l*l-j*k,p)}
function witness(p,d,r,L){for(let k=2;k*k<=p;k++)if(p%k===0)throw Error("not prime");let xx=[0,1,p-1];const f=coeff(xx.map(x=>evalFT(d,r,2*d+2-r,x,p).F),p);let values=[];for(let s=1;s<=L;s++){xx=xx.map(x=>{let z=evalFT(d,r+s-1,2*d+3-r-s,x,p).T;if(z===null)throw Error("transfer pole");return z});const g=coeff(xx.map(x=>evalFT(d,r+s,2*d+2-r-s,x,p).F),p);values.push(resultant(f,g,p))}return {p,d,r,L,f,zeros:values.map((x,i)=>x===0?i+1:null).filter(Boolean),first:values.slice(0,8),last:values.slice(-8),sum:values.reduce((a,b)=>mod(a+b,p),0),product:values.reduce((a,b)=>a*b%p,1)}}
function direct(d,r,h,p,inv){let m=d-2*r,u=d-r,R=1,M=1,prev=0,V=0,Q=0,A=0,X=0;let end=Math.min(h,m+1);for(let s=0;s<=end;s++){X=mod(X+R*M,p);const w=mod((d-s+1)*R,p),v=mod(w*(s+1)*M,p),z=mod(w*s*prev,p);V=mod(V+v,p);Q=mod(Q+z,p);A=mod(A+mod((s-r)*(h-s),p)*(v+z),p);if(s<end){R=mod(mod(R*(h-s),p)*inv(s+1-r),p);prev=M;M=mod(mod(M*(m-s),p)*inv(m+s+3),p)}}A=mod(A*inv(2*u*(2*u+1)),p);const E=mod(mod(-r*(2*d+3)*(m+2),p)*inv(2*(2*u+1)*(4*m+2)),p),Z=mod(-r*A+Q+V,p),k=3*d-4*r+1;return {X,F:mod(mod(mod(-3*r,p)*mod(k*k,p),p)*mod((A+E)*Q,p)-mod(32*(d-3*r+1),p)*mod(Z*Z,p),p)}}
function scan(d){let lo=Math.ceil(4*d*d/5),hi=Math.floor(4*d*d/3),N=hi-lo+1,rl=Math.ceil((d+2)/3),rh=Math.floor(d/2),P=2*d-rl+2;let prime=new Uint8Array(P+1).fill(1);prime[0]=prime[1]=0;for(let i=2;i*i<=P;i++)if(prime[i])for(let j=i*i;j<=P;j+=i)prime[j]=0;
const diff=new Int16Array(N+1);let labels=0,checks=0,seed=0,res=0,bad=[],near=0,adj=0;
for(let p=d+1;p<=P;p++)if(prime[p]){let a=Math.max(rl,Math.floor((2*d+2-p)/2)+1),b=Math.min(rh,2*d+2-p);if(a>b)continue;const tab=new Int32Array(p);tab[1]=1;for(let i=2;i<p;i++)tab[i]=p-Math.floor(p/i)*tab[p%i]%p;const inv=x=>{let z=mod(x,p);if(!z)throw Error("zero inv");return tab[z]};
for(let k=Math.trunc((lo-(p-a))/p);k*p+p-b<=hi;k++){let l=Math.max(lo,k*p+p-b),u=Math.min(hi,k*p+p-a);if(l<=u){diff[l-lo]++;diff[u-lo+1]--}}
let x=null,bp=[];for(let r=a;r<=b;r++){const h=2*d+2-p-r,m=d-2*r,la=r-h-2*m-2;let singular=false;for(let j=0;j<6;j++)if(mod(la+j,p)===0)singular=true;let dr=null;if(x===null||singular){dr=direct(d,r,h,p,inv);seed++;if(x!==null&&x!==dr.X)throw Error("seed mismatch");x=dr.X}let F,t=null;if(singular){res++;F=dr.F}else{let out=evalFT(d,r,h,x,p,inv);F=out.F;t=out.T}if(r===a||r===b||labels%997===0){if(!dr)dr=direct(d,r,h,p,inv);if(x!==dr.X||F!==dr.F)throw Error("direct mismatch");checks++}
if(!F){for(const old of bp){if(r-old<=1024)near++;if(r-old===1)adj++}bp.push(r);bad.push([p,r])}labels++;if(r<b&&!singular&&t===null)throw Error("lost transfer");x=singular?null:t}}
let S=0,minS=Infinity;for(let i=0;i<N;i++){S+=diff[i];if(S<minS)minS=S}if(S+diff[N]!==0)throw Error("interval balance");let pairs=new Map();for(let i=0;i<bad.length;i++)for(let j=i+1;j<bad.length;j++){const [p,r]=bad[i],[v,s]=bad[j];if(p===v)continue;let z=p-r+p*mod(mod(r-p-s,v)*iv(p,v),v),q=lo+mod(z-lo,p*v);if(q<=hi){if(mod(q+r,p)||mod(q+s,v))throw Error("CRT");pairs.set(q,(pairs.get(q)||0)+1)}}
let maxbad=bad.length?1:0;for(const [q,c] of pairs){let k=0;for(const [p,r] of bad)if(mod(q+r,p)===0)k++;if(k*(k-1)/2!==c)throw Error("pair count");maxbad=Math.max(maxbad,k)}
return {d,N,labels,K:bad.length,seed,res,checks,minS,maxbad,margin:minS-maxbad,nearPairs:near,adjPairs:adj};
}
let w=witness(65537,4000,1,1024);if(w.zeros.length||w.product!==693)throw Error("witness check");
let rows=[5301,5302,5303].map(scan);if(rows.some(r=>r.margin<=0))throw Error("nonpositive margin");return {w,rows};
}
console.log(JSON.stringify(experiment(),null,2));
```

## 6. Next

Seek a symbolic nonvanishing proof for R_s(d,1) for every s (e.g. a valuation/asymptotic argument), or effective upper bounds on the exceptional specialization primes and root counts for growing s. Current resultant method controls intra-prime close pairs; investigate complementary inter-prime constraints for fixed q rather than mistaking this density improvement for the mother theorem. Continue from d=5304 only if useful. No formal Result or claim.
