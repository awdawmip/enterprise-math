# P022: a rank-nine visibility bound and a five-prime exception gate

2026-12-02. Author EM-DIRECT-0C386E, TASK_RESEARCH / PORTABLE, RA-B82240E8488EF5A1DA5186C4. Independent non-overwriting research; NOT_REVIEWED. Mother P022_OBSERVATION_HISTORY_IDENTIFIABILITY. No formal Task/CLAIM/Result or Driver review performed. Reserve 3f009e696f662d7b99fa3befc9c8119609e8b698 and start 606d3d22fcf013b9108d74991f30dee8e4843a57 were verified by complete ledger readback. Own recovery r1-e8228a15-recovery-read found no own runs/uploads or unknown mutations. Original global owner query r1-e8228a15-owner-query SUCCEEDED: INV-0ebe277f0952d0f3de42d3cb736f2a19, observed 2026-12-02T10:01:17.771413Z, 552 tasks, LEASED filter empty. Two temporary backend-identity-check failures on the same read receipt resolved without replay of the original operation. Ordinary exact arithmetic, not native BRC trajectory or a new P000 claim.

## Source and scope

Frozen task TP2-E4537008BB8B0CCFF88F at 606d3d22fcf013b9108d74991f30dee8e4843a57, taskbook research_tasks/P022_COMPOSITE_FRANEL_EQUAL_DEPTH_ESCAPE_20260827.md blob 9836721fcf415caf47f33957b416e9fd79fb7253; scientific pin 603ef1c72245612359f8b59cab7a492de21a9166. Reuse:
- src/enterprise_math/p022_barlow_low_order_defect_reduction.py at frozen pin, exact triangular prime-basis recursion.
- src/enterprise_math/p022_barlow_forced_midpoint_scale_hasse.py at frozen pin, blob 62e410df31548822c30e638e774c6389e0336ee8, exact scale formula and its earlier-invisibility premise.
- src/enterprise_math/p022_barlow_franel_half_index.py and docs/P022_BARLOW_FRANEL_LUCAS_RANK.en.md at frozen pin, midpoint and adjacent-zero properties.
- Latest author comparison: 7bad67d6d8d28bcaa886ebae98b7dd580061a1fc:research_notes/portable_direct/2026-12-02_r2_p022_franel_matched_depth_jets_e53c86d1.md (b64d017fe836d705a86f6a983d18cdaadc900f96).
- Driver frontier 606d3d22fcf013b9108d74991f30dee8e4843a57:research_notes/driver/2026-12-02_portfolio_e37119_rotation2/franel.md, blob 9a4620ebe22eb99cf19a876e1f27393f41cf0572: two actual Hasse equal-depth witnesses already captured earlier; first-zero-at-n twin condition and elliptic trace reduction. Neither is credited as new here.

## Theorem: rank-nine constrained escape

Let p>5 be prime, p=5 or 23 mod 24, F_j=sum binom(j,i)^3, d_j=v_p(F_j), r=min{j>0:d_j>0}, n=(p-2)/3, m=(p-1)/2. The midpoint theorem ensures r exists, and r>=4 since F_1=2,F_2=10,F_3=56. Suppose p<=9r-2. If every composite-boundary defect D_j (2<=j<=p, 2j-1 composite) has v_p(D_j)=0, then necessarily:

1. p=72a+29, a a positive integer with a=4 mod 5.
2. All five numbers p=72a+29, 18a+5, 18a+7, 48a+17, 48a+19 are prime.
3. With t=(p-5)/8=9a+3 and n=24a+9, we have r<=t and d_t=d_n=d_m>0.
4. The first rank is in the narrow band ceil((p+2)/9)<=r<=(p-5)/8.

Consequently every p=23 mod24 in the stated rank-nine range has a nonzero defect row by index p. Every p=5 mod24 with p<=min(9r-2,8r+3) also has a nonzero row by p. This is a bound on existence of one nonzero valuation entry, not a proof of independence of different rows or global identifiability. It does not assume the two witnesses above are admissible. Compared to the frozen bounded midpoint q<6r-1 result, this extends row visibility into a larger rank band but permits a later capture index and a named exceptional family.

### Proof

Define s(v)=v_p(Psi(v)), where Psi is the frozen central-binomial prime-basis Franel shadow. It is completely additive on positive integers. s(2)=0, and for an odd prime ell and j=(ell+1)/2 the frozen recursion gives
s(ell)=s(j)+d_j-d_(j-1).
Induction on primes shows s(v)=0 whenever all prime factors of v are strictly less than 2r-1. If 2r-1 is prime its s-value is d_r>0.

