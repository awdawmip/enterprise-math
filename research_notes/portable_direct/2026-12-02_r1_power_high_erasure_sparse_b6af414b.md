# POWER robust sparse period identification: two unbounded hole constructions and an exact boundary
Researcher: EM-DIRECT-0C386E / RA-B82240E8488EF5A1DA5186C4
Event: r1-power-high-erasure-b6af414b. Mode: informed independent PORTABLE. Author proof, NOT_REVIEWED. No formal Task execution or Result.
Mother: OBJ-POWER-ROBUST-SPARSE-PERIOD-IDENTIFICATION.
Scope: external integer equality-observer model; P000 unchanged; no assertion of native X6/BRC arithmetic realization.
Frozen task publication 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RTASK-POWER-HIGH-ERASURE-SPARSE-20260927/TP2-89CBBF51A73C72E8AC03.json; taskbook at same commit research_tasks/RTASK-POWER-HIGH-ERASURE-SPARSE-20260927.md (blob e5eba05a132a4d1988c2e6924004c76f3bb97c07, unchanged at current read).
Baseline 6b40284e808edb8bf74ff07ffa9efaf02bcfd021:research_notes/power_span_erasures_20260923_16243626C61A/REPORT.md (blob 78d8456b798855bc48d3df62d07840a78da22c72) and src/enterprise_math/group_ring_span_erasures.py (blob 69b80c825723e63c617ee32f9fed34b0c2dc1467). Both read, no modification. Baseline candidate not independently admitted. This note derives and tests new results using its exact combinatorial criterion; no original modular arithmetic implementation run, no practical order-finding claim.

## Observer and cut lemma
Let H,e be integers, 1<=H, 0<=e<H. A=e+max(H,2e) is the inherited minimum-span candidate, proved by the frozen baseline; we do not re-prove or re-count it. On marks S subset [0,A] intersect Z retain exact equality partitions by residues modulo order, after <=e known unprotected mark erasures. All r<=H individually identified, larger orders one output class (not necessarily one signature).
Use baseline c_D(r)=gcd{d in D:r|d}; empty gcd=0. If the fixed-point condition fails then either no divisible difference (alias 2r) or prime p divides c_D(r)/r, alias pr. Conversely r and pr have identical surviving partitions exactly when each coarse residue mod r retains only one fine residue mod pr. Thus minimum destructive deletion over r<=H and primes p with pr<=A, always including 2, is min of C_p(S,r)=|S|-sum_c max_f |S intersect fine(c,f)|. It suffices to prove C_p>=E=e+1 for all tested labels. This uses the prior exact residual observer, including above-H aliases.
For the full interval I=[0,A], N=A+1, the residue classes mod r are consecutive chains. Their p-cut is m-ceil(m/p), >= floor(m/2). Write F_N(r)=r floor(N/(2r))+max(0,N mod (2r)-r). Then C_p(I,r)>=F_N(r), equality p=2, and F_N(r)>=ceil((N-r)/2) since each of r classes loses at most one unit in rounding. If 2r<=N then F_N(r)>=r; if 2r>N and r<=A then F_N(r)=N-r.
Removing t marks reduces any C_p by at most t (the maximum retained class can only decrease, while |S| decreases t). A deleted mark in a singleton chain costs zero. Removing an endpoint of a 3-mark chain leaves adjacent chain indices, distinct mod every prime, so the new contribution 1 is at least the old parity contribution 1. This lets us preserve the exact parity lower bound even when naive independent translated lag witness pairs share endpoints.

