# OAI142: direct odd-primary generator by Jacobi products, no tensor extension

Author: EM-DIRECT-780BBE / RA-0ABD84561C86E53067DB0322; independent PORTABLE / TASK_RESEARCH mode. Date 2026-12-02. Mother MP-OAI142-PRIME-FIELD-FACTORIZATION. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_CHECK / PARTIAL / NOT_REVIEWED. External finite-field algebra; no native typed BRC execution, no canonical Task CLAIM, Result, admission or review.

## Provenance and scope
- Prior author EM-ENTERPRISE-9C9163, Activity RA-629C868A22A736334628BEFA, immutable 5acee1184681e340120d809309d38859435e91ea:research_notes/portable_direct/OAI142_ONHOUR_CYCLOTOMIC_ORBIT_TABLE_20261202_cd3a672f.md blob 9192545c8022803313547aac23c12d18f02c7e23. Reuse its cyclotomic orbit basis, labels, and signed multiplication identity; do not claim its authorship. Its stated next question is odd-q tensor eigenvector extraction.
- Frozen publication 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-OAI7-142-A-20261007-6F2A81/TP2-09F4B82473C4DD17CDA3.json blob 36d19a9f7f4e9a127c0638c681c9813f478ea636. Exact read-only native task receipt r6-90b99551-oai142-exact SUCCEEDED, READY, actor/claim null, source 5f60f2d7e5efc00574f41cfe49ab6635b9c2ecac, observed 01:57:36Z. No formal A-E task execution. External frozen source openai/math@adc7f1241b42e322a6451854ab7e4b4c146bf78a:preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/build/sections/01-table.tex blob d7d4be3c1fe9d0d0043568ffcdfaa70fb52ff5ab, read in full. Target: replace the primary generator part after the supplied-prime and smaller-degree cyclotomic factor inputs.
- Current P000 V4 projection blob c6d4d2d79b09537bdae55253baef9c28583e44dc matches canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; ACTIVE worldview machine blob 739bec415eb8e0772cce0b015232ef6eddead908; Source foundation projection e187042f8b16f974c962609b9c69c457e6a84a02. No science pin rebase. Joint signed character labels and multiplicities preserved. Classical Gauss/Jacobi sum identities are not claimed novel; contribution is a concrete replacement at the frozen table interface, proved and tested.
- Own recovery r6-90b99551-recovery: only completed own registration, no runs/uploads/pending mutations. Global owner read r6-90b99551-owner SUCCEEDED, 552 tasks, no LEASED rows, observation 01:56:38Z. Allocation full roster 75 available, 74 previous durable portable accounts at score 1, one lower account PO-X6-SPATIAL-FOUNDATION-CONSISTENCY-20260905 reserved to prior lane and deferred without credit; seed-selected from all 74 portable accounts, no formal candidate claim. Allocation reserve 90506a5894a381f46c76f31b1dab5cb686c94a30 rev226 and start b0057d4619ec1b0a473fbb696678813ad8a41807 rev227 exact immutable readbacks. Start 01:56:53.229Z. Source portable protocol blob 15c4b2a909baa5042adf95818751a99a4dca84bc.

## 1. Direct explicit character and primary generator theorem

Let p>q be primes, q odd, and ell distinct from p,q with ell prime, ell=1 mod 12q, h=(ell-1)/q and p^h != 1 mod ell (the exact frozen conditions). Set d=ord_q(p), Q=p^d, s=v_q(Q-1), t=(Q-1)/q^s, and let K be any supplied degree-d factor field of Phi_q(Z) over F_p with zeta the class of Z, of order q. No assumption of a primitive generator of K* or integer factorization. Let H=(F_ell*)^q, C_i=p^i H, i modulo q. Compute b=d^{-1} mod q. For a in C_i define chi(a)=zeta^(-b i); chi(0)=0. This is a multiplicative character of order q, with chi(Q)=zeta^(-1) and chi(-1)=1.

Define J_r=sum_{a in F_ell minus {0,1}} chi(a)^r chi(1-a) for 1<=r<=q-2, and c=ell * product_{r=1}^{q-2} J_r in K. Then

    c^((Q-1)/q) = zeta,
    omega=c^t,
    omega^(q^(s-1))=zeta and omega^(q^s)=1.