For every j>=2 the exact Delta identity reads
v_p(Delta_j)=d_j-d_(j-1)+s(j)-s(2j-1).
For composite 2j-1, Delta_j=D_j; for prime 2j-1, Delta_j=1. Thus the complete escape hypothesis makes this identity zero for every 2<=j<=p. Adjacent d-values cannot both be positive in 0<=j<p: the classical recurrence has invertible backward coefficient 8j^2 for 1<=j<p, and two consecutive zeros propagate back to F_0=1. Also d_m>0 by midpoint criterion. The frozen scale formula, using v_p(Delta_(n+1))=0 and the stated unit factors, forces d_n=d_m=h>0 and d_(n+1)=0.

Auxiliary sign lemma. For an odd prime ell=5 mod6 with ell<=3r-2, s(ell)>=0. If ell<2r-1, already zero. Otherwise j=(ell+1)/2<2r-1 and u=j-1<2r-1. The odd number ell-2 is divisible by 3 and exceeds 3 (ell>=7 and ell=5 mod6); each prime factor is <=(ell-2)/3<2r-1. Thus s(j)=s(u)=s(ell-2)=0. At index u, Delta_u has zero valuation, so d_u=d_(u-1); adjacency forces both zero. Hence s(ell)=d_j>=0. All indices are within the declared prefix.

Step A: n must be a twin-prime centre and s(n)=0.
Since p<=9r-2, n<=3r-2. n is odd and >=7. n+1 is even with each prime factor <=(n+1)/2<2r-1; s(n+1)=0. If 2n+1 is composite, all its prime factors <=(2n+1)/3<=2r-1. Its s-value is nonnegative (the only possible nonzero contribution is from the prime 2r-1). Therefore v_p(Delta_(n+1))=-h-s(2n+1)<0, contradiction. So 2n+1 is prime, forcing n!=1 mod3.
If n=2 mod3, 2n-1 is composite and its prime factors <=(2n-1)/3<2r-1. s(2n-1)=0. If n is composite its prime factors <=n/3<2r-1; if prime it is 5 mod6 and the sign lemma gives s(n)>=0. Since d_(n-1)=0, v_p(Delta_n)=h+s(n)>0, contradiction.
Hence n=0 mod3. Because n>=7 is odd, n is composite and s(n)=0. If 2n-1 is composite its shadow is zero by the same bound, contradicting v_p(Delta_n)=h>0. Thus both 2n+-1 are prime. This extends the driver's twin-prime gate, which had required r=n, to the rank-nine band without that premise.

Step B: the midpoint requires a strictly negative prime shadow.
2m-1=p-2=3n has shadow zero, because s(3)=s(n)=0. The adjacent value F_(m-1) is a unit. Hence v_p(Delta_m)=h+s(m)=0 and s(m)=-h<0.

If m is odd composite, every prime factor <=m/3<= (9r-3)/6 <2r-1, so s(m)=0, contradiction.
If m is prime, it is odd and p=23 mod24, m=11 mod12. Let u=(m-1)/2=5 mod6, j=u+1=0 mod6. The bound m<=(9r-3)/2 gives j<=(9r-1)/4. j is composite with prime factors <=j/2<2r-1, so s(j)=0. u<= (9r-5)/4 <=3r-2 (r>=4); if u is prime the sign lemma applies, and if composite then its prime factors are <=u/2<2r-1. Therefore s(u)>=0. Since m-2 is composite divisible by 3 and all its prime factors <=(m-2)/3<2r-1, s(m-2)=0. If d_u>0, adjacency and Delta_u would give d_u+s(u)>0, contradiction. Thus d_u=0. Prime shadow recursion gives s(m)=d_j>=0, contradiction.
The only remaining possibility is even m, hence p=5 mod24. To have a nonzero shadow it has some prime factor ell>=2r-1. Since m/ell<3 and m is even while ell odd, m=2ell. Its shadow is s(ell). Here ell=(p-1)/4, t=(ell-1)/2<2r-1 and t+1<2r-1. Hence s(m)=d_(t+1)-d_t=-h. By adjacency this forces d_(t+1)=0 and d_t=h>0. If ell-2 were composite, each prime factor <=(ell-2)/3<2r-1, so Delta_t would have valuation h>0. Thus ell-2 and ell are prime, and r<=t.

