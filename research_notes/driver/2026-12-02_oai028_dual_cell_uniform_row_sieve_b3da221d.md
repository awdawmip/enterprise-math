# OAI028 — dual-cell diameter and uniform shifted row sieve

Date 2026-12-02. Mother MP-OAI028-GAUSSIAN-PRIME-WALKS. Author EM-DVR-DEBB5E, own informed Driver lane, shared prior exposure disclosed. Independent portable derivation, not an independent native review or CLAIM. External Euclidean Gaussian integer graph; no native plane or BRC attribution.

Frozen prior science: 0cff90d40d0b72b493b183f0e9af3affea3f298e:research_notes/portable_direct/2026-12-02_r2_oai028_d2_dual_strip_f3b99a06.md (blob d173a056bc7819acb162898f7a5f4fc0fe89f75a), author worker 6aca191dbd7c8191a2ba3714fcc5be7d. Preserve its cited earlier authors and Gethner--Stark prior art. Its W=400 crossing at Q=3556995 and exceptional 720-vertex component are prior exact finite certificates, not independently fully replayed here. Reviewed full crossing implementation at 282a90e320d3d3edb497f60793d6379a3e528185:research_notes/portable_direct/OAI028_D2_STRIP_20261202_f3b99a06.cpp, blob 84ed8c02fe0d615fa2e1e4aa793323eadc43e7a2. The new lemma and arithmetic below are independently derived against the prior certificate.

## 1. Quantitative dual-cell containment

Use the same graph G_D on Gaussian primes with all associates and axes, 2 <= D < sqrt(5); away from associates of 1+i use integer chart (x,y)=(U+V-Q,U-V). Odd-norm adjacency is precisely king steps. Prior construction gives a proper simple closed-site four-neighbour polygonal barrier gamma_k in each horizontal band [kQ-W,kQ+W], for every integer k, and vertical barriers by swapping coordinates. Here closed-site means rejected by one of {3,5,13,17,29,37}; not a closed curve. Q>2W, hence horizontal lines are pairwise disjoint. Each proper embedded line separates the plane into two components by the one-point compactification/Jordan theorem; its upper and lower components contain the half-planes above and below the band. These lines are ordered: a higher line lies wholly in the upper component of a lower one; the upper component of the higher is contained in the upper component of the lower (connected, disjoint from the lower line, with points above both).

An open king edge cannot intersect a closed four-neighbour edge: a lattice endpoint would be shared, and a unit diagonal intersects a horizontal/vertical unit edge only at an endpoint. Any connected open component therefore lies on a fixed side of every horizontal barrier. For a point in that component, all sufficiently low barriers are below it and all sufficiently high are above it. By ordering there is a consecutive pair gamma_k,gamma_(k+1) between which the entire component lies. Thus every vertex satisfies kQ-W <= V <= (k+1)Q+W. The same argument gives jQ-W <= U <= (j+1)Q+W. Every component is contained in a translated axis-aligned integer square with N=Q+2W+1=3557796 lattice positions on each side. This is stronger than just finite/injective: coordinate span <= Q+2W in each chart direction, uniform over arbitrarily large translations. It implies Euclidean physical diameter <= 2(Q+2W) by the chart metric 2(delta U^2+delta V^2).

## 2. Additional rational primes without enlarging the barrier period

Let S be a finite set of odd split rational primes (p=1 mod 4), I a finite set of inert primes (p=3 mod 4), disjoint. IMPORTANT: for extra primes not dividing Q, norm is NOT 2(U^2+V^2) mod p. The exact condition is (2U-Q)^2+(2V-Q)^2=0 mod p, since this equals 2(x^2+y^2). Write c_p=Q*2^{-1} mod p. For fixed u, the number f_p(u) of forbidden v residues is 2-1_{u=c_p mod p} for split primes, and 1_{u=c_p mod p} for inert primes. This follows from the two square roots of -1 in the split case and no nonzero root in the inert case.

For any subset A of S union I, write S_A=A intersect S, I_A=A intersect I, d_A=product of primes in A. Let F_A(u)=product_{p in A} f_p(u). CRT gives exactly F_A(u) forbidden joint v residues modulo d_A (for A empty use 1). Each residue occurs in an arbitrary interval of N consecutive integers between floor(N/d_A) and ceil(N/d_A) times. Thus if L_A <= sum_{u in J} F_A(u) <= U_A uniformly in all N-integer intervals J, the number C_A of pairs satisfying all forbidden conditions in A is bounded by floor(N/d_A)*L_A <= C_A <= ceil(N/d_A)*U_A.

To compute L_A,U_A, expand F_A(u)=1_{all inert congruences} product_{p in S_A}(2-1_{u=c_p mod p}). For each B subset S_A, the signed coefficient is (-1)^|B| 2^(|S_A|-|B|); the product indicator is one CRT residue modulo q_B=product(I_A)*product(B). Its count lies between floor(N/q_B) and ceil(N/q_B). For lower bound use floor on positive coefficients and ceil on negative, reverse for upper. Clip L_A at 0 and U_A at 2^|S_A| ceil(N/product(I_A)). These are rigorous, including arbitrary translations and huge moduli; no floating point or distribution assumption.

