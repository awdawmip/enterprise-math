# R284MP — Boundary moment telescoping and exact one-digit resonance repair

2026-12-01. Author proof and exact BigInt crosschecks; NOT_REVIEWED. Auxiliary arithmetic in the same observer scope as MO, not native spatial attribution. Frozen scientific input: da10d300ac747bfebd48a57a7f0ae855e5336f48:research_notes/portable_direct/R284MO_ALL_ORDER_OPPOSITE_TAIL_SPLIT_20261201.md, retaining its MN/MM/ML/LY dependencies. MB 0eeb9d5de556a13c4e940675accb3057449a71cd read for the distinction between anchor and full cofactor. Own registration r1-20261124-0256-r284gd-session-v1 read back SUCCEEDED, researcher EM-DIRECT-0C386E / TASK_RESEARCH / RA-B82240E8488EF5A1DA5186C4; no formal task/claim mutation. Owner query r1-20261201-0204-owner-readonly SUCCEEDED, as_of 2026-11-30T18:05:48.384531Z, Source 6e1a3fcd8548199b85e253519199efb81fae9ec3, 552 tasks, no LEASED. Global entry blobs matched immutable main a7b398ade76d20fc8d56f42fc3c5fe902ac9a413; P000 V4/V5, ACTIVE worldview, joint preservation and residual contracts read. Direct signed hypergeometric telescoping chosen rather than positive-mass BRC, because the declared readout needs signed joint moments; no native BRC execution claimed.

## 1. Theorem: one scalar and boundary ports suffice for all three joint readouts

Use MO's prime p>d>=4, p>5; r0=2d+2-p-h, ceil((d+2)/3)<=r0<=floor(d/2), 0<=h<r0, m0=d-2r0, r=r0+p, m=m0-2p, u=d-r. R_0=M_0=1, M_{-1}=0,
R_{s+1}=R_s(h-s)/(s+1-r), M_{s+1}=M_s(m-s)/(m+s+3).
Define t_s=R_s M_s and b_s=R_s M_{s-1} (b_0=0). All actual recurrence denominators are p-units by MO/MN. Choose any nonempty contiguous interval [l,v] within [0,h], and divide both sequences by the same scalar c, either c=1 or c=p on the normalized tail l>=m0+2. Use t_s,b_s below for those scaled values. Define moments X_j=sum s^j t_s, Y_j=sum s^j b_s over [l,v], with 0^0=1. The desired V,Q,A are the same interval readouts as MO (A includes its scalar denominator). The full interval, MO prefix, and normalized tail are special cases.

Set lambda=r-h-2m-2, C_T=hm+r(m+2), C_B=(h+r)(m+1). For j=0..3 let
P_j(s)=(h-s)(m-s)(s+1)^j-(s-r)(m+s+2)s^j.
Its degree is <=j+1 with leading coefficient lambda+j (by cancellation of the s^(j+2) term and expansion of the next coefficient). Write P_j=sum_i c_ji s^i.

Define boundary ports
alpha_j=(h-v)(m-v)t_v (v+1)^j -(l-r)(m+l+2)t_l l^j.
Let L=max(1,l). If L<=v define
beta=(h-v)(m-v+1)b_v -(L-r)(m+L+1)b_L;
otherwise beta=0. Let epsilon=t_0 if l=0, else 0.

Then, exactly over the rationals,
 sum_i c_ji X_i=alpha_j,
 lambda Y_1+C_B Y_0=beta,
 (m+1)Y_j-Y_(j+1)=(m+2)(X_j-epsilon*1_(j=0))+X_(j+1).

Proof: define W_s=(s-r)(m+s+2)t_s. Its shifted value is W_(s+1)=(h-s)(m-s)t_s for 0<=s<h, and extend W_(h+1)=0; thus P_j(s)t_s is the forward difference of W_s s^j, including the terminating endpoint. Sum over [l,v]. For b_s, use (s-r)(m+s+1)b_s for s>=1, with shifted value (h-s)(m-s+1)b_s and terminal zero. This gives the second equation at degree zero; b_0=0 is excluded from the telescoping boundary. For s>=1 the defining M recurrence gives (m-s+1)b_s=(m+s+2)t_s without any division by m-s+1. Sum after multiplying by s^j, excluding the t_0 term exactly. Scaling both sequences by c preserves these identities, including the normalized tail. No sign or composite-branch information affecting these readouts is dropped.

Eliminate Y_1 using the second and third equations and the j=0 equation for X. This gives
 Y_0 = [ (lambda(m+2)-C_T) X_0 + alpha_0 + beta - lambda(m+2)epsilon ] / [2(m+1)(r-m-1)].
