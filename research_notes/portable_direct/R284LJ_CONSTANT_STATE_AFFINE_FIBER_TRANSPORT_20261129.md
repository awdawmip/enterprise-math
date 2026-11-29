# R284LJ — Constant-state affine transport for all complementary double fibers

2026-11-29. Author proof and exact modular author checks; NOT_REVIEWED. Auxiliary signed residual arithmetic, not native spatial attribution. Own researcher EM-DIRECT-0C386E / TASK_RESEARCH, session MCP-8cd6c4fa26b9459d923ff73ba0082220, Activity RA-B82240E8488EF5A1DA5186C4. Original registration r1-20261124-0256-r284gd-session-v1 SUCCEEDED; recovery r1-20261129-1555-own-recovery returned no RUN and no protected execution authority. LEASED inventory r1-20261129-1555-owner-leased SUCCEEDED, as_of 2026-11-29T07:57:24.491903Z, 550 tasks, empty LEASED filter, Source 11815404707de9c94122fda52fe87b7069cc23ad, snapshot INV-c86f618b79da54a39feac91c6d070eb2. Source advanced during observation; no live write authority inferred. Independent own unfinished line, no shared claim mutation. Global entries both verified at 8bb3ce0ea1d6e8b85fc197e72a913cd52c84dd46; ACTIVE worldview, global P000 V4 and Source P000/foundation, current portable, residual, informed research and method rules consulted.

Frozen scientific inputs (no repinning): LI 4a5c8f8e286541b01380a3719673be4217723db4:research_notes/portable_direct/R284LI_ROUGH_FIBER_JACOBI_AND_TRANSPORT_20261129.md; LH 425f7d99a96f3b1f8e164ec66618f8c0a8ab6413:research_notes/portable_direct/R284LH_FIXED_GAP_QUADRATIC_MODULAR_OBSERVER_20261129.md; LD fd82f610a40ba5249e5d5d5da05d6e58ba6bae99:research_notes/portable_direct/R284LD_COMPLEMENTARY_DOUBLE_FIBER_DEFLATION_20261129.md. Reuse their pinned underlying inputs, do not rerun the inherited d<=5000 sign bridge. No claim of independent review or global novelty.

## 1. Exact finite-state moment quotient

For d>=4, r in I_d=[ceil((d+2)/3),floor(d/2)] intersect Z, set m=d-2r>=0, j=3r-d>=2, U=2m+j+1, M=m+1. There are four streams: (L,K,g)=(U,M,j),(M,U,j),(U,M,j-1),(M,U,j-1). In each let c=g+2K+1 and define

f(a)=(-1)^a binom(2L,a) Beta(g+a,2K+1), a=0,...,2L;
F_h=sum_{a=0}^L a^h f(a), B=f(L), with a^0=1 including a=0.

LH's original branch weights are (L-a)(K+g+a) times either 1 or (U^2-t^2)/J, J=2(U-1)(2U-1), t=L-a for the first branch and t=K+g+a for the second. They vanish at a=L, so inclusive cutoff L preserves the original branch exactly. Each weighted output is a polynomial moment of degree at most four multiplied by mu*(-1)^(g-1), mu=2 or 1. The following quotient suffices for these outputs and every forward transition along the same fixed d: the pair (F_0,B) per stream, retaining its stream label and parameters.

Exact ratio: (a+1)(a+c) f(a+1)=(a-2L)(a+g) f(a). Set D(a)=a(a+c-1). For k>=0 the finite telescoping difference gives

sum_{a=0}^L P_k(a) f(a)=-L(L+g)(L+1)^k B,
P_k(a)=(a-2L)(a+g)(a+1)^k-a(a+c-1)a^k.

The a^(k+2) coefficients cancel exactly, and the coefficient of a^(k+1) is k-2L-2K. Thus F_{k+1} is uniquely obtained from F_0,...,F_k,B by division by k-2L-2K, for 0<=k<=5. The full boundary term is retained. No truncation or positivity approximation is used.

