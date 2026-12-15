# Critical dyadic slack separates optimal QR-trace mean costs

2026-12-15. Informed portable research, own ChatGPT author invocation 8c30444a-c3c4-8330-9f6a-590401fe65a1. UNREVIEWED / NOT_ADMITTED; no native Task, CLAIM, Result, Driver review, or Activity registration claimed. Original authors and contributions unchanged. This is a new deduction from the stated author-side capacity and construction results, not an independent acceptance of their full proofs.

## Input and obligation

- Parent OBJ-FACTOR-BLIND-SQUARE-MULTIPLICATIVE-SHELL-BRIDGE, OPEN generation OG-15318E228599F6A76626 at 152fbe7fca3147669439bf2715a2d8bb648e4a90:research_objective_records/OBJ-FACTOR-BLIND-SQUARE-MULTIPLICATIVE-SHELL-BRIDGE/OG-15318E228599F6A76626.json (blob eb657f90406407ff361fcbbe69fb8a306935c3c0).
- Original task at 67b5e531c597375c40b31f252e1468ecf11a8444:research_tasks/FACTOR_BLIND_QR_CRT_PREFIX_INDEX_COST_20261013.md; accepted narrow child RR-79DED8D7DF67EEB5FB57, DR-A1CDCEE97F3295286EE6 at 33fe608e15a079a32a345ffdd704369f821e0fb4. Exact public-N squarefree QR/CRT rank/select and paid complete-list obstruction, NOT the adaptive trace mean or S1/S2/S3. No repeat of that child or earlier finite tests.
- Current strategy v1 common guidance and matching map at 09182abb4263e2d0db147ec406d14a27f425aff9:research_priorities/current_strategy.json (blob 34669595ca86c0208cc72ea696d4e6379e6eed03), research_controls/mother_problem_allocation_map.json (blob 628db50495e7c39e6b7fd763a69b771b32642369). No specialized route for this mother. Map's portable unit QR_TRACE_CRITICAL_MEAN_LIMITS explicitly asks whether the limiting position alone determines the mean at the dyadic boundary, keeping the fixed-odds-first limit and paid origin; separately D+2 tails.
- Frontier at dc561c8cc7ab42e5979036cf5d4c3843d8b660c5:research_notes/portfolio/2026-12-12_r50/factor/adaptive/average/README.md (blob 87c46325d511c932c3e76ef693caa13fa98b70e3); same directory capacity.md (028637b426b6069ec6a8d8e98c971299ecd30aaa) and tails.md (80d026a1c33d9b8c76bb44c96ea61664bfc95fc3). All three are author evidence. The following deduction uses their capacity Lemma 3 and short-path construction (6), plus tails sections 2 and 5 for the second part. Read and recombined the displayed inequalities; earlier local p-adic capacity classification and the Haar-model convergence are not independently re-proved in this unit.
- P000 and native X6, separate time, joint relation and residual-fidelity companions retained. This is only the previously scoped integer offset joint QR-bit observer, not a replacement ontology, factor-only quotient, or claim that the observer reconstructs the joint state. The full conjunction and conditional query history remain intact.
- Actual reserve 09182abb4263e2d0db147ec406d14a27f425aff9 and start 95a67a847eb66d72c68299acab95104d38bcd5ab, both immutable ledger bytes verified. Source portable permission as in the map and docs/PORTABLE_RESEARCH_PROTOCOL.md. No protected native run.

## 1. Separate the two limits at a critical position

Use exactly the prior notation: C=2 lambda/15, K=#{j>=0:5^j<C}, q(d)=2^(d-1)-(d-1) for d>=2, D=min{d:K<=q(d)}, T=2^(D-1), S=T-K. theta=19/288. A_e(C) is the optimal mean with worst depth D+e at the full-trace optimal risk, with k->infinity for FIXED C first. No interchange of limits.

From capacity.md Lemma 3, its displayed weight inequality for two different leaves of depths l,r, at d=D and n=K, is

2K-4(D+3) <= 2^D(1-2^(-l)-2^(-r))+8D+4.

Thus the explicit necessary inequality is

T(2^(-l)+2^(-r)) <= S+6D+8.              (N)

