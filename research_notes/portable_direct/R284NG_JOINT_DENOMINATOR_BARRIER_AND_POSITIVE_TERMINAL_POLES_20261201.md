# R284NG - Minimal joint denominator and sharp leading-order barrier; positive terminal-pole witnesses

2026-12-01. Author proof and executed JavaScript BigInt arithmetic; NOT_REVIEWED. Auxiliary arithmetic for the frozen R284 residual, not native spatial attribution. Existing directed researcher EM-DIRECT-0C386E, MCP-8cd6c4fa26b9459d923ff73ba0082220, RA-B82240E8488EF5A1DA5186C4; original registration r1-20261124-0256-r284gd-session-v1 read SUCCEEDED, no formal claim or RUN established. Owner request r1-20261201-1800-owner-leased-read SUCCEEDED, inventory INV-2cd2e65e395f75136709e153cf274934 at 2026-12-01T10:01:41.512376Z, 552 tasks, no LEASED rows. Source changed during read; snapshot only, no live execution authority or shared task mutation. Global canonical main b0b0fd6508adcc02d3c6878375ae597f1c6a970f both entry blobs matched immutable read. Source control snapshot adeb0b5fce4acb959d93374b5548caeef5a5ea53. Global P000 V4 projection canonical blob matched; Source P000 V5, Heartbeat companion, ACTIVE worldview, joint observer preservation, current portable and residual protocol and research method read.

Frozen science: NF@573edde9f3eed71d32626e97e2e09298e7194c43:research_notes/portable_direct/R284NF_FACTORIAL_DENOMINATOR_AND_ENDPOINT_BRIDGE_20261201.md; LD@fd82f610a40ba5249e5d5d5da05d6e58ba6bae99:research_notes/portable_direct/R284LD_COMPLEMENTARY_DOUBLE_FIBER_DEFLATION_20261129.md; LY@6d9a455c60662f43b08232e3c07a1ace8ce1da04:research_notes/portable_direct/R284LY_LOCAL_POLE_REMOVAL_AND_SUBROUGH_PRIME_BAND_20261130.md; inherited KC, NE and other NF dependencies unchanged. No claim of novelty across entire repository. LY's moving boundary is a negative-fiber normalization with numerator cancellation; the new witnesses here are direct positive-budget terminal poles, with a different sign and valuation mechanism.

## 1. Exact minimal joint carrier and obstruction to further leading-term improvement

For integer d>=4 and q in J_d=[ceil(4d^2/5),floor(4d^2/3)], let u=q+d, m=2q+d, R_n(k)=prod_{i<k}(n-i)/(n+i+3), L=lcm(1,...,d), B_n=binom(n+d+2,d)L and S=B_u B_m. By NF U_k=B_u R_u(k), M_l=B_m R_m(l) are integers. Retain the exact two joint branches A_k=R_u(k)R_m(d-k) (0<=k<=d) and B_k=R_u(k)R_m(d-k-1) (0<=k<d), and the endpoint R_u(d)=A_d. The least positive common denominator of all these unweighted rational coordinates is exactly

  J=S/gcd(S,{U_k M_(d-k)}_{k=0..d},{U_k M_(d-k-1)}_{k=0..d-1}).

Proof: if all scaled numerators are a_i, the denominator of a_i/S in lowest terms is S/gcd(S,a_i); their lcm is S/gcd(S,a_1,...,a_N). All raw directions are retained; no summation is dropped. Let H=2u(2u+1)(4m+2). Then HJ normalizes all V,Q,A,E,W,Z of LD, since their scalar denominators divide H, and (HJ)^2 C is integral. This is a valid, not necessarily minimal, carrier for the final summed residual. Gcd implementation: O(d) large-integer multiplications and gcd operations after NF prefix construction; not a unit-cost bit bound.

There is a sharp leading-order obstruction for common denominators preserving all raw joint coordinates. For any prime p>3d+1, neither L nor d! has a p factor. Thus v_p(B_n)=v_p(P_n) where P_n=prod_{i<d}(n+i+3). No p divides both a denominator factor n+i+3 and a numerator factor n-j, as their positive difference i+j+3 is at most 2d+1. Hence the endpoint R_n(d) has exact denominator valuation v_p(B_n). Moreover the two denominator intervals for u,m cannot both contain a multiple of p: if p divides u+i+3 and m+j+3, then p divides (m+j+3)-2(u+i+3)=j-2i-d-3, a nonzero integer of magnitude <=3d+1. Thus the two endpoints A_0,A_d force the *sum* v_p(B_u)+v_p(B_m). Since J divides S, equality holds at every p>3d+1. It also holds for the weighted raw branches, as endpoint factor d+1 is a p-unit.