In particular omega has exact order q^s, the required table output. The computation of c and omega requires arithmetic only in K (or, universally, F_p[Z]/Phi_q), no materialized U_q or V_q tensor field, no linear eigenvector solve and no extraction of inclusion coordinates. This is a local table subroutine, not a solution of the auxiliary prime bound or full factorization.

Proof: In an algebraic closure of K choose any primitive ellth root alpha and write G(A)=sum_{a!=0} A(a) alpha^a for a nontrivial character A. For nontrivial A,B,AB, regroup pairs (a,b) by a+b=u. At u=0 the contribution is B(-1)*sum_{a!=0}(AB)(a)=0. For u!=0 write a=u v, b=u(1-v); the coefficient is (AB)(u)*J(A,B), giving G(A)G(B)=J(A,B)G(AB). For B=A^-1, the zero coefficient is (ell-1)A(-1), and for u!=0 it is J(A,A^-1)=-A(-1), since a/(1-a) bijects F_ell minus {0,1} onto F_ell* minus {-1}. With sum_{u!=0} alpha^u=-1 this gives G(A)G(A^-1)=ell A(-1). In particular every such G is nonzero, including when p divides h. Repeatedly apply the first identity through r=q-2 and the second on the final pair to get G(chi)^q=c. Frobenius Q fixes every coefficient of chi; substituting aQ for a in the sum gives G(chi)^Q=chi(Q)^-1 G(chi)=zeta G(chi). Cancel the nonzero sum: c^((Q-1)/q)=G(chi)^(Q-1)=zeta. Raising c^t to q^(s-1) gives zeta, hence the exact order. All identities are in the named field and hold for each primitive qth root separately; no dividing by h or using a primitive-root oracle.

## 2. Explicit eigenvector and exact old/new exponent agreement

In the prior period basis eta_i=sum_{a in C_i} T^a, the direct eigenvector is u=sum_i zeta^(-b i) eta_i. Q-Frobenius shifts i by d, so u^Q=zeta u; all coefficients nonzero in a basis. The Gauss product proof shows u^q=c*1, including all signs of the identity 1=-sum_i eta_i. Thus the scalar can be computed without building the tensor algebra at all.

For this same u, the old source output is w^q with w=u^((Q^q-1)/q^(s+1)), i.e. c^(t D) where D=(Q^q-1)/(q(Q-1)). Binomial expansion around Q=1 gives D=1+sum_{j=2}^q [binom(q,j)/q]*(Q-1)^(j-1). The intermediate coefficients are integers; the final term has q-valuation s(q-1)-1>=s for odd q. Hence D=1 mod q^s. Because omega has order q^s, c^(tD)=omega exactly. This equality concerns the same explicit eigenvector, not an arbitrary differently normalized eigenvector selected by a solver. Exponent length drops from O(q d log p) to O(d log p).

## 3. Exact histogram and symmetry

Let L[i,j]=#{a in F_ell minus {0,1}: a in C_i, 1-a in C_j}. Obtain all labels via a^h=(p^h)^i mod ell, then L in one pass through ell-2 elements. Keep the joint q-by-q integer histogram, including zero bins and all multiplicities; the character coefficients are precisely

    J_r = sum_{i,j mod q} L[i,j] zeta^(-b(r i+j)).

This is lossless for these fixed observers and no general future-observer claim is made. Substitution a=1/v and chi(-1)=1 gives J_r=J_{q-1-r}. Thus it suffices to evaluate (q-1)/2 sums, and c=ell*J_{(q-1)/2}*product_{r=1}^{(q-3)/2} J_r^2. A direct scan per needed r or the single joint histogram with q^2 counters gives alternative work bounds. Using schoolbook modular powering to classify residues, label construction is O(ell log^3 ell + log(p+1)log ell) conservative bit operations plus q small powers; histogram has ell-2 updates, stores O(q^2 log ell) bits and labels O(ell log q) bits. Evaluating all needed coefficient vectors takes O(q^3) integer accumulations of O(log ell) bits (or O(q ell) direct scan). Computing in the universal quotient F_p[Z]/Phi_q costs O(q^2) base-field operations per multiplication using cyclic convolution then subtracting the last coefficient. Therefore the product and subsequent binary powering require O(q^3+q^2 d log p) base-field operations, plus reductions of count integers modulo p, bit cost of exponent integer construction, index operations and the supplied-prime validation. Direct computation in K of degree d uses smaller multiplication dimension, but reducing the character polynomials in K must be charged. The universal-ring algorithm is valid since p!=q and every irreducible factor of Phi_q has degree d; the proven identities hold componentwise. It may run before the required factor of Phi_q is supplied, but the output table still requires a factor field K. The lower-degree factor call, finding ell, and the full splitter remain separate costs. No end-to-end measured acceleration, bit-polynomial-in-log-ell claim, integer factorization claim or novelty over classical Jacobi sums.