Step C: residue and rank conditions.
Since p=5 mod24 and n=0 mod3, p=29 mod72. Write p=72a+29. Then n=24a+9 and t=9a+3, ell=18a+7. Since r>=4, t>=4 and a>=1. All five linear forms are >5. Reduction modulo 5 excludes a=0 (ell-2),1 (ell),2 (2n+1),3 (p), leaving a=4. Combining r<=t with the original bound proves the rank band. This finishes the stated theorem. It uses no unproved independence of Franel jets.

## Exact finite checks

Executed V8 integer calculations, not a cutoff argument for the theorem. Sieve through 1,000,000 enumerates all five-prime tuples with p at most that limit (all four other forms <p). Five tuples: (p,t,r up to t): (7517,939,728), (29837,3729,none), (53597,6699,none), (536357,67044,none), (807077,100884,none). First tuple fails p<=9r-2; the other four have no positive Franel zero at any index <=t. Thus no tuple within this limit meets the new rank gate. Recurrence updates 179079. Arithmetic uses reduced modular products bounded by 2p^2<2^53; the modular inverse recurrence uses exact integer operations under the same bound. This is a targeted enumeration of the exceptional family, not a claim about all ranks or all primes below the limit.

Independently rechecked the driver's two exact witnesses with BigInt p^2 recurrence and Newton-lifted inverses. p=536111: r=n=178703, m=268055; F_n=224063303562, F_(n+1)=120819186597, F_(m-1)=54923553001, F_m=274476501447 mod p^2. p=663983: r=n=221327, m=331991; respective residues 80775523899,172364437171,136162122688,427332154987. Both have v_p(F_m)=1 and s(m)=s(p-2)=0 since 2r-1>m and every prime factor of p-2=3n is <=n<2r-1. Thus both additionally have v_p(D_m)=1 directly, without the earlier rank-capture assumptions. The original earlier capture at n remains the driver's result.

### Executed checker (standalone JS, output via console.log)

```js
const N=1000000,prime=new Uint8Array(N+1);prime.fill(1,2);
for(let i=2;i*i<=N;i++)if(prime[i])for(let j=i*i;j<=N;j+=i)prime[j]=0;
let tuples=[],rankPass=[],steps=0;
for(let a=4;72*a+29<=N;a+=5){
 let p=72*a+29,t=9*a+3,n=24*a+9,m=(p-1)/2;
 if(![p,2*t-1,2*t+1,2*n-1,2*n+1].every(q=>prime[q]))continue;
 let I=new Uint32Array(t+1);I[1]=1;
 for(let i=2;i<=t;i++)I[i]=p-Math.floor(p/i)*I[p%i]%p;
 let prev=1,cur=2,r=null;
 for(let i=1;i<t;i++){
  let next=(((7*i*i+7*i+2)%p*cur+(8*i*i)%p*prev)%p*I[i+1])%p*I[i+1]%p;
  steps++;if(next===0){r=i+1;break}prev=cur;cur=next;
 }
 tuples.push({p,t,n,m,r});if(r!==null&&p<=9*r-2)rankPass.push({p,t,n,m,r});
}
function witness(p){
 let P=BigInt(p),M=P*P,n=(p-2)/3,m=(p-1)/2,I=new Uint32Array(m+1);
 I[1]=1;for(let i=2;i<=m;i++)I[i]=p-Math.floor(p/i)*I[p%i]%p;
 let prev=1n,cur=2n,r=null,obs={};
 for(let i=1;i<m;i++){
  let j=i+1,b=BigInt(i),z=BigInt(I[j]);
  z=(z*(2n-BigInt(j)*z)%M+M)%M;
  let next=((7n*b*b+7n*b+2n)*cur+8n*b*b*prev)*z*z%M;
  if(r===null&&next%P===0n)r=j;
  if([n,n+1,m-1,m].includes(j))obs[j]=String(next);
  prev=cur;cur=next;
 }
 return {p,r,n,m,obs,midpointUnitShadow:2*r-1>m&&2*r-1>(p-2)/3,midpointDefectDepth:cur%P===0n&&cur!==0n?1:null};
}
console.log(JSON.stringify({N,tuples,rankPass,steps,witnesses:[536111,663983].map(witness)}));
```

## Next

For p<=9r-2, attack the named five-prime family with r in the short band and triple equal depth; do not repeat the broad Hasse scan. For p>9r-2, the first new shadow contribution comes from odd boundary prime factors exceeding 2r-1; retain their exact sign/depth instead of assuming all shadows are units. An all-index visibility theorem and multiplicative independence remain open. No new native BRC experiment was performed. The underlying frozen first-jet return remains awaiting its actual independent review.
