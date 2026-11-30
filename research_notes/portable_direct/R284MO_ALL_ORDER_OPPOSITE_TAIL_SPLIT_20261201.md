# R284MO — All-order opposite-tail precision split and exact second-order zero census

2026-12-01; author-checked, NOT_REVIEWED. Informed auxiliary arithmetic, not native physical attribution. Own registration r1-20261124-0256-r284gd-session-v1 read back SUCCEEDED, EM-DIRECT-0C386E / TASK_RESEARCH / RA-B82240E8488EF5A1DA5186C4. Prior owner query r1-20261201-0003-owner-readonly SUCCEEDED, as-of 2026-11-30T16:20:32.940192Z, 552 tasks, none LEASED; new r1-20261201-0101-owner-readonly last RUNNING/NATIVE_RUNNER. No shared task/claim mutation. Account entry blobs verified at c462312c4dee996e936a40df18ce3eae64fb31e0; P000 and ACTIVE worldview retained.

Frozen scientific input: MN 213df8016c5004cc269cac633621a253f613aad9:research_notes/portable_direct/R284MN_FIRST_ORDER_OPPOSITE_TAIL_RESIDUAL_20261201.md, including its frozen MM/ML dependencies and inherited LY observer scope. No scientific rebase.

## Exact all-order split
For prime p>d>=4, p>5, legal r0=2d+2-p-h, ceil((d+2)/3)<=r0<=floor(d/2), 0<=h<r0, set m0=d-2r0, r=r0+p, u=d-r, m=m0-2p. All recurrence and outer denominators are p-units by ML/MN. All variables below use the true opposite coordinate unless explicitly marked small. Work in Z_(p), the rationals with denominator prime to p.
R_0=M_0=1, M_{-1}=0; R_{s+1}=R_s (h-s)/(s+1-r), M_{s+1}=M_s(m-s)/(m+s+3).
The original sums V,Q,A use a_s=(d-s+1)(s+1)R_s M_s, b_s=(d-s+1)s R_s M_{s-1}, with V=sum a_s, Q=sum b_s, A=sum (s-r)(u+d-s+2)(a_s+b_s)/(2u(2u+1)).
E=-r(2d+3)(m+2)/(2(2u+1)(4m+2)), Z=-rA+Q+V, c=-3r(3d-4r+1)^2, b=-32(d-3r+1), F=c(A+E)Q+b Z^2.

Let e=min(h,m0+1). Let (V0,Q0,A0) denote sums through e; Z0=-rA0+Q0+V0, F0=c(A0+E)Q0+b Z0^2. If e=h there is no tail, and all normalized tail sums below are zero. Otherwise define U_s=M_s/p for s>=m0+1; by MN it is a p-unit. It can be computed without division by a nonunit via the seed U_{m0+1}=-2 M_{m0}/(m+m0+3), then U_{s+1}=U_s(m-s)/(m+s+3). Define (v,q,a) by summing exactly the same V,Q,A summands over e+1<=s<=h but replacing M_s,M_{s-1} by U_s,U_{s-1}. All are p-integral. This works because both indices lie at or after m0+1. In particular the boundary b_{m0+1}, involving the unit M_{m0}, belongs to the high-precision prefix.

Then (V,Q,A)=(V0,Q0,A0)+p(v,q,a) exactly. Put z=-ra+q+v. The exact identity is

F = F0 + p L + p^2 J,
L = c[(A0+E)q+Q0 a]+2b Z0 z,
J = c a q+b z^2.