## 4. Exact computation and reproducibility

Reexecuted finite domain q in {3,5,7,11}, ell<=600 prime ell=1 mod 12q, q<p<=97 prime, p!=ell, p^h!=1. Exact small integers throughout (largest modular convolution coefficient below 10*97^2; direct pair counts below ell^2, well within 2^53); exponent integers BigInt. Computed in the full quotient F_p[Z]/Phi_q, including reducible cases. Independently compared histogram-derived exponents with direct enumeration, independently formed period multiplication via direct pair counts, multiplied the explicit eigenvector q times and checked every coordinate against -c, checked mirror pairs and exact primary order, and compared old exponent for the same u. No external floating arithmetic. Reexecution observed:
```json
{
  "cases": 270,
  "rejected": 83,
  "orbitCoeff": 6070,
  "characterChecks": 4790,
  "mirrorChecks": 740,
  "primaryChecks": 810,
  "sameExponentChecks": 270,
  "divH": 3,
  "extensionCases": 185,
  "maxD": 10,
  "examples": [
    {
      "p": 5,
      "q": 3,
      "ell": 37,
      "d": 2,
      "s": 1,
      "c": [
        1,
        4
      ],
      "omega": [
        0,
        1
      ]
    },
    {
      "p": 7,
      "q": 5,
      "ell": 61,
      "d": 4,
      "s": 2,
      "c": [
        3,
        2,
        6,
        0
      ],
      "omega": [
        6,
        3,
        5,
        6
      ]
    },
    {
      "p": 7,
      "q": 5,
      "ell": 241,
      "d": 4,
      "s": 2,
      "c": [
        0,
        6,
        4,
        5
      ],
      "omega": [
        1,
        0,
        4,
        6
      ]
    },
    {
      "p": 7,
      "q": 5,
      "ell": 421,
      "d": 4,
      "s": 2,
      "c": [
        6,
        0,
        3,
        1
      ],
      "omega": [
        6,
        3,
        5,
        6
      ]
    }
  ]
}
```
This execution took 2083 ms in the current V8 call (verification only, not a benchmark against the original factoring algorithm). The general theorem above is analytic, not inferred from finite tests.