For p<=3d+1, the binomial floor formula bounds v_p(B_n)<=floor(log_p(n+d+2))+floor(log_p d). The total small-prime logarithmic mass of S is O(d) uniformly in q: each p contributes O(log d) and the elementary Chebyshev pi(3d+1)=O(d/log d) suffices (also used in LD). Therefore log(S/J)=O(d). Since log P_n=2d log d+O(d), log d!=d log d+O(d), log L=O(d) (KT/NF), log S=2d log d+O(d), and

  log J=2d log d+O(d) uniformly for all legal q.

Hence direct joint denominator minimization can improve the linear term, not the leading coefficient of 4d log_2 d for the squared-carrier precision argument from NF/NE. H polynomial in d contributes only O(log d). This is a bound on exact common-denominator representations of the raw joint coordinates; cancellations after summation, other integral representations, or an arithmetic nonzero lower bound for C are not ruled out.

## 2. Two direct positive terminal-pole witnesses

LD notation: l=d-k, a=(k+1)(l+1)A_k, b=(k+1)l B_k if l>0, else 0; v=(u-k)(u+k+2)/(2u(2u+1)); V=sum a, Q=sum b, A=sum v(a+b); E=R_u(d) q(2d+3)(m+2)/(2(2u+1)(4m+2)), W=A+E, Z=qA+Q+V; C=3q(4q+3d+1)^2 WQ-32(3q+d+1)Z^2.

Theorem U. If p is prime, p divides x=q+2d+2, p>3d+1 and p!=6d+7, then v_p(C)=-2v_p(x). Proof: modulo p, u=-d-2, m=-3d-4. All u-prefix denominators except the final u+d+2=x are units, since their residues i-d+1 are nonzero in magnitude <p for i<d-1. All u-prefix numerator factors are units (magnitudes d+2 through 2d+1). Every m-prefix denominator is a unit (magnitudes 2d+2 through 3d+1). H is a unit: u,2u+1 are units and 4m+2=-2(6d+7) modulo p; for p>3d+1 the only possible odd prime divisor of 6d+7 in this range is 6d+7 itself (d>=4, any proper odd divisor <=(6d+7)/3<3d+1). The only singular joint branch is a at k=d. Q is integral; A is integral since v at k=d contains x. E has at most this one pole. Thus xQ,xA are zero mod p, xZ=(d+1)x R_u(d) is a unit mod p, and

  x^2 C = -32(3q+d+1)(d+1)^2 (x R_u(d))^2 (mod p).

Here 3q+d+1=-5(d+1) mod p is a unit. This proves the exact negative valuation, not just nonvanishing.

Theorem M. If p divides q+d+1 and p>2d+3, then v_p(C)=-2v_p(q+d+1). Use x=m+d+2=2(q+d+1); v_p(x)=v_p(q+d+1). Mod p u=-1, m=-d-2. The only singular prefix denominator is the last m factor x, all m numerators units (magnitudes d+2 through 2d+1); all u denominator factors and H units (4m+2=-2(2d+3)). Only a at k=0 is singular; Q is integral, E integral, A has xA=v_0 xV mod p with v_0=(u+2)/(2(2u+1))=-1/2 mod p. Consequently xZ=(d+3)xV/2 is a unit, and

  x^2 C = -32(3q+d+1)(d+1)^2 ((d+3)/2)^2 (x R_m(d))^2 (mod p).

Again 3q+d+1=-2(d+1) mod p is a unit. The proof retains the two joint branches and endpoint; WQ has lower pole order than Z^2 and cannot cancel its leading residue.

Necessary condition for a legal integer zero: every prime divisor of q+d+1 is <=2d+3, and every prime divisor of q+2d+2 is <=3d+1 or equals 6d+7. These are two coupled smoothness restrictions on numbers a distance d+1 apart. They do not alone imply empty residual set. Trial division was used only for finite evidence; no polynomial-in-log(d) factoring complexity claim. If a qualifying prime is provided, the proof certificate consists of its primality, divisibility and the threshold; the leading residue need not be evaluated to establish C!=0.

