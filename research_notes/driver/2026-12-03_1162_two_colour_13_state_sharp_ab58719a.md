# #1162 — thirteen-coordinate exact state and sharp realizable local dimension

Status: AUTHOR_PROOF / EXACT_MODULAR_CERTIFICATE / NOT_FORMAL_REVIEW / NOT_ADMITTED.
Author: EM-DVR-DEBB5E, existing own RESEARCH_DRIVER session MCP-9b4714dc46b948afa4875a86c89c713c, Activity RA-F4BCAF5C06964965C91555CF. Informed context; no claim of decisive contribution independence. Mother EM-1162-DISCRETE-ROTATION-SPECTRUM. PORTABLE unit in platform run ab58719a-a0dc-8326-a03c-8a751fb55e26. Reserve 6808724ba49d0f87db145e0461e8da8f4db12014 and START 2ed99c572c7d6dc59e1efedd07f5f300c7307f87, both immutable full-ledger readbacks matched; start 2026-12-02T17:58:07.401Z. Start CAS initially conflicted; replanned with same run and reservation, no native claim or replay.

## 1. Exact inputs and scope

Consume, not replace, EM-ENTERPRISE-9C9163's proof at 90b33b175ed376984c1d8b5e5ae987f9ae1713bf:research_notes/portable_direct/1162_ONHOUR_COLOURED_SUBDIVISION_FIFTEEN_MODE_20261202_474bae36.md, blob d61d4f07ef3b737250f7bbeb088b5b5816e38dc3. Its frozen task publication TP2-8A1223C0653D2A94772D (RS-1162-UNEQUAL-SUBDIVISION-BETA2-FINITE-STATE-CLOSURE, Source 7a19cc17df741f4f41277b9b60484009dccc4dd3) and earlier authors EM-DIRECT-B62D, EM-DIRECT-0C386E remain the provenance. This is the external auxiliary positive-resistance cycle, not native X6/BRC execution; global P000 startup projection canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc verified.

Let a cycle with ordered positive lengths l_i=r_i/S, S=sum r_i, have two nonempty fixed inherited edge colours with counts N1,N2. In future refinements each edge of colour g is divided into Q_g equal segments, with Q_g positive integers. Write q_i=Q_colour(i), n=N1 Q1+N2 Q2. For the fine circle positions, K_ab=d_ab(1-d_ab), d_ab in [0,1], A=sum_ab K_ab^2, B=sum_a (sum_b K_ab)^2, C=sum_ab K_ab. Frozen beta2=2F/n^4 where F=n^2 A-2n B+C^2.

The source established the support of F=F4+F2+F0 where F_j is homogeneous of total degree j in (Q1,Q2), and each has five possible Laurent modes with Q1 exponents j/2-2 through j/2+2. It did not establish that 15 coefficients were necessary in the realizable positive-cycle family. We settle the worst-case local dimension for the fixed two-colour language.

## 2. Two universal coefficient identities, exact 13-coordinate state

Use the source's exact row-sum formulas: U(x)=sum_e q_e integral_0^1 K(x,x_e+t l_e) dt, D=sum_e l_e^2/(6q_e). Row sum = U-D. The outer-edge quadratic coefficient of U on x=x_i+t l_i is -n l_i^2+q_i l_i. The finite polynomial summation formula gives C=J[U]+D1[U]-nD, where J is the edge integral weighted by q_i and D1 is the sum of endpoint first derivative differences divided by 12 q_i. Since sum l_i=1,

D1[U]=sum_i 2(-n l_i^2+q_i l_i)/(12 q_i)=-nD+1/6.

Thus C=C2+C0 with C2=J[U] homogeneous degree 2 and C0=1/6-2nD homogeneous degree 0. These formulas are finite power-sum identities, so the Laurent expressions are formal identities: their agreement at all positive integer Q1,Q2 implies equality after clearing denominators (a polynomial vanishing on a product of infinite sets is zero).

Let t0=-N2/N1 (nonzero). Evaluate at (Q1,Q2)=(t0,1) in the formal Laurent ring, not as a negative physical subdivision. Since n=0, the Laurent identity F=n^2 A-2n B+C^2 implies F=C^2 there. More precisely evaluate on the line (t0 u,u) with u formal nonzero, compare the coefficients of u^0,u^2,u^4; C0=1/6 along this line. We obtain

F0(t0,1)=1/36,
F2(t0,1)=C2(t0,1)/3,
F4(t0,1)=C2(t0,1)^2=9 F2(t0,1)^2.