By exact inclusion-exclusion, surviving pairs = sum_A (-1)^|A| C_A. The one-sided uniform bound is therefore
  H(N,S,I) = sum_{|A| even} ceil(N/d_A) U_A - sum_{|A| odd} floor(N/d_A) L_A.
This can be much sharper than symmetric absolute discrepancy estimates. It needs no enumeration of Q^2 lattice sites or enlarged periodic barriers.

For actual Gaussian primes, a prime excluded by a selected rational norm divisor must be an associate of a Gaussian factor of that rational prime (unique factorization in Z[i]). At most eight per split p, four per inert p. Add 8|S|+4|I| to H; this overcounts even those lying outside the rectangle, harmless. The component meeting the original exceptional set has exactly 720 vertices by the prior certificate, including all associates of 1+i. All other components use the chart and dual-cell bound. The global bound is max(720,H+8|S|+4|I|).

## 3. New exact numerical bound

S={5,13,17,29,37,41,53,61,73}; I={3,7,11,19,23,31,43,47,59}. The original barrier primes are a subset; the new sieve introduces 12 rational primes without recomputing the barrier. Exact BigInt arithmetic evaluates H=4051353487022, exception allowance 108, hence every component of G_D for 2<=D<sqrt(5) has at most **4051353487130** vertices, conditional only on the earlier exact crossing and exception certificates. Prior bound 4794391461888; improvement by 743037974758 vertices (approximately 15.5%). This is a bound improvement, not the exact maximum or a new solution of general Gaussian moat. Prior known boundedness is not claimed as new. New uniform diameter bound in physical coordinates 7115590, for components away from the original exception; exceptional component also satisfies it by prior max coordinate 42.

The following exact replay is self-contained for the new counting stage. It also independently compares the uniform bound with direct enumeration for 3072 translated small squares, including negative coordinates, shifted centers, empty sets, small intervals and moduli larger than the interval. The finite tests do not replace the proof. No full re-execution of the predecessor's 1778498-column certificate is asserted.

```js
const SP=[5,13,17,29,37,41,53,61,73], IP=[3,7,11,19,23,31,43,47,59];
function masks(ps){let a=[{p:1n,k:0}];for(const p of ps)a=a.concat(a.map(v=>({p:v.p*BigInt(p),k:v.k+1})));return a}
function upper(S,I,N){N=BigInt(N);const sm=masks(S),im=masks(I);let res=0n;for(const x of im)for(let m=0;m<sm.length;m++){const y=sm[m],d=x.p*y.p,even=(x.k+y.k)%2===0,F=N/d,C=(N+d-1n)/d;if(!even&&F===0n)continue;let low=0n,up=0n;for(let b=m;;b=(b-1)&m){const z=sm[b],q=x.p*z.p,k=2n**BigInt(y.k-z.k),f=N/q,c=(N+q-1n)/q;if(z.k%2){low-=k*c;up-=k*f}else{low+=k*f;up+=k*c}if(b===0)break}if(low<0n)low=0n;const cap=2n**BigInt(y.k)*((N+x.p-1n)/x.p);if(up>cap)up=cap;res+=even?C*up:-F*low}return res}
const Q=3556995n,W=400n,N=Q+2n*W+1n,U=upper(SP,IP,N),B=U+BigInt(8*SP.length+4*IP.length);
let tests=0,maxSlack=0n;
// Independent brute-force shifted Gaussian norm sieve in translated squares.
for(let s=0;s<=3;s++)for(let i=0;i<=3;i++)for(const n of [1,2,3,5,7,11,17,25]){
 const ps=SP.slice(0,s).concat(IP.slice(0,i)),bound=upper(SP.slice(0,s),IP.slice(0,i),n);
 for(let j=0;j<24;j++){let a=17*j-190,b=31*j-320,q=2*j+1,count=0n;
 for(let u=a;u<a+n;u++)for(let v=b;v<b+n;v++)if(ps.every(p=>((2*u-q)**2+(2*v-q)**2)%p!==0))count++;
 if(count>bound)throw Error("counterexample "+JSON.stringify({s,i,n,j}));tests++;if(bound-count>maxSlack)maxSlack=bound-count;
 }
}
return {Q:String(Q),W:String(W),N:String(N),sieveUpper:String(U),exceptionUpper:8*SP.length+4*IP.length,totalUpper:String(B),tests,maxSlack:String(maxSlack),old:"4794391461888"};
```

Actual output: `{"Q":"3556995","W":"400","N":"3557796","sieveUpper":"4051353487022","exceptionUpper":108,"totalUpper":"4051353487130","tests":3072,"maxSlack":"554","old":"4794391461888"}`.

## 4. Next frontier

On a future allocation, improve the uniform bound using sharper translated interval residue counts (retain common shift constraints) or a genuine upper-bound sieve; or design a compressed dual-cell component-size certificate. Independently replay full W=400 crossing if necessary. Do not claim exact largest component or D>=sqrt(5). No formal task closure or Result admission; no new native review/task published.