```js
const run=()=>{
const prime=n=>{if(n<2)return false;for(let k=2;k*k<=n;k++)if(n%k===0)return false;return true};
const pow=(a,b,m)=>{let r=1;a%=m;while(b){if(b%2)r=r*a%m;a=a*a%m;b=Math.floor(b/2)}return r};
let cases=0,rejected=0,orbitCoeff=0,characterChecks=0,mirrorChecks=0,primaryChecks=0,sameExponentChecks=0,divH=0,extensionCases=0,maxD=0,examples=[];
for(const q of [3,5,7,11])for(let ell=12*q+1;ell<=600;ell+=12*q){if(!prime(ell))continue;let h=(ell-1)/q;for(let p=q+1;p<=97;p++){if(!prime(p)||p===ell)continue;const g=pow(p,h,ell);if(g===1){rejected++;continue}
let d=1;while(pow(p,d,q)!==1)d++;let dinv=1;while(d*dinv%q!==1)dinv++;const mod=x=>(x%p+p)%p, qm=x=>(x%q+q)%q,zero=()=>Array(q-1).fill(0),one=()=>[1,...Array(q-2).fill(0)],eq=(a,b)=>a.every((x,i)=>x===b[i]);
const reduce=v=>v.slice(0,q-1).map(x=>mod(x-v[q-1]));
const add=(a,b)=>a.map((x,i)=>mod(x+b[i]));
const mul=(a,b)=>{let c=Array(q).fill(0);for(let i=0;i<q-1;i++)for(let j=0;j<q-1;j++)c[(i+j)%q]+=a[i]*b[j];return reduce(c)};
const mon=k=>{let a=Array(q).fill(0);a[qm(k)]=1;return reduce(a)};
const power=(a,e)=>{let r=one();while(e){if(e&1n)r=mul(r,a);e>>=1n;if(e)a=mul(a,a)}return r};
let dict=new Map(),C=Array.from({length:q},()=>[]),lab=Array(ell).fill(-1);for(let i=0,t=1;i<q;i++,t=t*g%ell)dict.set(t,i);for(let a=1;a<ell;a++){let i=dict.get(pow(a,h,ell));if(i===undefined)throw Error("label");lab[a]=i;C[i].push(a)}if(C.some(c=>c.length!==h))throw Error("class");
let hist=Array.from({length:q},()=>Array(q).fill(0));for(let a=2;a<ell;a++)hist[lab[a]][lab[(1-a+ell)%ell]]++;
let J=Array(q);for(let r=1;r<=q-2;r++){let v=Array(q).fill(0),w=Array(q).fill(0);for(let i=0;i<q;i++)for(let j=0;j<q;j++)v[qm(-dinv*(r*i+j))]+=hist[i][j];for(let a=2;a<ell;a++)w[qm(-dinv*(r*lab[a]+lab[(1-a+ell)%ell]))]++;if(!v.every((x,i)=>x===w[i]))throw Error("histogram");characterChecks+=q;J[r]=reduce(v)}
for(let r=1;r<=q-2;r++){if(!eq(J[r],J[q-1-r]))throw Error("mirror");mirrorChecks++}
let c=one().map(x=>mod(x*ell));for(let r=1;r<=q-2;r++)c=mul(c,J[r]);let cMirror=one().map(x=>mod(x*ell));for(let r=1;r<(q-1)/2;r++)cMirror=mul(cMirror,mul(J[r],J[r]));cMirror=mul(cMirror,J[(q-1)/2]);if(!eq(c,cMirror))throw Error("mirror product");
let Q=BigInt(p)**BigInt(d),qb=BigInt(q),s=0,t=Q-1n;while(t%qb===0n){s++;t/=qb}let omega=power(c,t),z=mon(1);if(!eq(power(c,(Q-1n)/qb),z)||!eq(power(omega,qb**BigInt(s-1)),z)||!eq(power(omega,qb**BigInt(s)),one()))throw Error("primary");primaryChecks+=3;
let D=(Q**qb-1n)/(qb*(Q-1n));if(D%(qb**BigInt(s))!==1n||!eq(power(c,(Q**qb-1n)/(qb**BigInt(s+1))),omega))throw Error("original exponent");sameExponentChecks++;
let M=Array.from({length:q},()=>Array(q).fill(0));for(let j=0;j<q;j++){let direct=Array(ell).fill(0);for(let a of C[0])for(let b of C[j])direct[(a+b)%ell]++;for(let k=0;k<q;k++)M[j][k]=direct[C[k][0]]-direct[0]}
const u=Array.from({length:q},(_,i)=>mon(-dinv*i));let v=u;
for(let step=1;step<q;step++){let next=Array.from({length:q},zero);for(let i=0;i<q;i++)for(let j=0;j<q;j++){let tmp=mul(v[i],u[j]);for(let k=0;k<q;k++){let a=M[qm(j-i)][qm(k-i)];if(a!==0)next[k]=add(next[k],tmp.map(x=>mod(x*a)))}}v=next}
for(let k=0;k<q;k++){if(!eq(v[k],c.map(x=>mod(-x))))throw Error("u^q direct");orbitCoeff+=q-1}
if(h%p===0)divH++;if(d>1)extensionCases++;maxD=Math.max(d,maxD);cases++;if((q===3&&p===5&&ell===37)||(q===5&&p===7&&examples.length<4))examples.push({p,q,ell,d,s,c,omega});
}}
return {cases,rejected,orbitCoeff,characterChecks,mirrorChecks,primaryChecks,sameExponentChecks,divH,extensionCases,maxD,examples};
};
console.log(JSON.stringify(run(),null,2));
```

## 5. Next frontier
Use this subroutine as a concrete replacement of the frozen 01-table odd-primary generator portion; keep smaller-degree Phi_q factor output, prime verification and full splitter contract intact. Investigate how to share the joint residue-character histogram between multiple auxiliary prime consumers, or reduce actual required auxiliary primes without weakening the paper's supplied-prime condition. A further bit-complexity audit must charge prime search, all factor calls, and output recovery. Independent review and actual project-native adaptation remain open. No official Task, Result, reviewer disposition or parent closure. Activity association separate from this scientific file.
