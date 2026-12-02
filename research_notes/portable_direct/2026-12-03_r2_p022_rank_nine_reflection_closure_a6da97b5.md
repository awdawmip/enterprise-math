# P022: reflection closes the rank-nine five-prime exception

2026-12-03 (Asia/Shanghai). Author: ChatGPT informed independent portable researcher; worker 6aca191dbd7c8191a2ba3714fcc5be7d, run a6da97b5-5ea8-8321-a958-78f1081ac44c. Native identity not asserted. Mother P022_OBSERVATION_HISTORY_IDENTIFIABILITY. Author proof, NOT_REVIEWED. No formal Task CLAIM, Result or Driver review. Reservation fe56eba6bc36ff818832627d758298c504fa6ad9 and start 9c0b34072a10cf7f9f44417c334afe2a083b2ba0 verified by exact ledger readback. Prior own portable run YIELDED, no unresolved own ledger reservation or native write reported. Original owner read r2-a6da97b5-owner-read SUCCEEDED, INV-acf77c02c7b6ef025f391855839cfcdb, 552 tasks, LEASED filter empty as of 2026-12-02T17:12:26.749647Z (snapshot, not a live claim grant).

## Sources and mathematical scope

Highest consumed prior frontier: 0d6cef2f8397ccb40d98fa96db26d9753133f6fd:research_notes/portable_direct/2026-12-02_r1_p022_rank_nine_five_prime_gate_e8228a15.md, blob 03ea79b8df8c996a5e39fd24e6cd7f5c927d469f. Reuse its rank-nine necessary condition, author-proved and not independently admitted. Taskbook 606d3d22fcf013b9108d74991f30dee8e4843a57:research_tasks/P022_COMPOSITE_FRANEL_EQUAL_DEPTH_ESCAPE_20260827.md, blob 9836721fcf415caf47f33957b416e9fd79fb7253. Frozen science 603ef1c72245612359f8b59cab7a492de21a9166:
- src/enterprise_math/p022_barlow_forced_midpoint_scale_hasse.py (62e410df31548822c30e638e774c6389e0336ee8);
- src/enterprise_math/p022_barlow_low_order_defect_reduction.py (5ae80f1806dfb35f76907d06e73016e0401e8d60);
- docs/P022_BARLOW_FRANEL_LUCAS_RANK.en.md (e19b9b285880ed4a1db8fca476aad8a860fc5608).
Reflection is prior mathematics (Jarvis--Verrill arXiv:0905.4187, Lemma 2.6, as cited by frozen source); no new claim of that congruence. This is exact ordinary Franel arithmetic, not native heartbeat/BRC execution, a P000 derivation or a proof of global identifiability.

## Result 1. Full rank-nine row visibility (no residual exceptional family)

Let p>5 be prime with p=5 or 23 mod 24. Let F_i=sum_{k=0}^i binom(i,k)^3, d_i=v_p(F_i), and r=min{i>0:d_i>0}; r exists by the forced midpoint property. If p<=9r-2, then there exists j in [2,p] with 2j-1 composite and v_p(D_j) != 0.

This closes the five-prime exception left open in the prior author proof. The result is a nonzero row statement, not a pivot-at-each-column statement; the range p>9r-2 and global independence remain open.

## Result 2. Quantitative local paired-boundary certificate

Define Psi as the frozen multiplicative Franel shadow of the central-binomial integer basis and s(v)=v_p(Psi(v)). For odd primes p, s is completely additive, s(2)=0, and for an odd prime q, s(q)=s((q+1)/2)+d_{(q+1)/2}-d_{(q-1)/2}. Induction on q gives s(v)=0 if every prime factor of v is <2r-1. The exact identity is v_p(Delta_i)=d_i-d_{i-1}+s(i)-s(2i-1); Delta_i=D_i at composite boundaries, and Delta_i=1 at prime boundaries.

Assume the following, weaker than all-defect escape:
- p=72a+29 prime, a>=1 an integer, p<=9r-2;
- t=9a+3=(p-5)/8, ell=2t+1 prime;
- h=d_t>0.
In particular r<=t. No assumption about equal depth at the third-index or midpoint is needed for this local certificate.

Put J=3t+2, K=5t+3. Then J+K=p and 2J-1=3ell, 2K-1=5ell are composite. If J is prime, also put u=(J-1)/2; 2u-1=J-2=3t is composite. At least one of D_J, D_K and (only when J is prime) D_u has valuation >=ceil(h/2).

Proof. First r>=ceil((p+2)/9)=8a+4, hence 2r-1>=16a+7. Both t and t+1 are strictly below 2r-1; adjacency of zeros is impossible in the single-digit Franel range (recurrence with invertible backward coefficient 8i^2 for 1<=i<p, propagating two zeros to F_0=1). Therefore d_{t+1}=0 and the prime recursion gives s(ell)=-h. Consequently s(3ell)=s(5ell)=-h, since 3,5<2r-1.