The denominator is a p-unit: m0+1 is positive and <p, and r-m-1 congruent to 3r0-d-1, which lies in [1,d/2-1]. This derivation does not divide by lambda. Next, recover Y_(j+1) from the third identity after recovering X_1..X_4 from the first four triangular equations.

Define w(s)=(d-s+1)(s+1), z(s)=(d-s+1)s, a(s)=(s-r)(u+d-s+2). If <f,X> denotes the coefficient dot product, then V=<w,X>, Q=<z,Y>, A=(<aw,X>+<az,Y>)/(2u(2u+1)). Their degrees are <=4. This is an exact observer factorization for these fixed-parameter readouts and their MO quadratic recombination, for every finite precision. It is not a quotient of the entire branch history, nor a certificate for arbitrary future operations. Retain original parameters and boundary ports.

## 2. Complete resonance classification and repair

Using h=2d+2-p-r0 and m0=d-2r0 gives lambda=6p-d-3m0-4. Since 0<=m0<=(d-4)/3 and m0 has the same parity as d, for j=0..3 the integer d+3m0+4-j lies strictly between 0 and 2p. Hence p divides lambda+j iff d+3m0+4-j=p; this forces j odd. Only j=1 or 3 can resonate, at most one, and at resonance lambda+j=5p has valuation exactly one because p>5.

Thus in nonresonant labels, X_0 and boundary ports modulo p^k reconstruct all ten moments modulo p^k. In resonant labels there are two exact options:
* keep the extra moment X_(j+1) at the unique singular pivot and use all data at the target precision;
* retain X_0 and boundary ports one digit higher, modulo p^(k+1). Recover preceding moments at that precision. The canonical representative of the triangular numerator at the resonant equation is divisible by p; divide by p and multiply by 5^(-1) modulo p^k. All subsequent pivots are units at target precision. This exactly restores the lost digit without retaining a separate moment. The numerator representative choice changes the quotient by a multiple of p^k only.

For the MO normalized long tail at target precision p^(k-1), the resonance option needs p^k there, rather than the usual lower precision. If obtained by dividing unnormalized products by p, compute those products one further digit; alternatively stream normalized seed directly as MO. No blanket one-digit speedup is claimed for resonant labels. The endpoint terms and exact division are necessary; this is a finite-precision residual repair, not an assumption of vanishing residue.

The scalar X_0 can be accumulated with the original recurrence and endpoints, using a constant number of ring elements; reconstruction needs four triangular equations, one unit inverse for Y_0, four linear updates and fixed-degree dot products, independent of interval length. A streaming implementation still takes O(v-l+1) recurrence steps once its initial state is available; computing initial state and inverses must be counted. A faster scalar-sum evaluation is open. We have reduced the coupled moment problem, not yet proved sublinear time or uniform nonvanishing.

## 3. Executed exact checks

Two BigInt implementations were run over all 2130 legal labels at primes 7..101 and k=1,2,3. Each compares the full interval, prefix through e=min(h,m0+1), and nonempty normalized tail e+1..h. First implementation retains the extra moment at resonance, checks its triangular equation, reconstructs all ten moments and verifies V,Q and the unnormalized A numerator against direct weighted sums. 17094 interval/precision comparisons, plus 40 at k=3 over all 15 MO valuation-two labels. No mismatch. Resonant label counts by pivot j=0,1,2,3: [0,144,0,137]; first j=1 label (p,d,h,r0)=(7,4,1,2), first j=3 label (11,7,2,3). Second implementation uses a single scalar with one extra p digit as above, independently tests all ten moments for the same 17094+40 interval/precision comparisons; 2307 small-domain interval comparisons involve resonance. No mismatch. The following is the executed second implementation (first implementation uses the separately retained true X_(j+1) at resonance instead of quotient repair; its extra direct readout checks follow the displayed polynomial dot products).