## 3. Executed checks

Exact BigInt: 291 joint carrier points: d=4..100 and q=ceil(4d^2/5),d^2,floor(4d^2/3); computed the gcd, checked integrality of each scaled prefix, endpoint gcd compatibility, and absence of factors >4d+6 in removed gcd. Maximum removed gcd bitlength 406. Samples [d,q,bitlength(S),bitlength(J),bitlength(S/J)]:
[10,100,126,85,42], [25,625,395,297,99], [50,2500,897,710,188], [100,10000,1983,1629,355].
Proof gives stronger prime threshold 3d+1; finite check used 4d+6, not claimed otherwise.

Exhaustively trial-factored both terminal coordinates on all 7957 legal q for d=4..35. 6076 distinct (d,q) had at least one qualifying witness, with 8161 labeled witnesses (3781 U,4380 M). For the 100 NF certified root-neighbor endpoints d=5601..5650, 89 had at least one, 126 labeled witnesses (60 U,66 M). All 8287 witnesses evaluated by original prefix p-adic valuation/unit extraction and full scaled residual modulo p, compared against the terminal residue formulas, all nonzero and exactly matching. All 11 uncovered NF endpoints (not zeros, NF sign certificates remain):
(5603,33473192),(5603,33473193),(5607,33521021),(5614,33604802),(5619,33664710),(5621,33688688),(5632,33820719),(5634,33844753),(5644,33965049),(5648,34013226),(5649,34025275).
Example U d=5601 q=33449291 p=6692099, scaled p^(2e) C mod p=3770805; M d=5602 q=33461241 p=117841, residue=84119.
No new adjacent sign scan or finite-range extension. Inherited KC/NF full exclusion through d=5650 remains conditional on their earlier theorem; no independent review or shared Result freeze.

## 4. Reproduction

The following compact reproduction uses the executed BigInt functions and exact same inputs. Obtain rows from the first fenced JSON array of NF at its frozen pin; each row begins [d,q,...]. The functions and loops were executed in the connector JavaScript runtime, with the summary above. Print optional individual witness residues using check.

