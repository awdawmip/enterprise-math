# R284MN — First-order opposite-tail residual repair

2026-12-01; author-checked, NOT_REVIEWED. Informed auxiliary arithmetic; own registration r1-20261124-0256-r284gd-session-v1 read back SUCCEEDED (EM-DIRECT-0C386E, TASK_RESEARCH, RA-B82240E8488EF5A1DA5186C4); no shared task/claim mutation. Previous owner read r1-20261130-2257-owner-readonly SUCCEEDED, snapshot 2026-11-30T15:02:05.824667Z, 552 tasks, no LEASED. New read r1-20261201-0003-owner-readonly queued on initial receipt. Current global entries verified at main@2b20e56299016c2c01378866734b3c7fa8998776; P000 and ACTIVE worldview retained. This is an auxiliary arithmetic observation, not a native physical attribution.

Frozen sources: MM f74719db55d5c173edca37393e5b57c66ebf4eb5:research_notes/portable_direct/R284MM_LOW_TERMINATION_STRIP_TRIPLE_CERTIFICATE_20261130.md; ML ab3f01c2c5ad60998de271c6fdf4a616678cb4b3:research_notes/portable_direct/R284ML_LEGAL_DOUBLE_COUNTEREXAMPLES_TERMINATED_FIELD_SCAN_20261130.md; inherited MK/LY observer scope unchanged. The present increment concerns p^2 residual fidelity, rather than extending the triple exclusion strip.