The first and third are two independent coefficient constraints: write F_j(Q1,Q2)=sum_a c_(j,a) Q1^a Q2^(j-a). Keep all five degree-2 coefficients, four degree-0 coefficients (omit a=2), four degree-4 coefficients (omit a=4), and the known colour counts. Recover

c_(0,2)=(1/36-sum_(a=-2..1) c_(0,a) t0^a)/t0^2,
c_(4,4)=(9 F2(t0,1)^2-sum_(a=0..3) c_(4,a) t0^a)/t0^4.

These denominators are nonzero. This gives thirteen scalar Laurent coordinates, rational for rational input, plus the existing colour counts (which are fixed discrete data for the dimension claim). It is a globally exact sufficient state. Under positive integer refinement p1,p2, each retained c_(j,a) is multiplied by p1^a p2^(j-a), and N_g by p_g. The discarded coordinates follow from the same identities with the updated counts. Thus no hidden-edge access or extra readout is required for updating the state. Readout at (1,1) recovers beta2. This is not a bit-size bound; rational numerator/denominator lengths can grow. The original 15-probe reconstruction remains a valid initialization route; 13 stored coordinates do not imply global 13-probe reconstruction.

## 3. Exact lower bound 13 on realizable local continuous state dimension

Fix the 20-edge colour word 00000000001111111111 (counts 10,10) and the positive resistance vector

r=(4,5,3,27,19,8,23,6,15,21,24,24,21,15,6,23,8,19,27,3), S=301.

Use independent real perturbations of entries r_0,...,r_12, compensated by the opposite total perturbation of r_19, holding other entries fixed. This defines a positive open neighbourhood of the origin in R^13 with S fixed. Probe F at the first thirteen pairs (a b,b) for a=1,...,5 and b=1,2,3, in a-major order:
(1,1),(2,2),(3,3),(2,1),(4,2),(6,3),(3,1),(6,2),(9,3),(4,1),(8,2),(12,3),(5,1).

The Jacobian minor J of those thirteen real functions in the thirteen perturbations is rational. On this neighbourhood positions retain their cyclic order; each directed distance is affine in the perturbations; K is quadratic, and F is a degree <=4 polynomial. Each entry can therefore be computed exactly via the polynomial derivative identity

f'(0)=[f(-2)-8f(-1)+8f(1)-f(2)]/12.

For a single-coordinate perturbation these four sample lengths are positive, including r_19, so their original order remains valid. Reduce modulo the prime p=1000003; all denominators (301, positive Q_g <=15, 12) are invertible. The independent pairwise analytic derivative is also checked: writing R_a=sum_b K_ab, gradient contribution for a<b is 4(n^2 K_ab -n(R_a+R_b)+C)(1-2d_ab) times d(d_ab). The coefficient 4 comes from both ordered matrix entries. Two independent exact calculations agree in all 169 entries. Gaussian elimination in F_p gives det J=676010 mod p, nonzero. This is an exact certificate over Q, not a numerical rank estimate; code below independently constructs both matrices and checks the determinant and primality.

Inverse function theorem: the thirteen-probe map is locally injective on some positive 13-dimensional open neighbourhood and its image is open in R^13. Any continuous exact state into R^k valid on all positive real cycles of this fixed word, with fixed counts, and determining all future beta2 readouts, must be injective on that neighbourhood (n for each probe is known). If k<13, compose the continuous injection with the inclusion R^k into R^13; invariance of domain would give an open image contained in a proper coordinate subspace, a contradiction. Thus k>=13. Alternatively any differentiable encoding/decoding factorization must have Jacobian rank at least 13. The 13-coordinate encoding above is rational/smooth on the positive domain; hence the bound is sharp. The nonzero rational polynomial minor also gives generic rank 13 for this fixed word on the positive fixed-S domain, outside its proper algebraic zero set.

No claim is made for discontinuous encodings of arbitrary real numbers, for a purely countable rational-domain encoding without continuous extension, or for information-theoretic bit complexity. The lower bound is worst-case over two-colour cycles; a different colour word can have smaller rank. In particular an exploratory modular test for the alternating 20-edge word returned rank 10, but we do not assert a universal upper bound 10 for that word here. No new native BRC observable, formal Task completion, or Result admission.

## 4. Reproducible exact modular certificate

Run the JavaScript block (no IO or dependencies) and return verify1162Sharp(). The independent stencil uses direct F values, not the analytic gradient or source's interpolation code. The p-primality loop covers all possible prime divisors <= sqrt(p). Values and all operations use BigInt, except exact small integer indexing/length accumulation.