Also K=45a+18=3(15a+6), and 15a+6<16a+7, so s(K)=0. J=27a+11<4r-2. If J is composite, each prime factor is <=J/2<2r-1 and s(J)=0. If J is prime then u=(27a+10)/2 and u+1=(27a+12)/2 are both <2r-1. Thus s(u)=s(u+1)=0. In particular s(J)=d_{u+1}-d_u>=-d_u. Since J-2=3t, s(2u-1)=0. If d_u>0, adjacency forces d_{u-1}=0 and the exact earlier defect valuation is v_p(D_u)=d_u. All indices used here are positive and strictly below p.

The crucial reflection pairing is J+K=p, so K=p-1-(J-1), K-1=p-1-J. By the frozen reflection congruence F_i=(-8)^i F_{p-1-i} mod p, positivity of d_i is reflected, though exact depths need not agree. If d_J-d_{J-1}<0, then d_{J-1}>0 and d_J=0, so d_K>0 and d_{K-1}=0. Hence v_p(D_K)=d_K+h>=h+1. If d_J-d_{J-1}>=0, then v_p(D_J)>=h+s(J). For composite J this is >=h. For prime J it is >=h-d_u. If d_u>=ceil(h/2), the earlier D_u has valuation d_u. Otherwise h-d_u>=ceil(h/2). This proves the quantitative certificate in all cases, without any equality-of-reflected-depth assumption.

To prove Result 1, suppose all composite defects through p have zero valuation. The prior rank-nine theorem forces p=72a+29, a>=1 (indeed a=4 mod 5), ell=18a+7 prime, r<=t, and d_t=d_n=d_m=h>0 with n=(p-2)/3 and m=(p-1)/2. All hypotheses of Result 2 follow. The positive defect it produces contradicts complete escape. The new argument uses the negative prime shadow at ell twice, at the composite multiples 3ell and 5ell, whose boundary indices are reflection-paired. It does not try to rule out the isolated Franel equal-depth signature itself, which can exist without global escape.

## General sign observation and next frontier

For 2<=i<=p-2 define B_i=s(2i-1)-s(i). If both Delta_i and Delta_{p-i} have valuation zero, then B_i=d_i-d_{i-1}, B_{p-i}=d_{p-i}-d_{p-i-1}. Adjacency and reflection imply that these two B's have opposite strict signs or both vanish. This holds without equality of their absolute depths. It supplies a reusable obstruction when two composite boundaries carry same-sign transported shadows. At p>9r-2 the small-factor bounds used in the prior rank-nine gate no longer suffice; next determine the first negative shadow at larger prime factors and seek other reflection-paired odd multiples. Full identifiability and independence of valuation columns remain unresolved. No native runtime experiment or independent review performed.

## Executed targeted finite regression (not the proof)

Extend the earlier five-prime tuple enumeration from p<=1,000,000 to p<=10,000,000, testing the frozen rank interval r<=t and p<=9r-2. All 15 tuples, displayed as p:t:r (null means no positive zero through t):
7517:939:728; 29837:3729:null; 53597:6699:null; 536357:67044:null; 807077:100884:null;
1326197:165774:null; 2782757:347844:null; 2940437:367554:null; 3167597:395949:293114;
3475757:434469:null; 4156157:519519:null; 4485557:560694:null; 5886677:735834:null; 7887557:985944:null; 9750557:1218819:null.
5,808,634 recurrence updates; zero passing rank candidates; actual JS run 1886 ms. The 2 detected ranks violate the lower rank condition; 13 have no zero through t. The new all-rank-nine theorem relies on the written proof, not this finite test. All arithmetic is exact integer Number: p^2<=10^14, the two modular products sum to less than 2p^2<2^53; polynomial coefficients below 7*(N/8)^2+7*N/8+2<2^53. The inverse recurrence supplies exact reduced field inverses and all indices are <p.

```js
const N=10000000,prime=new Uint8Array(N+1);prime.fill(1,2);
for(let i=2;i*i<=N;i++)if(prime[i])for(let j=i*i;j<=N;j+=i)prime[j]=0;
let tuples=[],rankPass=[],steps=0;
for(let a=4;72*a+29<=N;a+=5){
 const p=72*a+29,t=9*a+3,n=24*a+9;
 if(![p,2*t-1,2*t+1,2*n-1,2*n+1].every(q=>prime[q]))continue;
 const I=new Uint32Array(t+1);I[1]=1;
 for(let i=2;i<=t;i++)I[i]=p-Math.floor(p/i)*I[p%i]%p;
 let prev=1,cur=2,r=null;
 for(let i=1;i<t;i++){
  const sq=i*i;
  const next=((((7*sq+7*i+2)%p*cur+(8*sq)%p*prev)%p*I[i+1])%p*I[i+1])%p;
  steps++;if(next===0){r=i+1;break}prev=cur;cur=next;
 }
 tuples.push({p,t,r});if(r!==null&&p<=9*r-2)rankPass.push({p,t,r});
}
console.log(JSON.stringify({N,tuples,rankPass,steps}));
```