~~~js
function liftCheck(){
const mod=(x,n)=>(x%n+n)%n;
function inv(x,n){let a=mod(x,n),b=n,u=1n,v=0n;while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}if(a!==1n)throw Error("nonunit");return mod(u,n)}
const choose=(n,j)=>{let c=1n;for(let i=0;i<j;i++)c=c*BigInt(n-i)/BigInt(i+1);return c};
function test(p0,d0,h0,k){
const p=BigInt(p0),d=BigInt(d0),h=BigInt(h0),r0=2n*d+2n-p-h,r=r0+p,m0=d-2n*r0,m=m0-2n*p,u=d-r,n=p**BigInt(k),H=n*p,N=H*p,e=h<m0+1n?h:m0+1n,lambda=r-h-2n*m-2n,ct=h*m+r*(m+2n);
let R=1n,M=1n,P=0n,T=[],B=[];
for(let s=0n;s<=h;s++){T.push(mod(R*M,N));B.push(mod(R*P,N));if(s<h){P=M;M=mod(M*(m-s)*inv(m+s+3n,N),N);R=mod(R*(h-s)*inv(s+1n-r,N),N)}}
const res=[0,1,2,3].find(i=>mod(lambda+BigInt(i),p)===0n);
if(res!==undefined&&(res%2!==1||lambda+BigInt(res)!==5n*p))throw Error("unexpected resonance");
const poly=(j)=>{let c=Array(j+3).fill(0n);for(let i=0;i<=j;i++){let z=choose(j,i);c[i]+=z*h*m;c[i+1]-=z*(h+m);c[i+2]+=z}c[j]+=r*(m+2n);c[j+1]-=m+2n-r;c[j+2]-=1n;return c};
let checks=0;
for(const [l,v,scale] of [[0n,h,1n],[0n,e,1n],...(e<h?[[e+1n,h,p]]:[])]){
const t=s=>{let x=T[Number(s)];if(x%scale)throw Error("tail");return mod(x/scale,H)},b=s=>{let x=B[Number(s)];if(x%scale)throw Error("tail");return mod(x/scale,H)};
const tm=Array(5).fill(0n),bm=Array(5).fill(0n);
for(let s=l;s<=v;s++)for(let j=0;j<=4;j++){tm[j]=mod(tm[j]+s**BigInt(j)*t(s),H);bm[j]=mod(bm[j]+s**BigInt(j)*b(s),H)}
const at=j=>(h-v)*(m-v)*t(v)*(v+1n)**BigInt(j)-(l-r)*(m+l+2n)*t(l)*l**BigInt(j);
let L=l>1n?l:1n;
const bb=L>v?0n:(h-v)*(m-v+1n)*b(v)-(L-r)*(m+L+1n)*b(L);
const eps=l===0n?t(0n):0n;
let z=res===undefined?n:H;
const x=[mod(tm[0],z)],y=[];
for(let j=0;j<4;j++){let c=poly(j),rhs=mod(at(j)-x.reduce((a,b,i)=>a+c[i]*b,0n),z);if(j===res){if(rhs%p)throw Error("nondivisible");z=n;x.push(mod((rhs/p)*inv(5n,z),z))}else x.push(mod(rhs*inv(c[j+1],z),z))}
y.push(mod(((lambda*(m+2n)-ct)*x[0]+at(0)+bb-lambda*(m+2n)*eps)*inv(2n*(m+1n)*(r-m-1n),n),n));
for(let j=0;j<4;j++)y.push(mod((m+1n)*y[j]-(m+2n)*(x[j]-(j===0?eps:0n))-x[j+1],n));
if(x.some((a,i)=>mod(a,n)!==mod(tm[i],n))||y.some((a,i)=>a!==mod(bm[i],n)))throw Error("moment");
checks++;
}
return {checks,res};
}
function prime(p){for(let i=2;i*i<=p;i++)if(p%i===0)return false;return true}
let labels=0,checks=0,rc=0;
for(let p=7;p<=101;p++)if(prime(p))for(let d=4;d<p;d++)for(let r=Math.ceil((d+2)/3);r<=Math.floor(d/2);r++){let h=2*d+2-p-r;if(h<0||h>=r)continue;labels++;for(let k of [1,2,3]){let z=test(p,d,h,k);checks+=z.checks;if(z.res!==undefined)rc+=z.checks}}
let anomalies=[[23,18,7],[269,240,100],[281,180,16],[293,252,97],[317,212,29],[401,305,101],[419,398,185],[457,276,4],[457,380,134],[461,284,11],[491,409,162],[599,442,105],[617,440,89],[631,478,126],[677,498,90]];
let extra=0;for(let [p,d,h] of anomalies)extra+=test(p,d,h,3).checks;
return {labels,checks,resonantIntervalChecks:rc,extra};
}
console.log(liftCheck());
~~~

Actual second output: {"labels":2130,"checks":17094,"resonantIntervalChecks":2307,"extra":40}.

## 4. Next

Analyze X_0 as a scalar terminating 3F2-type sum (including its interval endpoints) using contiguous relations, product-tree or fast recurrence evaluation with complete precision accounting. Check whether the two resonance lines admit closed scalar formulas. The MB cofactor list for MO's 15 valuation-two anchors still requires evaluation of full H(pk), not merely H(-p) or the moment identity; do not treat this result as their exclusion. Mother finite certificate remains d<=5100, same-budget unbounded witness and triple nonzero open. No formal task/Result or independent review claimed.