Proof: substitute the exact affine sum relation into the original quadratic formula and expand. No neglected orders. For any integer k>=1, evaluate the prefix mod p^k, and normalized tail mod p^(k-1) when k>=2; for J only precision k-2 is needed when k>=3. If a canonical representative of M_{m0+1} mod p^k is divided by p, the quotient is well-defined mod p^(k-1) (differences are multiples of p^k). This also permits the implementation's seed extraction. For k=1 omit the tail, and for k=2 omit J. This yields exact modular F and original sums, with O(min(h,m0+1)+1) full precision recurrence steps and O(max(0,h-m0-1)) one-digit-lower recurrence steps; no total asymptotic speedup is claimed. The field-only MN formula is the k=2 specialization. The coefficients L,J themselves depend on p and must be evaluated at the indicated precision; one must not reuse their mod p residues at higher precision.

## Exact finite evidence
Exhaustive primes 7..101 and all legal labels, four precision levels 1,2,3,5, plus 12 ML double-zero labels at 2,3,5: 8556 comparisons of F and all three sum coordinates, no mismatch. At order 3 there are 1412 labels with nonzero quadratic correction modulo p. Smallest counterexample in scan to omission of J: p=11,d=8,h=3. F mod 1331 =855, F0+pL mod 1331 =1097, J mod 11=9. Indeed 1097+121*9=2186=855 mod 1331.

Second experiment: all primes 7..700, 4<=d<p, r0 in the closed legal interval, computing h from the defining equation and checking 0<=h<r0. The ML terminating field scan uses integer-valued IEEE numbers with all intermediate values below 2^53 (p<=700, factors O(p) and at most cubic products before reduction; largest coefficient bounded by 3*700*(3*700+1)^2<10^10); inverses by the prime-field table. Exact BigInt full recurrence at p^2 for every field zero, p^3 for every p^2 zero; each p^3 result also compared to split recurrence. Nonzero field labels cannot vanish mod higher powers. Found 15 exact valuation-two labels, no p^3 zero in this finite domain. The first, p=23,d=18,h=7,r0=8,m0=2, has residue 10580=20*23^2 mod 23^3. Thus a universal v_p(F)<=1 is false. This is about the short-tail observer F only, not automatic mother equation exclusion; higher-pole cofactor conditions must be checked from LY/MB.

## Reproduction
Run the following JS with BigInt support. Full and split recurrence share the formulas, but independent control flows, plus the distinct Number field implementation for the larger scan. These are author checks, not independent review.