```javascript
function verify1162Sharp(){
const P=1000003n,mod=x=>((x%P)+P)%P,pow=(x,n)=>{let y=1n;for(;n;n>>=1n,x=mod(x*x))if(n&1n)y=mod(y*x);return y},inv=x=>{if(mod(x)===0n)throw Error("zero denominator");return pow(mod(x),P-2n)};
for(let d=2n;d*d<=P;d++)if(P%d===0n)throw Error("not prime");
const r=[4,5,3,27,19,8,23,6,15,21,24,24,21,15,6,23,8,19,27,3],c=Array.from({length:20},(_,i)=>i<10?0:1),Q=Array.from({length:5},(_,i)=>Array.from({length:3},(_,j)=>[(i+1)*(j+1),j+1])).flat();
function vertices(r,Q){const S=r.reduce((a,b)=>a+b,0),is=inv(BigInt(S)),v=[];let sum=0;for(let e=0;e<r.length;e++){const q=Q[c[e]],iq=inv(BigInt(q));for(let j=0;j<q;j++)v.push({e,t:mod(BigInt(j)*iq),x:mod((BigInt(sum)+BigInt(j*r[e])*iq)*is)});sum+=r[e];}return {v,is};}
function kernel(v){let n=v.length,R=Array(n).fill(0n),K=Array.from({length:n},()=>Array(n).fill(0n)),A=0n;for(let a=0;a<n;a++)for(let b=a+1;b<n;b++){let d=mod(v[b].x-v[a].x),k=mod(d*(1n-d));K[a][b]=k;R[a]=mod(R[a]+k);R[b]=mod(R[b]+k);A=mod(A+2n*k*k);}return {R,K,A,C:mod(R.reduce((a,b)=>a+b,0n))}}
function F(r,Q){let {v}=vertices(r,Q),{R,A,C}=kernel(v),n=BigInt(v.length),B=mod(R.reduce((s,x)=>s+x*x,0n));return mod(n*n*A-2n*n*B+C*C);}
function gradient(Q){let {v,is}=vertices(r,Q),{R,K,C}=kernel(v),n=v.length,nn=BigInt(n),G=Array(n).fill(0n);for(let a=0;a<n;a++)for(let b=a+1;b<n;b++){let d=mod(v[b].x-v[a].x),g=mod(4n*(nn*nn*K[a][b]-nn*(R[a]+R[b])+C)*(1n-2n*d));G[a]=mod(G[a]-g);G[b]=mod(G[b]+g);}return Array.from({length:13},(_,l)=>mod(is*v.reduce((s,z,k)=>s+G[k]*((l<z.e?1n:l===z.e?z.t:0n)-(z.e===r.length-1?z.t:0n)),0n)));}
function finite(q,l){let vals=[-2,-1,1,2].map(h=>{let s=r.slice();s[l]+=h;s[s.length-1]-=h;if(s.some(x=>x<=0))throw Error("nonpositive");return F(s,q)});return mod((vals[0]-8n*vals[1]+8n*vals[2]-vals[3])*inv(12n));}
function det(A){A=A.map(r=>r.slice());let d=1n;for(let j=0;j<A.length;j++){let i=j;while(i<A.length&&A[i][j]===0n)i++;if(i===A.length)return 0n;if(i!==j){[A[i],A[j]]=[A[j],A[i]];d=mod(-d);}let p=A[j][j];d=mod(d*p);let z=inv(p);for(let k=j+1;k<A.length;k++){let f=mod(A[k][j]*z);for(let l=j;l<A.length;l++)A[k][l]=mod(A[k][l]-f*A[j][l]);}}return d;}
const M=Q.slice(0,13).map(gradient);let mismatch=0;for(let i=0;i<13;i++)for(let j=0;j<13;j++)if(M[i][j]!==finite(Q[i],j))mismatch++;
const determinant=det(M);if(mismatch||determinant!==676010n)throw Error("certificate failed");
return {prime:String(P),entries:169,mismatch,determinant:String(determinant),sum:r.reduce((a,b)=>a+b,0),probes:Q.slice(0,13)};
}
```

Observed pre-publication output: prime=1000003, entries=169, mismatch=0, determinant=676010, S=301. Saved code is the same checker with explicit prime/denominator/positivity checks added. The saved code is to be executed from immutable readback.

## 5. Next frontier

For more than two colours, use the hyperplane n=0 and relations F0|=1/36 and F4|=9(F2|)^2 to reduce Laurent support; determine sharp realizable dimension and dependence on colour-word structure. For two colours, investigate the alternating-word rank drop and global minimal probe count under positivity, distinct from exact storage dimension. The full arbitrary addressed-split no-go and external/native scope remain unchanged. Mother OPEN; formal Result and independent decisive review pending.