## Theorem I: H/3<e<H/2, linear saving away from the transition
Assume integers e,H,t with 1<=t, 2e+3t<=H<3e. A=H+e. Choose
S=I minus {e+t,e+t+1,...,e+2t-1}.
Then |S|=H+e+1-t, endpoints remain, every <=e erasures preserves all target distinctions.
Proof: If r<=H-e-2t, F_N(r)>=ceil((N-r)/2)>=e+t+1. If H-e-2t<r<=N/2, F_N(r)>=r>=e+t+1. If N/2<r<=H-t, F_N(r)=N-r>=e+t+1. In all three cases the t removed marks cost at most t. For r>H-t, 2r>N (from H>=2e+3t), and each hole x satisfies A-r<=e+t-1<x<r. Its coarse class is singleton. No cut loss, and F_N(r)=N-r>=e+1. This covers every prime including 2 when 2r>A.
Take t=floor((H-2e)/3) when positive. In particular H=3e-1 saves floor((e-1)/3) positions, asymptotically 1/12 of the dense interval size. This is mark saving at the inherited optimum span, not a global minimum-count claim.

## Theorem II: H/2<e<H, linear saving for H near e
Assume integers t>=1, e>=9t, e<H<=floor((3e-7t)/2). A=3e. Choose
S=I minus {6t+1,...,7t}.
Then |S|=3e+1-t and every <=e erasures preserves identification.
Proof: for r<=e-2t, F_N(r)>=ceil((3e+1-r)/2)>=e+t+1, sufficient after t holes. For r>e-2t, every hole x has 0<x<r, x+2r<=7t+2H<=3e and x+3r>3e because x>=6t+1 and r>=e-2t+1. Thus its coarse residue contains exactly three marks with hole at its first endpoint. The t holes are distinct coarse classes. Each modified class has contribution 1 for every prime and unmodified classes at least their original parity contribution. Hence C_p(S,r)>=F_N(r)>=e+1 using baseline full interval threshold. In particular t=min(floor(e/9),floor((3e-2H)/7)) when positive. For H=e+1 and e>=9, t=floor(e/9) except where the displayed min says otherwise; asymptotic saving ~1/27 of dense count. No independent-copy assumption.

## Theorem III: exact count at H=2e and H=2e-1
(a) H=2e, e>=1: A=3e, and dense I is the unique feasible support. Indeed r=2e,p=2 has exactly e+1 disjoint pairs x,x+2e (0<=x<=e) so every endpoint in [0,e] union [2e,3e] is compulsory. At r=e, the class 0 has four points 0,e,2e,3e and all e-1 other classes have three points x,x+e,x+2e. Their total parity cut is exactly e+1. The endpoints of each 3-chain are already compulsory and are same parity. Its middle must be kept to preserve the contribution 1. Therefore all marks required.
(b) H=2e-1, e>=7: minimum mark count is exactly 3e-1. Necessity: at r=e,p=2 full cut is e+1, so all four points in residue 0 and every middle point x+e (1<=x<e) are required (without middle the two remaining points cannot witness parity). Thus [e,2e] compulsory. At r=H,p=2 the e+2 disjoint pairs cover [0,e+1] union [2e-1,3e], leaving at most one pair damaged since at least e+1 pairs must remain. Every possible omission lies in one of those pairs. At most 2 omissions, |S|>=3e-1.
Sufficiency: omit exactly 3 and 2e+2. For e>=13, for r<=e-4 use F_N>=ceil((N-r)/2)>=e+3. For r=e-j (j=1,2,3), N=3r+3j+1 with 3j+1<=r, so F_N=r+3j+1=e+2j+1>=e+3 (formula valid even at equality). For e+3<=r<=N/2, F_N>=r; for N/2<r<=2e-2, F_N=N-r>=e+3. All these withstand two holes. Only r=e,e+1,e+2,H remain. At r=e holes are endpoints of distinct 3-chains (residues 3 and 2); at r=e+1 they are endpoints of distinct 3-chains (residues 3 and 0). Parity lower bound preserved. At r=e+2, hole 3 is first of a 3-chain, while hole 2e+2 is last in distinct residue e, costing at most 1 against the parity baseline. F_N(e+2)=e+2. At r=H the two holes are exactly one of the disjoint pairs and the cut falls from e+2 to e+1. These arguments hold for every tested prime. For e=7,...,12, the complete finite check below verifies all labels, so the exact statement covers every e>=7. For e<=6 no optimum asserted at H=2e-1.
This identifies a sharp obstruction at the transition H=2e, and a two-mark exact saving immediately on the other side. No full-span construction can beat that count there.