## 2. Constant-state neighboring transport (both streams)

For r->r+1 (m>=2), g'=g+3, L'=L-l, K'=K-k where (l,k)=(1,2) in first streams and (2,1) in second streams. Write H=(2L)_falling_{2l}(2K)_falling_{2k} and

N(a)=(2L-a)_falling_{2l} (g+a)_rising_3.

Factorial cancellation gives f_new(a)/f(a)=N(a)(g+a+2K)/H for k=2, and N(a)/(H(a+c)) for k=1. This is an identity for all old a<=L' and extends to old a<=L using zero binomial values when necessary. The first case has degree six, so F_0,...,F_6 suffice to sum over old cutoff L.

Second case: polynomial division N(a)=(a+c)Q(a)+N(-c) gives degree-six Q. The first-order ratio also gives exactly

(c+2L)(c-g) sum_{a=0}^L f(a)/(a+c)
=(2L+c-g)F_0+(L+1)f(L+1)
=(2L+c-g)F_0-L(L+g) B/(L+c).

Proof: divide (a-2L)(a+g) by a+c; its remainder is (c+2L)(c-g); sum (a+1)f(a+1), and subtract F_1. IMPORTANT: c+2L=T+1 can be one above the inherited modulus bound Y=2d+2, so naive reciprocal-sum division is invalid over some rough moduli. Cancel it BEFORE modular reduction:
N(-c)/[(c+2L)(c-g)]
= -(c+2L-1)(c+2L-2)(c+2L-3)(c-g-1)(c-g-2) = H_c.
Then the sum of N(a) f(a)/(a+c) is exactly sum Q_i F_i + H_c[(2L+c-g)F_0-L(L+g)B/(L+c)]. No T+1 denominator is used.

In each case divide by H and subtract the l old endpoint terms a=L-l+1,...,L multiplied by the exact new/old ratio. Obtain f(L-i) for i<=l by backwards use of the same ratio and multiply f(L-l) by the new/old ratio to obtain the new B. This yields F'_0,B' with a bounded number of ring operations and unit inverses, independent of d,j. It applies to both g=j and g=j-1.

All denominator factors are positive in absolute value and <=Y on the legal transitions. For moments, 2L+2K>=8 and 0<=k<=5; for transition factorials old m>=2 implies L>l,K>k; for endpoint backward ratios a>=L-l+1 and a<=L, all factors are nonzero; a+c<=T=2L+2K+g<=Y. LI's X transport factors, J and E denominators are units as already established. Thus the algorithm is valid over every modulus n>1 all of whose prime factors exceed Y, not just fields; prime powers and composite moduli included. The symbolic cancellation is essential for the full modulus domain.

## 3. Affine initialization, exact coefficient sweep, complexity

At first r0=ceil((d+2)/3), j0=2,3,or4, whenever I_d is nonempty. Let X0=X(m0,j0) as in LI. Each stream B is rational in m0 or a rational multiple of formal X0 by LH's boundary formulas. The initial F_0 also has this affine form: use LH's signed prefix identity with polynomial P(b)=(2L-b+1)_rising_{g-1}, no extra weights, then add B to include a=L. Explicitly, with T=2L+2K+g and H_p the LH prefix polynomial,
F_0= H_p(2L)/(2K+1)_rising_g + B[1-H_p(L)/(L+1)_rising_{g-1}].
Since g<=4, initialization takes bounded ring arithmetic with no evaluation of X0. All moment/transition formulas are linear in F_0,B, so carry their two affine coefficients separately. Transport X_r=t_r X0 via LI's exact ratio, starting t_r0=1. Obtain V*,Q*,A*,E* from the four stream outputs and original E endpoint formula. Compute Z*= -r A*+Q*+V*, W*=A*+E*. The full LD jet is
S=-3r(5m+2j+1)^2 W*Q*+32(j-1)(Z*)^2
= C_r+B_r X0+A_r X0^2.
This uses the same formal X0 across all labeled fibers; to express in X_r divide the linear coefficient by t_r and the quadratic by t_r^2 (units). Discriminant square class is unchanged by this unit-coordinate scaling.