## Theorem
For prime p>d>=4, p>5 and legal ML label (h,r), r=2d+2-p-h, ceil((d+2)/3)<=r<=floor(d/2), 0<=h<r, put m=d-2r, u=d-r. The true rational opposite-pole recurrence uses R-coordinate r'=r+p, m'=m-2p, u'=u-p. (Here R_s denotes the recurrence product, not the coordinate.) Define M'_s by M'_0=1, M'_{s+1}=M'_s (m'-s)/(m'+s+3). Then for 0<=s<=h,

v_p(M'_s)=0 for s<=m, and v_p(M'_s)=1 for s>=m+1.

Indeed every denominator is a unit by ML, since it reduces to the corresponding small-representative denominator. For 0<=j<s<=h<p, |m-j|<p (m<p); the numerator m-j-2p is divisible by p precisely when j=m, when it is -2p. Thus the long tail does not gain additional valuation by length. R'_s is a unit for all s<=h, since all numerator factors h-j are positive and <p and denominators are units. For s>=m+2 the individual original a'_s,b'_s both have valuation exactly one: coefficients (d-s+1),(s+1),s are positive and <p. Cancellation between terms remains possible; no aggregate valuation inferred.

Let F_short be the *opposite-coordinate rational* F formula with V,Q,A sums cut at e=min(h,m+1), retaining E and all prefactors. It agrees with F_full mod p but need not agree mod p^2. Define M_s,R_s at the small representative as in ML. For s>=m+1, define T_s by T_{m+1}=-2 M_m/(2m+3) mod p and T_{s+1}=T_s (m-s)/(m+s+3) mod p. For s<=m set T_s=0. Then M'_s/p=T_s mod p for s>=m+1, by isolating the unique factor -2p. This notation means division of the p-integral rational by p before reduction.

Let delta V,delta Q,delta A be field sums over s=m+2,...,h (empty if h<=m+1):
a=(d-s+1)(s+1)R_s T_s,
b=(d-s+1)s R_s T_{s-1},
delta V=sum a, delta Q=sum b,
delta A=sum (s-r)(u+d-s+2)(a+b)/(2u(2u+1)).
Then the full-minus-short differences of V,Q,A are p times these values mod p^2. Proof: every tail term has a factor p, so remaining factors, including outer denominators, may be replaced by their small-representative field values. E has no sum and cancels in this difference.

At the small representative, compute the ordinary ML field observables A,Q,V,E,Z=-rA+Q+V and set k=3d-4r+1. The exact first-order repair is

F_full = F_short + p L (mod p^2),

L=-3r k^2 [(A+E)delta Q+Q delta A] -64(d-3r+1) Z(-r delta A+delta Q+delta V) (mod p).

Expand the quadratic F in the three sum coordinates. Products of two differences vanish mod p^2; prefactors and the common short/base observables can be evaluated mod p. No p-adic convergence assumption is needed; all denominators are units. This is a residual-preserving repair for precision 2, not a claim that the uncorrected short sum suffices. Cost is O(h) field operations plus O(min(h,m+1)+1) operations mod p^2 with precomputed inverses; no total complexity improvement over full modular evaluation is claimed. The main value is separation of the first-order long-tail carrier from the short high-precision computation. Higher precisions require additional coefficients, not automatic termination.

## Exact verification
The following self-contained JS BigInt script independently compares the full opposite-coordinate sum mod p^2, its truncated version, and the field repair; it also checks the three individual sum differences. It exhausts all legal labels at primes 7..101 by enumerating r, then checks all twelve previously published ML double-zero labels. All comparisons were actually executed in this round. Output below; values triple is [full mod p^2, short mod p^2, L mod p]. The first differing label is an exact counterexample to uncorrected p^2 truncation. Counts are finite author checks, not independent review.

```js
function mod(a,n){a%=n;return a<0n?a+n:a}

function inv(a,n){let x=0n,y=1n,b=n;a=mod(a,n);while(a){const q=b/a;[b,a]=[a,b-q*a];[x,y]=[y,x-q*y]}if(b!==1n)throw Error("nonunit");return mod(x,n)}

function legal(d,h,p){const r=2*d+2-p-h;return d>=4&&d<p&&h>=0&&h<r&&3*r>=d+2&&2*r<=d}

function calc(d0,h0,p0,short=false,order=2,opposite=true){
 const d=BigInt(d0),h=BigInt(h0),p=BigInt(p0),r0=2n*d+2n-p-h,r=r0+(opposite?p:0n),u=d-r,m=d-2n*r,n=p**BigInt(order),e=d-2n*r0+1n;
 const end=short&&e<h?e:h,div=(a,b)=>mod(a*inv(b,n),n);
 let R=1n,M=1n,prev=0n,V=0n,Q=0n,A=0n;
 for(let s=0n;s<=end;s++){
   const a=mod((d-s+1n)*(s+1n)*R*M,n),b=mod((d-s+1n)*s*R*prev,n);
   V=mod(V+a,n);Q=mod(Q+b,n);A=mod(A+(s-r)*(u+d-s+2n)*(a+b),n);
   if(s<end){prev=M;M=div(M*(m-s),m+s+3n);R=div(R*(h-s),s+1n-r)}
 }
 A=div(A,2n*u*(2n*u+1n));const E=div(-r*(2n*d+3n)*(m+2n),2n*(2n*u+1n)*(4n*m+2n)),Z=mod(-r*A+Q+V,n);
 const F=mod(-3n*r*(3n*d-4n*r+1n)**2n*(A+E)*Q-32n*(d-3n*r+1n)*Z**2n,n);
 return {V,Q,A,E,Z,F}
}

function correction(d0,h0,p0){
 const d=BigInt(d0),h=BigInt(h0),p=BigInt(p0),r=2n*d+2n-p-h,u=d-r,m=d-2n*r,div=(a,b)=>mod(a*inv(b,p),p);
 let R=1n,M=1n,T=0n,prevT=0n,V=0n,Q=0n,A=0n;
 for(let s=0n;s<=h;s++){
  if(s>m+1n){const a=mod((d-s+1n)*(s+1n)*R*T,p),b=mod((d-s+1n)*s*R*prevT,p);V=mod(V+a,p);Q=mod(Q+b,p);A=mod(A+(s-r)*(u+d-s+2n)*(a+b),p)}
  if(s<h){prevT=T;T=s===m?div(-2n*M,m+s+3n):s>m?div(T*(m-s),m+s+3n):0n;M=div(M*(m-s),m+s+3n);R=div(R*(h-s),s+1n-r)}
 }
 A=div(A,2n*u*(2n*u+1n));const z=calc(d0,h0,p0,false,1,false);
 const Z=mod(-r*A+Q+V,p);
 const F=mod(-3n*r*(3n*d-4n*r+1n)**2n*((z.A+z.E)*Q+z.Q*A)-64n*(d-3n*r+1n)*z.Z*Z,p);
 return {V,Q,A,F}
}

function prime(p){for(let j=2;j*j<=p;j++)if(p%j===0)return false;return true}

function verify(d,h,p){
 const a=calc(d,h,p),b=calc(d,h,p,true),c=correction(d,h,p),n=BigInt(p),P=n*n;
 for(const k of ["V","Q","A","F"])if(mod(a[k]-b[k],P)!==n*c[k])throw Error("mismatch "+[d,h,p,k]);
 return [a.F,b.F,c.F].map(String)
}

function experiment(){
 let total=0,tail=0,changed=0,first=null,zeros=0,zeroChanged=0;
 for(let p=7;p<=101;p++)if(prime(p))for(let d=4;d<p;d++)for(let r=Math.ceil((d+2)/3);r<=Math.floor(d/2);r++){
  const h=2*d+2-p-r;if(!legal(d,h,p))continue;
  const [a,b,c]=verify(d,h,p);total++;if(h>d-2*r+1)tail++;
  if(c!=="0"){changed++;if(!first)first={p,d,h,full:a,short:b,correction:c}}
  if(BigInt(a)%BigInt(p)===0n){zeros++;if(c!=="0")zeroChanged++}
 }
 const pairs=[[349,234,41],[587,389,46],[593,456,141],[599,492,149],[1217,1011,344],[1223,1158,537]];
 const records=pairs.flatMap(([p,d,h])=>[h,h+1].map(j=>({p,d,h:j,values:verify(d,j,p)})));
 return {total,tail,changed,first,zeros,zeroChanged,records}
}
console.log(JSON.stringify(experiment(),null,2));
```

Actual output:
```json
{
  "total": 2130,
  "tail": 1438,
  "changed": 1414,
  "first": {
    "p": 11,
    "d": 8,
    "h": 3,
    "full": "8",
    "short": "63",
    "correction": "6"
  },
  "zeros": 33,
  "zeroChanged": 23,
  "records": [
    {
      "p": 349,
      "d": 234,
      "h": 41,
      "values": [
        "102955",
        "102955",
        "0"
      ]
    },
    {
      "p": 349,
      "d": 234,
      "h": 42,
      "values": [
        "101559",
        "101559",
        "0"
      ]
    },
    {
      "p": 587,
      "d": 389,
      "h": 46,
      "values": [
        "128553",
        "128553",
        "0"
      ]
    },
    {
      "p": 587,
      "d": 389,
      "h": 47,
      "values": [
        "208972",
        "208972",
        "0"
      ]
    },
    {
      "p": 593,
      "d": 456,
      "h": 141,
      "values": [
        "268036",
        "247874",
        "34"
      ]
    },
    {
      "p": 593,
      "d": 456,
      "h": 142,
      "values": [
        "201027",
        "215259",
        "569"
      ]
    },
    {
      "p": 599,
      "d": 492,
      "h": 149,
      "values": [
        "25757",
        "98835",
        "477"
      ]
    },
    {
      "p": 599,
      "d": 492,
      "h": 150,
      "values": [
        "201264",
        "273743",
        "478"
      ]
    },
    {
      "p": 1217,
      "d": 1011,
      "h": 344,
      "values": [
        "1394682",
        "194720",
        "986"
      ]
    },
    {
      "p": 1217,
      "d": 1011,
      "h": 345,
      "values": [
        "1033233",
        "422299",
        "502"
      ]
    },
    {
      "p": 1223,
      "d": 1158,
      "h": 537,
      "values": [
        "127192",
        "19568",
        "88"
      ]
    },
    {
      "p": 1223,
      "d": 1158,
      "h": 538,
      "values": [
        "392583",
        "792504",
        "896"
      ]
    }
  ]
}
```

## Next
Investigate whether L can be evaluated by a shorter contiguous/hypergeometric recurrence, and use the first-order carrier in LY/MB higher-order observations only after checking their actual cofactor conditions. Same-budget pointwise exclusion and unbounded triple nonvanishing remain open. Mother-equation d<=5100 certification not extended. No claim or review change.