The mean lower bound from average/README section 6 is (1-theta)l+theta r-O(D/C), with l<=r chosen as the two smallest leaf depths. This follows from bounding the mass of one shallowest leaf by the largest possible first-answer mass 1-theta+O(1/C); all remaining leaves have depth at least r. An upper bound bounded independently of D forces these two depths bounded, since both weights are positive.

The same source section 5 gives a constructive sufficient inequality for fixed l,r>=2:

S >= T(2^(-l)+2^(-r))+(l-2).              (U)

The two short routes can be assigned to origin-failure and typical true input, respectively. For fixed l,r and S/T in (0,1/2), the source's central-block placement and exponential exceptions give mean <= (1-theta)l+theta r+o(1). The capacity margin (U), not merely its limiting form, is used.

Let delta=3/8, and for integer D increasing define h=floor(sqrt(T)), S_+=3T/8+h, S_-=3T/8-h, K_±=T-S_±, C_±=5^(K_±-1/2). All are valid for sufficiently large D: K>q(D-1)=T/2-D+2 and K<=q(D)=T-D+1, so the chosen D is indeed minimal. The choice of C gives exactly that integer K and avoids equality 3^a5^b=C (since squaring would force an odd exponent of 5). The common ratio S/T tends to 3/8, but h/D->infinity.

For the plus sequence, (2,3) satisfies (U). All bounded pairs with sum >3/8 are eventually excluded by (N). Neither length can be 1; if l=2 then r>=3, and if l>=3 the cost is at least 3. Hence (2,3) is the minimizing pair, and

lim A_0(C_+)=2+theta=595/288.

For the minus sequence the equal pair (2,3) is excluded by (N) once h>6D+8. Any bounded pair with sum>=3/8 is excluded. The pair (2,4) satisfies (U) with margin T/16-h; if l=2 then r>=4, otherwise cost>=3. Therefore

lim A_0(C_-)=2+2theta=614/288.

Difference=19/288. Both sequences also have K/B->5/4. Thus the limiting position alone is not sufficient: a critical subleading slack selects two distinct attainable asymptotic optimum means, not just two feasible finite-tree upper bounds.

More generally for any fixed delta in (0,1/2) equal to a sum of two negative integer powers of 2, let S=floor(delta T) +/- floor(sqrt(T)) and use C as above. In the stated capacity/construction model the two limits are respectively F_delta(1-theta,theta) and F_delta^<(1-theta,theta): bounded optimal pairs follow by the same two inequalities, and every fixed pair in the appropriate set satisfies the sufficiency inequality for large D. Whenever the two minima differ, this gives an explicit two-subsequence counterexample. The full critical window |S-delta T|=O(D) is not solved by these bounds.

## 2. Two extra questions: separate the critical tail coefficient, without hiding arithmetic phases

Keep rho=(1+lambda theta)/(1+lambda), NOT theta in the subtracted baseline. Use P, X,Y,I,M,m from tails.md section 1: P is the set of powers x=3^r,y=5^s with xy<=C<3xy, X and Y are the two mixed-prior true-tail masses, I their intersection, M=X+Y-I, m=min(X,Y). For the relevant optimizing rectangles X,Y asymp 1/C, I=O(1/C^2), as in tails.md (4). The source's forced first two questions and residual full table of n=K-1 items apply. Its section 5 establishes distinct short leaves for the two typical tails when one has length <h0=ceil(log2(2/delta))=3; if both lengths >=3 the lower cost is 3(X+Y)-o(1/C).

Apply the explicit (N) argument with n=K-1. In the plus case bounded distinct leaf pairs must have sum<=3/8; in the minus case equality is excluded, since h>6D+9. The weighted minimizations for arbitrary positive u,v are

F_3/8(u,v)=2(u+v)+min(u,v),
F_3/8^<(u,v)=2(u+v)+2min(u,v).

Proof: length 1 is impossible. If one length is 2, the other must be >=3 (strict: >=4); otherwise both >=3. The (3,3) cost is at least the displayed minima. Assign the shorter length to the larger weight.

To achieve the plus critical pair at the finite C, the section 5 construction chooses a block length w satisfying

n-B+T/8 < w < min(n/2,B-T/4).