For one common rough modulus n, all labeled jet coefficients need O(|I_d|)=O(d) ring operations and unit inversions, O(1) live ring elements beyond scalar parameters and streaming output, with no factorial evaluation. LI's per-fiber O(j^2) prefix method, if independently applied to all fibers, uses O(d^3) arithmetic operations in its stated upper-bound implementation; this is a new linear-arithmetic upper bound for the whole sweep, not a lower-bound claim for LI or a bit-time guarantee. If actual jet evaluations are desired, evaluate X0 once (O(d) elementary factorial operations or an equivalent method). If distinct candidate rough parts are used, one can take their product as a common modulus, then reduce each output by its own labeled modulus. Its bit length, construction, modular inversions and output costs must be counted separately; no unqualified bit complexity speedup or uniform integer exclusion follows. This is an observer-preserving signed BRC quotient with a forward lease, not a complete original branch-state representation and not a positive mass argument.

## 4. Executed exact checks

For every d=4..100 with nonempty I_d, take the least prime p>2d+2 and moduli p,p^2,1009p (1009>2d+2). At each fiber compare the propagated F_0,B of each of the four streams to a direct signed sum using the independent term ratio; compare V*,Q*,A*,E* to the full original LD product-rule derivative implementation, including endpoint; compare t_r X0 to direct factorial evaluation. All arithmetic exact BigInt modulo n. Two implementations are author checks, not independent review. Additional sweeps d=300,1000,5000 use prime modulus and verify coefficient-only mode gives identical coefficients to evaluated mode; these larger sweeps are execution checks, not full independent crosschecks or q+r-conditioned exclusion data. Actual output:
```json
{
  "domains": 288,
  "fibers": 2451,
  "transitions": 2163,
  "checks": 2451,
  "large": [
    {
      "d": 300,
      "p": 607,
      "fibers": 50,
      "transitions": 49,
      "first": {
        "r": 101,
        "coeff": [
          "317",
          "48",
          "313"
        ],
        "actual": "157",
        "X": "377"
      },
      "last": {
        "r": 150,
        "coeff": [
          "198",
          "481",
          "278"
        ],
        "actual": "453",
        "X": "14"
      },
      "coefficientOnly": true
    },
    {
      "d": 1000,
      "p": 2003,
      "fibers": 167,
      "transitions": 166,
      "first": {
        "r": 334,
        "coeff": [
          "902",
          "177",
          "731"
        ],
        "actual": "820",
        "X": "1503"
      },
      "last": {
        "r": 500,
        "coeff": [
          "1019",
          "506",
          "1276"
        ],
        "actual": "614",
        "X": "232"
      },
      "coefficientOnly": true
    },
    {
      "d": 5000,
      "p": 10007,
      "fibers": 833,
      "transitions": 832,
      "first": {
        "r": 1668,
        "coeff": [
          "3108",
          "49",
          "5491"
        ],
        "actual": "8624",
        "X": "6831"
      },
      "last": {
        "r": 2500,
        "coeff": [
          "6501",
          "9607",
          "6720"
        ],
        "actual": "8790",
        "X": "7275"
      },
      "coefficientOnly": true
    }
  ]
}
```
For the small domains this is 2451 fiber-wise full jet checks, 9804 component comparisons, 19608 base/boundary comparisons, and 2163 transitions of four labeled streams. No actual extension of d<=5000 positive-budget proof, no new global forced nonsquare claim.

## 5. Reproduction (standalone JavaScript BigInt)

