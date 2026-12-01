# Native trisector: residue-fibre spectrum and exact fixed-readout versus envelope capacity
Date: 2026-12-02 (Asia/Shanghai)
Mother: NATIVE_TRISECTOR_FOUNDATION_GENERATIVITY
Author: ChatGPT informed portable independent derivation, worker 6aca191dbd7c8191a2ba3714fcc5be7d, platform run 7a61bb1a-d1b0-832c-8bee-7e5e9d99cb61. Native researcher SID unconfirmed; no formal CLAIM, Result, review, or Activity association asserted. PARTIAL. No modification of foundation or historical artifacts.

## Immutable provenance and scope
- Map snapshot 7a19cc17df741f4f41277b9b60484009dccc4dd3, taskbook blob 5749dcd814c36fbcd14f354a18bb0f437ec72d48, publication TP2-40E602603558313A7D41, task RS-NATIVE-TRISECTOR-INVARIANT-READOUT-FOUNDATION-DERIVATION-INTEGRATION-AUDIT.
- Prior author EM-NTIRF-4E5B74, frozen Result RR-DDF27FE0D58FF6F9B8E4, owner head 56f5bcb4cd38db2928b27c4395c4fcc1fd1efa26. Record at 1b9b051a6027963a23f3ef5e07443440ab28b032: research_result_records/RS-NATIVE-TRISECTOR-INVARIANT-READOUT-FOUNDATION-DERIVATION-INTEGRATION-AUDIT/RR-DDF27FE0D58FF6F9B8E4.json, blob 3c6194e1bba19a6e81b35f03f767f7f36e2d9547. Full prior return and dependency ledger at map pin, matching frozen blobs 826728048eb6c28ea697c7d0a8bf016708d8cfaf and 653b3890cd5e9b83acc02080f9c9a6ebc6219230. Exact native owner query r2-7a61bb1a-trisector-owner-read SUCCEEDED, as-of 2026-12-01T22:15:46.423689Z, HANDOFF_READY/NEEDS_DISPATCH, no active actor or claim, previous RR NOT_REVIEWED. This read is not native write authority.
- Accepted torsor proof research_returns/NATIVE_SHELL_GRADE_MONOTONE_INTEGER_ALLOCATION_FOUNDATION_AUDIT_RETURN_20260827.md at frozen execution base 06bcecfb8136d9a9035d565fcdef0a5d4c3617af; existing support module src/enterprise_math/native_trisector_coupled_closure.py at map pin (blob 01dc2fae...); previous admitted theorem research_notes/NATIVE_TRISECTOR_COUPLED_CLOSURE_AUDITED_RESEARCH_THEOREM_NODE_20260826.md. Native semantics admissibility at 06bcecfb8136d9a9035d565fcdef0a5d4c3617af, including NSA13. Current P000 V4/V5 retained; the frozen three-axis shell is a typed historical arithmetic slice, not a replacement for X6. Classical finite-field calculations here are support mathematics on the frozen quotient, not native BRC execution or a new physical rail.
- Prior work already proves the S3 torsor, frame-free balanced orbit barycenter ceiling Z(r)=1+(3r^2+epsilon(r))/2 for r>=2, even packet saturation {5,7}, universal breaker q=5 and maximal translated-phase gap 9. These are credited, not new.

## 1. Exact residue-target reinterpretation
Let q>=5 be prime and epsilon(r)=r mod 2 in {0,1}. Define the fixed scalar residue word w_q(r)=Z(r) mod q. Define F_q(h) as the subset of Z/(2q) of indices with w_q(r)=h, h in F_q. The arithmetic formula has period 2q modulo q; use positive representatives r>=2, so formal representatives 0 and 1 do not extend the original orbit theorem to exceptional shells. For H=1-h, the condition equals H+(3r^2+epsilon)/2=0 mod q. Hence the translated-phase envelope can be defined from a single fixed scalar readout and the entire family of its target fibres; no translated allocation or selected frame is needed. In particular lambda+c for c nonzero is not a grade-monotone gapless bijection onto the same positive integers, so translation is not an admissible change of frame. This distinction does not reject the earlier translated-scalar theorem.