~~~js
function gcd(a,b){while(b)[a,b]=[b,a%b];return a<0n?-a:a}
function bit(x){return x.toString(2).length}
function joint(d,q){let D=BigInt(d),u=BigInt(q+d),m=BigInt(2*q+d);let F=1n,L=1n;for(let i=1n;i<=D;i++){F*=i;L=L/gcd(L,i)*i}
function build(n){let P=1n;for(let i=0n;i<D;i++)P*=n+i+3n;let B=P/F*L,arr=[B];for(let i=0n;i<D;i++){let a=arr.at(-1)*(n-i),b=n+i+3n;if(a%b)throw Error("noninteger");arr.push(a/b)}return [B,arr]}
let [B,U]=build(u),[K,M]=build(m),S=B*K,G=S;for(let k=0;k<=d;k++){let l=d-k;G=gcd(G,U[k]*M[l]);if(l)G=gcd(G,U[k]*M[l-1])}
let J=S/G;if(S%J)throw Error("div");let endpoint=gcd(S,gcd(U[d]*K,B*M[d]));if(G<=0n||endpoint%G)throw Error("endpoint");let z=G;for(let p=2;p<=4*d+6;p++)while(z%BigInt(p)===0n)z/=BigInt(p);if(z!==1n)throw Error("large factor removed");
return [bit(S),bit(J),bit(G)]}
function factors(n){let a=[];for(let p=2;p*p<=n;p+=p===2?1:2){if(n%p===0){let e=0;while(n%p===0){e++;n/=p}a.push([p,e])}}if(n>1)a.push([n,1]);return a}
function witnesses(d,q){let a=[];for(let [p,e] of factors(q+2*d+2))if(p>3*d+1&&p!==6*d+7)a.push([0,p,e]);for(let [p,e] of factors(q+d+1))if(p>2*d+3)a.push([1,p,e]);return a}
function check(d0,q0,type,p0,e){let d=BigInt(d0),q=BigInt(q0),p=BigInt(p0),u=q+d,m=2n*q+d,x=type===0?q+2n*d+2n:2n*(q+d+1n),scale=p**BigInt(e);
const mod=x=>(x%p+p)%p;function inv(x){let a=mod(x),b=p,s=1n,t=0n;while(b){let z=a/b;[a,b]=[b,a-z*b];[s,t]=[t,s-z*t]}if(a!==1n)throw Error("nonunit");return mod(s)}
function strip(n){let e=0;while(n%p===0n){n/=p;e++}return [e,mod(n)]}
function pre(n){let arr=[[0,1n]],v=0,z=1n;for(let i=0n;i<d;i++){let [a,b]=strip(n-i),[c,f]=strip(n+i+3n);v+=a-c;z=mod(z*b*inv(f));arr.push([v,z])}return arr}
let U=pre(u),M=pre(m),Z=0n,A=0n,V=0n,Q=0n;
function mul(a,b=[0,1n]){let v=a[0]+b[0]+e;if(v<0)throw Error("negative scaled valuation");return v===0?mod(a[1]*b[1]):0n}
for(let k=0;k<=d0;k++){let l=d0-k,i=BigInt(k),j=BigInt(l),a=(i+1n)*(j+1n)*mul(U[k],M[l]),b=l?(i+1n)*j*mul(U[k],M[l-1]):0n;V=mod(V+a);Q=mod(Q+b);A=mod(A+(u-i)*(u+i+2n)*(a+b)*inv(2n*u*(2n*u+1n)))}
let E=mod(mul(U[d0])*q*(2n*d+3n)*(m+2n)*inv(2n*(2n*u+1n)*(4n*m+2n)));Z=mod(q*A+Q+V);
let got=mod(3n*q*(4n*q+3n*d+1n)**2n*(A+E)*Q-32n*(3n*q+d+1n)*Z*Z);
let n=type===0?u:m,r=1n;for(let i=0n;i<d;i++){r=mod(r*(n-i));if(i<d-1n)r=mod(r*inv(n+i+3n))}
let expected=mod(-32n*(3n*q+d+1n)*(d+1n)**2n*r*r*inv(x/scale)**2n*(type===0?1n:mod((d+3n)*inv(2n))**2n));
if(got===0n||got!==expected)throw Error("witness mismatch "+[d0,q0,type,p0,e,got,expected]);return Number(got)}
let stats={joint:0,maxRemovedBits:0,samples:[],small:{points:0,covered:0,witnesses:0,byType:[0,0]},large:{points:0,covered:0,witnesses:0,byType:[0,0]},largeRows:[]};
for(let d=4;d<=100;d++){for(let q of [Math.ceil(4*d*d/5),d*d,Math.floor(4*d*d/3)]){let z=joint(d,q);stats.joint++;stats.maxRemovedBits=Math.max(stats.maxRemovedBits,z[2]);if(q===d*d&&[10,25,50,100].includes(d))stats.samples.push([d,q,...z])}}
for(let d=4;d<=35;d++)for(let q=Math.ceil(4*d*d/5);q<=Math.floor(4*d*d/3);q++){let w=witnesses(d,q),s=stats.small;s.points++;if(w.length)s.covered++;for(let [t,p,e] of w){check(d,q,t,p,e);s.witnesses++;s.byType[t]++}}
for(let [d,q] of rows)for(let Q of [q,q+1]){let w=witnesses(d,Q),s=stats.large;s.points++;if(w.length)s.covered++;let rr=[];for(let [t,p,e] of w){let z=check(d,Q,t,p,e);s.witnesses++;s.byType[t]++;rr.push([t,p,e,z])}stats.largeRows.push([d,Q,rr])}
console.log(JSON.stringify(stats));
~~~

## 5. Next

Study a fixed number of inward terminal-pole offsets, where only a short tail of joint terms is singular. Prove explicit nonzero leading pole residues except for finite algebraic exceptions; then ask for uniform prime supply to these neighboring coordinates on NC's root-window residuals. Combine the two coupled smoothness restrictions with the earlier complementary prime observers. Seek cancellation-aware denominators for the *summed residual* rather than attempting to reduce the leading coefficient by any exact carrier preserving all raw coordinates. Mother unbounded exclusion remains open.