```js
function mod(a,n){return ((a%n)+n)%n}

function inv(a,n){a=mod(a,n);let b=n,x=1n,y=0n;while(b){const q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}if(a!==1n)throw Error("nonunit");return mod(x,n)}

function calc(d0,h0,p0,k,split){const d=BigInt(d0),h=BigInt(h0),p=BigInt(p0),r0=2n*d+2n-p-h,r=r0+p,u=d-r,m0=d-2n*r0,m=m0-2n*p,e=h<m0+1n?h:m0+1n,n=p**BigInt(k),l=n/p;
const div=(a,b,z)=>mod(mod(a,z)*inv(b,z),z);
let R=1n,M=1n,P=0n,S=[0n,0n,0n],T=[0n,0n,0n],U=0n,Up=0n;
const acc=(s,R,M,P,z,arr)=>{const a=mod((d-s+1n)*(s+1n)*R*M,z),b=mod((d-s+1n)*s*R*P,z);arr[0]=mod(arr[0]+a,z);arr[1]=mod(arr[1]+b,z);arr[2]=mod(arr[2]+(s-r)*(u+d-s+2n)*(a+b),z)};
for(let s=0n;s<=(split?e:h);s++){acc(s,R,M,P,n,S);if(s<(split?e:h)){P=M;M=div(M*(m-s),m+s+3n,n);R=div(R*(h-s),s+1n-r,n)}}
if(split&&e<h&&k>1){if(M%p||P%p===0n)throw Error("valuation seed");U=mod(M/p,l);R=mod(R,l);Up=U;U=div(U*(m-e),m+e+3n,l);R=div(R*(h-e),e+1n-r,l);for(let s=e+1n;s<=h;s++){acc(s,R,U,Up,l,T);if(s<h){Up=U;U=div(U*(m-s),m+s+3n,l);R=div(R*(h-s),s+1n-r,l)}}}
S[2]=div(S[2],2n*u*(2n*u+1n),n);if(split&&e<h&&k>1)T[2]=div(T[2],2n*u*(2n*u+1n),l);
const [V,Q,A]=S,[v,q,a]=T,E=div(-r*(2n*d+3n)*(m+2n),2n*(2n*u+1n)*(4n*m+2n),n),Z=mod(-r*A+Q+V,n),z=-r*a+q+v,c=-3n*r*(3n*d-4n*r+1n)**2n,b=-32n*(d-3n*r+1n);
const F=mod(c*(A+E)*Q+b*Z*Z,n),L=mod(c*((A+E)*q+Q*a)+2n*b*Z*z,n),J=mod(c*a*q+b*z*z,n);
return {F:mod(F+p*L+p*p*J,n),s:F,L,J,coords:S.map((x,i)=>mod(x+p*T[i],n))}}

function prime(p){for(let j=2;j*j<=p;j++)if(p%j===0)return false;return true}

function* labels(max){for(let p=7;p<=max;p++)if(prime(p))for(let d=4;d<p;d++)for(let r=Math.ceil((d+2)/3);r<=Math.floor(d/2);r++){let h=2*d+2-p-r;if(h>=0&&h<r)yield[d,h,p]}}

function mn(x,p){x%=p;return x<0?x+p:x}

function field(d,h,r,p,I){const m=d-2*r,u=d-r,e=Math.min(h,m+1);let R=1,M=1,P=0,V=0,Q=0,A=0;for(let s=0;s<=e;s++){const a=mn(mn((d-s+1)*(s+1)*R,p)*M,p),b=mn(mn((d-s+1)*s*R,p)*P,p);V=mn(V+a,p);Q=mn(Q+b,p);A=mn(A+mn((s-r)*(u+d-s+2),p)*(a+b),p);if(s<e){P=M;M=mn(M*(m-s)*I[m+s+3],p);R=mn(R*(h-s)*I[mn(s+1-r,p)],p)}}A=mn(A*I[mn(2*u*(2*u+1),p)],p);const E=mn(mn(-r*(2*d+3)*(m+2),p)*I[mn(2*(2*u+1)*(4*m+2),p)],p),Z=mn(-r*A+Q+V,p),c=mn(-3*r*(3*d-4*r+1)**2,p),b=mn(-32*(d-3*r+1),p);return mn(mn(c*(A+E),p)*Q+b*Z*Z,p)}

function experiment(){
let total=0,tail=0,cases=0,quadratic=0,first=null;
for(const [d,h,p] of labels(101)){total++;if(h>d-2*(2*d+2-p-h)+1)tail++;for(const k of [1,2,3,5]){const a=calc(d,h,p,k,false),b=calc(d,h,p,k,true);if(a.F!==b.F||a.coords.some((x,i)=>x!==b.coords[i]))throw Error("mismatch");cases++;if(k===3&&b.J%BigInt(p)!==0n){quadratic++;if(!first)first={d,h,p,full:String(a.F),linearOnly:String(mod(b.s+BigInt(p)*b.L,BigInt(p)**3n)),quadratic:String(b.J%BigInt(p))}}}}
const pairs=[[349,234,41],[587,389,46],[593,456,141],[599,492,149],[1217,1011,344],[1223,1158,537]];for(const [p,d,h] of pairs)for(const j of [h,h+1])for(const k of [2,3,5]){const a=calc(d,j,p,k,false),b=calc(d,j,p,k,true);if(a.F!==b.F||a.coords.some((x,i)=>x!==b.coords[i]))throw Error("pair mismatch");cases++}
let labels700=0,zeros=0,primes=0,second=[],third=[];
for(let p=7;p<=700;p++)if(prime(p)){primes++;const I=Array(p).fill(0);I[1]=1;for(let i=2;i<p;i++)I[i]=mn(-Math.floor(p/i)*I[p%i],p);for(let d=4;d<p;d++)for(let r=Math.ceil((d+2)/3);r<=Math.floor(d/2);r++){const h=2*d+2-p-r;if(h<0||h>=r)continue;labels700++;if(field(d,h,r,p,I)!==0)continue;zeros++;const x=calc(d,h,p,2,false).F;if(x%BigInt(p)!==0n)throw Error("lift mismatch");if(x===0n){const y=calc(d,h,p,3,false).F,z=calc(d,h,p,3,true).F;if(y!==z)throw Error("second zero split mismatch");const rec={p,d,h,r,m:d-2*r,modp3:String(y)};second.push(rec);if(y===0n)third.push(rec)}}}
return {total,tail,cases,quadratic,first,primes,labels700,zeros,second,third}
}
console.log(JSON.stringify(experiment(),null,2));
```