## 2. All-prime fibre spectrum
Write chi for the Legendre symbol extended by chi(0)=0. CRT makes each root of x^2=-2H/3 lift to exactly one even residue mod 2q and each root of x^2=-(2H+1)/3 to exactly one odd residue. Thus
n(h)=|F_q(h)|=2+chi(-2H/3)+chi(-(2H+1)/3).
Let c=chi(3)+chi(-3). The number N_j of target residues with exactly j positions, for j=0,...,4, is
N_0=(q-3+c)/4, N_1=1-c/2, N_2=(q-1)/2, N_3=1+c/2, N_4=(q-3-c)/4.

Proof: the H-images of the even and odd branches are A=(-3/2)*Squares and A-1/2, each size (q+1)/2. Their intersection I counts independent-sign orbits of pairs u,v with 3(u^2-v^2)=1 (interchanging variables only exchanges the sign convention). The factorization (u-v)(u+v)=1/3 yields q-1 pairs. By Burnside, sign-flips separately fix 1+chi(3) and 1+chi(-3) pairs; simultaneous reversal fixes no pair. Each orbit determines exactly one common value, since roots of a square differ only by sign. Therefore I=(q+1+c)/4. The complement of the union has size I-1. There are two distinct ramification targets H=0,-1/2, with one branch having a single root. At each such target the other branch either has zero or two roots, giving respectively 1 or 3 lifts. The number of three-lift targets is 1+c/2, and one-lift targets 1-c/2. The remaining common targets have four lifts, giving N_4=I-N_3. Subtracting N_0,N_1,N_3,N_4 from q gives N_2. This also satisfies sum j*N_j=2q. This is a spectrum refinement of the existing support-orbit formula, not a new attribution of Burnside mathematics.

The universal residue hit predicate is N_0=0. At q=5 c=-2, so yes; at q=7 c=0 and N_0=1; q>=11 implies N_0>0 since c>=-2. This rederives the known unique breaker at quotient strength without a physical phase translation.

## 3. Exact cyclic gap reconstruction and capacity distinction
For nonempty F_q(h), let S={min(t,2q-t):t in F_q(h)}, sorted. Reflection preserves parity and square, so F_q(h)=S union (-S) modulo 2q. The maximal number K(q,h) of consecutive nonhits is one less than the largest cyclic distance between consecutive hits:
K(q,h)=max(2 min S, 2(q-max S), max adjacent difference in S)-1.
For one representative omit the adjacent-difference term. Reflection pairs the interior gaps; the two boundary gaps have the stated doubled lengths (zero when an endpoint itself is hit). These exhaust the cyclic gaps, including the singleton endpoint case. For empty fibre K=+infinity by periodicity. A gap of any indicated length occurs at arbitrarily large positive shells, so r>=2 is respected.

At q=5 the exact (h,H mod 5,fibre,K) table is:
0,1,{3,4,6,7},5
1,0,{0},9
2,4,{2,8},5
3,3,{1,9},7
4,2,{5},9

Consequently the fixed native zero-target capacity K(5,0)=5 (example missing interval r=8,...,12 between hits 7,13), while max_h K(5,h)=9 (h=1, r=11,...,19 between hits 10,20). Thus 9 is a correct target-envelope observable, not the uninterrupted nondivisibility capacity of the single unshifted scalar. The envelope depends only on the unlabelled fibre partition, so is invariant under any permutation of target names. A distinguished target capacity requires preserving that target. The actual positive-label allocation does not provide a freely selectable translated physical phase.

For the prior mixed-parity finite window extremum (k-2)(k-4), the envelope k=9 retains 35 and pair {5,7}; plugging in the fixed-zero k=5 instead gives 3 and {1,3}. The prior matched boundary chain uses the envelope, not the fixed-zero capacity. These are different well-defined arithmetic observables; no contradiction with the previous theorem under its stated maximum-over-H quantifier. No new Foundation/N0 or physical rail conclusion follows. The exact open dependency is whether the intended longitudinal observer realizes the all-target envelope (rather than a fixed arithmetic target) from native operations, with target and observer semantics preserved.