```js
function sweep(d0,p,verify=true,evaluate=true){
 const d=BigInt(d0),mod=a=>(a%p+p)%p;
 function inv(a){let b=p,x=1n,y=0n;a=mod(a);while(b){let q=a/b;[a,b]=[b,a%b];[x,y]=[y,x-q*y]}if(a!==1n)throw Error("nonunit");return mod(x)}
 const add=(a,b)=>[mod(a[0]+b[0]),mod(a[1]+b[1])],scale=(a,k)=>a.map(v=>mod(v*k)),sub=(a,b)=>add(a,scale(b,-1n));
 const pa=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>mod((a[i]||0n)+(b[i]||0n)));
 const pm=(a,b)=>{let z=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]=mod(z[i+j]+a[i]*b[j]);return z};
 const pe=(a,x)=>a.reduceRight((s,v)=>mod(s*x+v),0n);
 const rf=(a,k)=>{let z=1n;for(let i=0;i<k;i++)z=mod(z*(a+BigInt(i)));return z};
 const ff=(a,k)=>{let z=1n;for(let i=0;i<k;i++)z=mod(z*(a-BigInt(i)));return z};
 const parity=x=>x%2n===0n?1n:-1n,lin=(poly,mom)=>poly.reduce((s,v,i)=>add(s,scale(mom[i],v)),[0n,0n]),quad=(a,b)=>[mod(a[0]*b[0]),mod(a[0]*b[1]+a[1]*b[0]),mod(a[1]*b[1])];
 function initialize(L,K,g,first,m,j){
  let U=2n*m+j+1n,T=2n*L+2n*K+g;
  let B=first?[mod(parity(U)*rf(U+1n,Number(j)-2)*inv(ff(U,Number(j)-1))),0n]:[0n,1n];
  if(g===j)B=scale(B,mod((L+j-1n)*inv(L+j+2n*K)));
  let vals=Array.from({length:Number(g)},(_,b)=>rf(2n*L-BigInt(b)+1n,Number(g)-1)),cs=[],f=1n;
  while(vals.length){let k=cs.length;if(k)f=mod(f*BigInt(k));cs.push(mod(vals[0]*inv(f)));vals=vals.slice(1).map((v,i)=>mod(v-vals[i]))}
  function H(b){return mod((T-b)*cs.reduce((s,v,k)=>mod(s+v*ff(b,k)*inv(T-BigInt(k))),0n))}
  let A=mod(H(2n*L)*inv(rf(2n*K+1n,Number(g))));
  return {L,K,g,B,sum:add([A,0n],scale(B,1n-mod(H(L)*inv(rf(L+1n,Number(g)-1))))),first};
 }
 function moments(st,h=6){
  const {L,K,g,B,sum}=st,c=g+2n*K+1n,out=[sum];let a=[-2n*L*g,g-2n*L,1n],v=[1n];
  for(let k=0;k<h;k++){let P=pm(a,v);P[k+1]=mod(P[k+1]-(c-1n));P[k+2]=mod(P[k+2]-1n);if(P[k+2]!==0n)throw Error("degree");
   let rhs=scale(B,mod(-L*(L+g)*(L+1n)**BigInt(k)));out.push(scale(sub(rhs,lin(P.slice(0,k+1),out)),inv(BigInt(k)-2n*L-2n*K)));v=pm(v,[1n,1n]);}
  return out;
 }
 function backward(st,a,val){let {L,K,g}=st,c=g+2n*K+1n;return scale(val,mod(a*(a+c-1n)*inv((a-1n-2n*L)*(a-1n+g))))}
 function advance(st){
  const {L,K,g,B}=st,c=g+2n*K+1n,l=st.first?1n:2n,k=3n-l;
  let mom=moments(st),N=[1n];for(let i=0n;i<2n*l;i++)N=pm(N,[2n*L-i,-1n]);for(let i=0n;i<3n;i++)N=pm(N,[g+i,1n]);
  const denom=mod(ff(2n*L,Number(2n*l))*ff(2n*K,Number(2n*k)));if(k===2n)N=pm(N,[g+2n*K,1n]);
  let total;
  if(k===2n)total=lin(N,mom);
  else{let Q=Array(N.length-1).fill(0n),v=N.slice();for(let i=N.length-1;i>0;i--){Q[i-1]=v[i];v[i-1]=mod(v[i-1]-c*v[i]);}
   let cancel=mod(-(2n*L+c-1n)*(2n*L+c-2n)*(2n*L+c-3n)*(c-g-1n)*(c-g-2n));
   if(mod(cancel*(2n*L+c)*(c-g))!==v[0])throw Error("cancel");
   let boundary=scale(B,mod(-L*(L+g)*inv(L+c)));total=add(lin(Q,mom),scale(add(scale(st.sum,2n*L+c-g),boundary),cancel));}
  function ratio(a){return mod(pe(N,a)*inv(denom)*(k===1n?inv(a+c):1n))}
  total=scale(total,inv(denom));let val=B;for(let a=L;a>L-l;a--){total=sub(total,scale(val,ratio(a)));val=backward(st,a,val)}
  return {L:L-l,K:K-k,g:g+3n,B:scale(val,ratio(L-l)),sum:total,first:st.first};
 }
 function observer(st,U,J,weighted){
  const {L,K,g,first}=st;let pol=pm([L,-1n],[K+g,1n]);if(weighted){let t=first?[L,-1n]:[K+g,1n],sq=pm(t,t);pol=pm(pol,pa([U*U],sq.map(v=>mod(-v))).map(v=>mod(v*inv(J))))}
  return scale(lin(pol,moments(st,pol.length-1)),(first?2n:1n)*parity(g-1n));
 }
 function direct(m,j){
  let r=m+j,u=2n*m+j;
  function rr(v,a){let R=[1n],D=[0n];for(let i=0n;i<d;i++){let h=inv(v+i+3n),x=mod((v-i)*h),dx=mod(a*(2n*i+3n)*h*h);R.push(mod(R.at(-1)*x));D.push(mod(D.at(-1)*x+R.at(-2)*dx))}return [R,D]}
  let [U,Ud]=rr(u,1n),[M,Md]=rr(m,2n),V=0n,Q=0n,A=0n,J=inv(2n*u*(2n*u+1n));
  for(let k=0;k<=Number(d);k++){let l=Number(d)-k,kk=BigInt(k),ll=BigInt(l),w=mod((u-kk)*(u+kk+2n)*J),ad=mod((kk+1n)*(ll+1n)*(Ud[k]*M[l]+U[k]*Md[l])),bd=l?mod((kk+1n)*ll*(Ud[k]*M[l-1]+U[k]*Md[l-1])):0n;V=mod(V+ad);Q=mod(Q+bd);A=mod(A+w*(ad+bd))}
  let E=mod(Ud[Number(d)]*(-r)*(2n*d+3n)*(m+2n)*inv(2n*(2n*u+1n)*(4n*m+2n)));
  const choose=(n,k)=>mod(ff(n,Number(k))*inv(rf(1n,Number(k))));
  let B=mod(choose(2n*u+2n,u)*choose(2n*m+2n,m));return [V,Q,A,E].map(v=>mod(B*v));
 }
 function xval(m,j){let M=m+1n,U=2n*m+j+1n,x=M+j-1n,y=2n*U+1n;return mod(parity(M)*ff(2n*M,Number(M))*inv(rf(1n,Number(M)))*rf(1n,Number(x)-1)*inv(rf(y,Number(x))))}
 function exactBase(st,X0){let {L,K,g}=st;let f=mod(rf(1n,Number(g)-1)*inv(rf(2n*K+1n,Number(g)))),sum=f;for(let a=0n;a<L;a++){f=mod(f*(a-2n*L)*(a+g)*inv((a+1n)*(a+g+2n*K+1n)));sum=mod(sum+f)}const at=v=>mod(v[0]+v[1]*X0);if(at(st.sum)!==sum||at(st.B)!==f)throw Error("base");}
 let r=(d+4n)/3n,m=d-2n*r,j=3n*r-d;if(m<0n)return {fibers:0,transitions:0,checks:0,rows:[]};
 let U=2n*m+j+1n,M=m+1n,st=[initialize(U,M,j,true,m,j),initialize(M,U,j,false,m,j),initialize(U,M,j-1n,true,m,j),initialize(M,U,j-1n,false,m,j)];
 let X0=evaluate||verify?xval(m,j):null,t=1n,fibers=0,transitions=0,checks=0,rows=[];
 for(;;){
  U=2n*m+j+1n;M=m+1n;let u=U-1n,J=2n*u*(2n*u+1n);
  const sum=(i,w)=>add(observer(st[i],U,J,w),observer(st[i+1],U,J,w));
  let V=sum(0,false),Q=sum(2,false),A=add(sum(0,true),sum(2,true)),E=[0n,mod(t*parity(j)*M*(-r)*(2n*d+3n)*(m+2n)*inv((M+1n)*2n*(2n*u+1n)*(4n*m+2n)))];
  let Z=add(scale(A,-r),add(Q,V)),W=add(A,E),sq=quad(Z,Z),wq=quad(W,Q),S=wq.map((v,i)=>mod(-3n*r*(5n*m+2n*j+1n)**2n*v+32n*(j-1n)*sq[i]));
  let at=v=>mod(v[0]+v[1]*X0);
  if(verify){for(let s of st)exactBase(s,X0);let expected=direct(m,j);if([V,Q,A,E].some((v,i)=>at(v)!==expected[i]))throw Error("observer");if(mod(t*X0)!==xval(m,j))throw Error("X");checks++}
  rows.push({r:Number(r),coeff:S.map(String),actual:X0===null?null:String(mod(S[0]+X0*S[1]+X0*X0*S[2])),X:X0===null?null:String(mod(t*X0))});fibers++;
  if(m<2n)break;let x=M+j-1n,y=2n*U+1n;t=mod(t*M*(M-1n)*x*(x+y-1n)*inv(4n*(2n*M-1n)*(2n*M-3n)*(y-1n)*(y-2n)));st=st.map(advance);r++;m-=2n;j+=3n;transitions++;
 }return {fibers,transitions,checks,rows};
}
function experiment(){
 let tally={domains:0,fibers:0,transitions:0,checks:0,large:[]};
 function prime(n){for(let k=2;k*k<=n;k++)if(n%k===0)return false;return n>1}
 for(let d=4;d<=100;d++){let p=2*d+3;while(!prime(p))p++;for(let n of [BigInt(p),BigInt(p)**2n,BigInt(p)*1009n]){let z=sweep(d,n);if(!z.fibers)continue;tally.domains++;for(let k of ["fibers","transitions","checks"])tally[k]+=z[k]}}
 for(let d of [300,1000,5000]){let p=2*d+3;while(!prime(p))p++;let z=sweep(d,BigInt(p),false),co=sweep(d,BigInt(p),false,false);if(JSON.stringify(z.rows.map(v=>v.coeff))!==JSON.stringify(co.rows.map(v=>v.coeff)))throw Error("coefficient-only");tally.large.push({d,p,fibers:z.fibers,transitions:z.transitions,first:z.rows[0],last:z.rows.at(-1),coefficientOnly:true})}
 return tally;
}
console.log(JSON.stringify(experiment(),null,2));
```

## 6. Next scientific frontier

The finite-state reduction solves the LI growing-gap coefficient sweep problem and preserves a single formal X0 across the whole family. Next use the exact state transfer matrices on candidate-conditioned rough modulus labels to search for joint arithmetic incompatibility. Different labels usually observe different primes; no shared-prime independence or contradiction follows from constant-state transport alone. In particular CRT with arbitrary local roots may still be compatible; explore simultaneous height, bounded rational reconstruction, or algebraic invariants of the transfer with explicit proof. Preserve inherited LD forced prime mass and LI Jacobi-cancellation counterexample.