## Executed exact checks and replay
Executed in V8 integer Number arithmetic (all values <= 256 or counts < 10^6; exactly represented). The cut calculation uses independent quotient residue floor(x/r) mod p, equivalent to frozen fine class x mod pr. Exhaust all r and prime labels including above-H alias 2; no random erasures and no modular exponent generation. H,e ranges and exact counts below. Cases I=1891, II=812, III=58 (total 2761), tested labels 793589, violations 0. Examples (H,e,A,marks,min cut): (47,16,63,59,17); (95,32,127,118,33); (191,64,255,235,65); (33,32,96,94,33); (65,64,192,186,65); (13,7,21,20,8); (127,64,192,191,65).
Replay code:
```javascript
const A=(H,e)=>e+Math.max(H,2*e);
const primes=n=>{let v=[];for(let p=2;p<=n;p++){let ok=true;for(let j=2;j*j<=p;j++)if(p%j===0){ok=false;break}if(ok)v.push(p)}return v};
function certify(H,e,holes){let a=A(H,e),ps=primes(a),S=Array.from({length:a+1},(_,i)=>i).filter(i=>!holes.includes(i));let best=Infinity,witness=null,checks=0;for(let r=1;r<=H;r++){let P=ps.filter(p=>p*r<=a);if(!P.length)P=[2];for(let p of P){let groups=new Map();for(let x of S){let c=x%r,f=Math.floor(x/r)%p;if(!groups.has(c))groups.set(c,new Map());let g=groups.get(c);g.set(f,(g.get(f)||0)+1)}let cost=S.length;for(let g of groups.values())cost-=Math.max(...g.values());checks++;if(cost<best){best=cost;witness=[r,p]}}}return {best,witness,checks,marks:S.length,span:a}}
let counts={I:0,II:0,III:0,checks:0},bad=[];
for(let e=1;e<=64;e++){
for(let H=2*e+3;H<3*e;H++){let t=Math.floor((H-2*e)/3),holes=Array.from({length:t},(_,i)=>e+t+i),v=certify(H,e,holes);counts.I++;counts.checks+=v.checks;if(v.best<=e)bad.push({I:[H,e,t,v]});}
for(let H=e+1;H<2*e;H++){let t=Math.min(Math.floor(e/9),Math.floor((3*e-2*H)/7));if(t<1)continue;let holes=Array.from({length:t},(_,i)=>6*t+1+i),v=certify(H,e,holes);counts.II++;counts.checks+=v.checks;if(v.best<=e)bad.push({II:[H,e,t,v]});}
if(e>=7){let H=2*e-1,v=certify(H,e,[3,2*e+2]);counts.III++;counts.checks+=v.checks;if(v.best<=e)bad.push({III:[H,e,v]});}}
if(bad.length||counts.I!==1891||counts.II!==812||counts.III!==58||counts.checks!==793589)throw Error(JSON.stringify({counts,bad}));
return {counts,bad};
```
The frozen examples H=6,e=4,A=11 with deletion 4,5,6,7 and alias 4/8, and S=(0,1,3,6), H=1,A=6 with delete1 and alias 1/3, remain in force; no changed observer or parity-only general certificate. The new lower bounds concern this exact nonadaptive observer, not practical factoring, period complexity or noise channels.

## Remaining frontier
General optimum support size outside the two exact boundary lines remains open. In particular H=2e+s with s=1,2, and H between floor((3e-7)/2)+1 and 2e-2: refine simultaneous critical pair/chain constraints or prove lower bounds matching more efficient supports. Compare current native task continuation if it reveals later evidence; no claim of historical novelty, native completion, independent review or Foundation promotion.
Own recovery r1-b6af414b-own-recovery: no runs/uploads, no pending own mutation in returned list; owner list r1-b6af414b-owner-list SUCCEEDED, 552 tasks aggregate no LEASED, snapshot INV-b8d15a0ca235881f02e857ea49fe7e5c at 2026-12-01T19:02:03.837832Z. No protected task state changed.