Actual output:
```json
{
  "total": 2130,
  "tail": 1438,
  "cases": 8556,
  "quadratic": 1412,
  "first": {
    "d": 8,
    "h": 3,
    "p": 11,
    "full": "855",
    "linearOnly": "1097",
    "quadratic": "9"
  },
  "primes": 122,
  "labels700": 522386,
  "zeros": 1141,
  "second": [
    {
      "p": 23,
      "d": 18,
      "h": 7,
      "r": 8,
      "m": 2,
      "modp3": "10580"
    },
    {
      "p": 269,
      "d": 240,
      "h": 100,
      "r": 113,
      "m": 14,
      "modp3": "7091378"
    },
    {
      "p": 281,
      "d": 180,
      "h": 16,
      "r": 65,
      "m": 50,
      "modp3": "8211944"
    },
    {
      "p": 293,
      "d": 252,
      "h": 97,
      "r": 116,
      "m": 20,
      "modp3": "3433960"
    },
    {
      "p": 317,
      "d": 212,
      "h": 29,
      "r": 80,
      "m": 52,
      "modp3": "25323228"
    },
    {
      "p": 401,
      "d": 305,
      "h": 101,
      "r": 110,
      "m": 85,
      "modp3": "58049161"
    },
    {
      "p": 419,
      "d": 398,
      "h": 185,
      "r": 194,
      "m": 10,
      "modp3": "63553082"
    },
    {
      "p": 457,
      "d": 276,
      "h": 4,
      "r": 93,
      "m": 90,
      "modp3": "38845914"
    },
    {
      "p": 457,
      "d": 380,
      "h": 134,
      "r": 171,
      "m": 38,
      "modp3": "35713179"
    },
    {
      "p": 461,
      "d": 284,
      "h": 11,
      "r": 98,
      "m": 88,
      "modp3": "4887983"
    },
    {
      "p": 491,
      "d": 409,
      "h": 162,
      "r": 167,
      "m": 75,
      "modp3": "36162150"
    },
    {
      "p": 599,
      "d": 442,
      "h": 105,
      "r": 182,
      "m": 78,
      "modp3": "170071674"
    },
    {
      "p": 617,
      "d": 440,
      "h": 89,
      "r": 176,
      "m": 88,
      "modp3": "6091024"
    },
    {
      "p": 631,
      "d": 478,
      "h": 126,
      "r": 201,
      "m": 76,
      "modp3": "11546669"
    },
    {
      "p": 677,
      "d": 498,
      "h": 90,
      "r": 231,
      "m": 36,
      "modp3": "198456457"
    }
  ],
  "third": []
}
```

## Next
Investigate a true three-digit obstruction or cofactor-aware p^3 exclusion, and reduce normalized tail moments via contiguous relations rather than treating the one-digit saving as total complexity gain. Same-budget pointwise exclusion and unbounded triple nonvanishing remain open; mother equation finite certification d<=5100 unchanged.