## 4. Exact finite verification
Executed 2026-12-01T22:18:34.468Z to 22:18:46.214Z. JS exact integers within safe range, no floating approximation, no external implementation claimed. Direct period enumeration vs independently constructed parity-lifted square roots, all target hit counts, reflection gap formula, and spectrum checked. Prime trial division. Empty fibres counted separately, not assigned finite gaps. No assertion of independent human review. Output:
```json
{
  "limit": 2000,
  "primes": 301,
  "targets": 277045,
  "positions": 554090,
  "missing": 69032,
  "finite": 208013,
  "maxq": 1999,
  "example": {
    "hist": [
      0,
      2,
      2,
      0,
      1
    ],
    "rows": [
      {
        "h": 0,
        "H": 1,
        "fiber": [
          3,
          4,
          6,
          7
        ],
        "gap": 5
      },
      {
        "h": 1,
        "H": 0,
        "fiber": [
          0
        ],
        "gap": 9
      },
      {
        "h": 2,
        "H": 4,
        "fiber": [
          2,
          8
        ],
        "gap": 5
      },
      {
        "h": 3,
        "H": 3,
        "fiber": [
          1,
          9
        ],
        "gap": 7
      },
      {
        "h": 4,
        "H": 2,
        "fiber": [
          5
        ],
        "gap": 9
      }
    ]
  }
}
```
Reproduction (same function executed):
```js
function verify(limit=2000){
 const prime=n=>{for(let d=2;d*d<=n;d++)if(n%d===0)return false;return n>=2};
 const mod=(x,q)=>((x%q)+q)%q;
 let primes=0,targets=0,positions=0,missing=0,finite=0,maxq=0,example=null;
 for(let q=5;q<=limit;q++)if(prime(q)){
  primes++;maxq=q;targets+=q;positions+=2*q;
  const inv2=(q+1)/2,inv3=q%3===1?(2*q+1)/3:(q+1)/3;
  const sq=new Set(Array.from({length:q},(_,x)=>x*x%q));
  const chi=x=>{x=mod(x,q);return x===0?0:sq.has(x)?1:-1};
  const fibers=Array.from({length:q},()=>[]);
  for(let r=0;r<2*q;r++)fibers[(1+(3*r*r+(r%2))/2)%q].push(r);
  const hist=[0,0,0,0,0], rows=[];
  for(let h=0;h<q;h++){
   const H=1-h, even=mod(-2*H*inv3,q),odd=mod(-(2*H+1)*inv3,q);
   const f=fibers[h];hist[f.length]++;
   if(f.length!==2+chi(even)+chi(odd))throw Error("fiber count");
   const reps=new Set();
   for(let x=0;x<q;x++){
    const x2=x*x%q;
    if(x2===even){const t=x%2===0?x:x+q;reps.add(Math.min(t,2*q-t))}
    if(x2===odd){const t=x%2===1?x:x+q;reps.add(Math.min(t,2*q-t))}
   }
   const S=[...reps].sort((a,b)=>a-b);
   const reconstructed=[...new Set(S.flatMap(s=>[s,(2*q-s)%(2*q)]))].sort((a,b)=>a-b);
   if(JSON.stringify(reconstructed)!==JSON.stringify(f))throw Error("fiber reconstruction");
   let gap=null;
   if(f.length){
    finite++;
    gap=Math.max(...f.map((v,i)=>(i+1<f.length?f[i+1]:f[0]+2*q)-v))-1;
    const g=Math.max(2*S[0],2*(q-S[S.length-1]),...S.slice(1).map((v,i)=>v-S[i]))-1;
    if(g!==gap)throw Error("gap");
   }else missing++;
   if(q===5)rows.push({h,H:mod(H,q),fiber:f,gap});
  }
  const c=chi(3)+chi(-3),expected=[(q-3+c)/4,1-c/2,(q-1)/2,1+c/2,(q-3-c)/4];
  if(JSON.stringify(hist)!==JSON.stringify(expected))throw Error("histogram "+q+" "+hist+" "+expected);
  if((hist[0]===0)!==(q===5))throw Error("breaker");
  if(q===5)example={hist,rows};
 }
 return {limit,primes,targets,positions,missing,finite,maxq,example};
}
console.log(JSON.stringify(verify()));
```

## 5. Handoff
New proof: full five-bin residue-fibre spectrum, exact per-target cyclic gap reconstruction, fixed-zero/envelope separation and a target-partition invariant interpretation of translated phase maximum. Prior breaker uniqueness and torsor are reused. No new canonical Result or acceptance. Request independent review of this scoped increment together with the frozen return. Next question on later allocation: construct a typed native longitudinal observer that genuinely sees the residue-target fibre partition, or prove an obstruction for the allowed fixed-target operations. Do not rederive the old torsor or repeat the same prime scan.