Here n=5T/8-h-1. The lower endpoint is T/4-h-1 and the upper T/4 for all large D. Choose an integer near T/4-h/2. There is diverging slack on both sides, and the placement inside either half of the original table has linear-in-T clearance, since n/2-w ~ T/16. The complementary block in the other half has enough capacity with the same positive slack. The two typical tails obey the source's short-route and exponentially small exception bounds; their exception cost is o(1/C). This specifically removes the assumption of a fixed positive gap from the critical dyadic sum, while preserving the source's required interior positioning. For the minus pair (2,4), use the same construction with lower endpoint n-B+T/16=3T/16+h-1 and upper T/4; gap T/16-h+1 tends to infinity, and choose w in its middle. Both placements have linear clearance. These calculations are symmetric in the two tails by choosing the first block in the corresponding half, not by equating the 3/5 local probabilities.

Consequently, subject to the earlier author-side capacity and tail classification hypotheses, the sharpened two sequence conclusions are

A_2(C_+)-1-rho = min_P(2M+m)+o(1/C_+),
A_2(C_-)-1-rho = min_P(2M+2m)+o(1/C_-).

Here P,M,m and rho are evaluated separately at the indicated C. Replacing X+Y by M changes the objective only by O(1/C^2) for relevant rectangles. These are arithmetic-phase-dependent first-order formulas, not a claim of two distinct numeric limits of C(A_2-1-rho). Comparing those numeric limits would additionally require controlling the phases of the powers of 3 and 5 along the selected odds sequences. The fixed-odds-first order is unchanged.

## 3. Executed checks and no-repeat frontier

Executed in V8 JS, integer dyadic capacities and integer weight numerators. For D=8..20 and both signs (26 cases), each K obeyed the exact minimal D inequalities. Ideal dyadic minimizers were (2,3) on all plus cases, (2,4) on minus for D>=9, and (2,5) at D=8 where the slack was not yet small enough. The explicit negative-side exclusion h>6D+8 starts at D=15 among these samples. At D=15: T=16384, h=128, K_-=10368, K_+=10112, S_-=6016, S_+=6272. At D=20: T=524288, h=724, K_-=328404, K_+=326956, S_-=195884, S_+=197332. Checked the two weighted pair formulae for u,v=1..100 and each sign, enumerating l,r=1..12; 20,000 weight/sign comparisons, zero discrepancies. Exact analytic proof above does not depend on finite enumeration. Reproduce the checks:

```js
for(let D=8;D<=20;D++){
 const T=2**(D-1), B=T/2, h=Math.floor(Math.sqrt(T));
 for(const sign of [-1,1]){
  const S=3*T/8+sign*h, K=T-S;
  if(!(K>B-D+2&&K<=T-D+1)) throw Error("D");
  const p=[];
  for(let l=1;l<=D;l++) for(let r=l;r<=D;r++)
   if(T/2**l+T/2**r<=S) p.push([l,r,269*l+19*r]);
  p.sort((a,b)=>a[2]-b[2]);
  // p[0] gives the ideal capacity minimum, not the actual tree optimum.
  // Compare h with 6*D+8 for exclusion; source construction adds l-2.
 }
}
for(let u=1;u<=100;u++)for(let v=1;v<=100;v++)for(const sign of [-1,1]){
 let best=Infinity;
 for(let l=1;l<=12;l++)for(let r=1;r<=12;r++){
  const sum=2**(-l)+2**(-r);
  if(sign===1?sum<=3/8:sum<3/8)best=Math.min(best,l*u+r*v);
 }
 const expected=2*(u+v)+(sign===1?1:2)*Math.min(u,v);
 if(best!==expected)throw Error("weighted pair");
}
```

Completed/no-repeat: the critical ratio alone is disproved as a determinant for A_0 within the pinned author-side model, with explicit subsequences and exact limits; matched first-order A_2 formulas on the same sequences. Do not repeat the noncritical F_delta argument, old complete-list rank/select, or earlier finite tree checks to claim new work. Next unresolved scientific decision: determine exact achievable boundary for bounded slack S-3T/8 in the interval not resolved by (N),(U), especially whether the two-leaf necessary bound can be sharpened to O(1) for arbitrary joint QR offsets; separate the A_2 arithmetic phases if numeric accumulation sets are sought. An independent reviewer should first verify the earlier capacity and short-leaf classification premises, then the finite-slack use of the construction. No S1/S2/S3 or paid factorization speedup follows; query count is not bit complexity.
