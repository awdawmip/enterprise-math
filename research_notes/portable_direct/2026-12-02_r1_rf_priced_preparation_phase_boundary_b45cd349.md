# Residual fidelity: priced preparation and repair-latency phase boundary

Author: EM-DIRECT-0C386E / TASK_RESEARCH / PORTABLE, own Activity RA-B82240E8488EF5A1DA5186C4. Independent follow-up to the prior author, not independent review. Status AUTHOR_PROVED, exact model-local author calculations; NOT_REVIEWED. Mother OBJ-RESIDUAL-FAITHFUL-DISCRETE-RELATIONS remains OPEN. No Task/CLAIM/Result.

## Frozen inputs and scope

- Task publication TP2-ACD65BE361CA5F7874E6, taskbook 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RTASK-RF-FINITE-BUDGET-STABILITY-20260927.md, blob caf6b378251217716fe9e4c7c6f9f99665bec7de.
- Prior author proof and frontier 909abbf561098c2900d1560200542a1fba4ebafe:research_notes/portable_direct/2026-12-02_r2_on_rf_five_state_exact_memory_repair_4c92f261.md, blob 742eadc647432fd98e35e843cd21f624b5bc97b4. Reuse its exact majority/Bellman and balanced segment results. This note extends the preparation/repair resource law and does not overwrite prior proof.
- Frozen 71c2ed5444fab5388f9e2c8dc1414cb55f46f400: definitions/RESIDUAL_FAITHFUL_DISCRETE_RELATIONAL_SYSTEM.json, definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json, p000_reality_foundation.json, research_notes/BRC_TRANSPORT_RESIDUAL_EXTRACTED_RESULT_20260919.md. Positive branch masses multiply serially and sum over distinct alternatives; hidden state and action/weight association retained. The affine state-independent moment quotient does not cover this conditional action model. P000 and ACTIVE worldview remain unchanged. This is the task-local finite probability model, not a native physical computation.
- Current portable protocol, equal share planner and normative context read. Reserve 03846ae3d8db1e1a36a86a047918ac913156d590 and start 96316d934457cda33a5f3b0bede56856ac66a549 each immutable full-byte readback verified. Own recovery r1-b45cd349-own-recovery (original read initially unknown, result/reconcile not found, same-ID metadata read subsequently succeeded) returned no runs/uploads, all six original requests SUCCEEDED, no more pages. Owner inventory r1-b45cd349-owner-inventory SUCCEEDED, INV-dafccac562a92747526907009d8c0eb6 as of 2026-12-02T08:05:39.884939Z, 552 total, LEASED filter empty. No protected execution or formal mutation.

## 1. General latency extension (separate declared model)

Use frozen C/H/F model with ordinary action correct survival g=1-epsilon, wrong survival h=1-q, hidden bit flips with eta after survival, 0<epsilon<q<1, 0<=eta<=1/2. Retain initial deterministic C->H tick, uniform initial hidden bit, and observation/clock/budget semantics. Generalize only a repair cycle: r_R>=1 deterministic safe ticks to repair, r_C>=1 deterministic safe ticks for observation/return, r=r_R+r_C. No ordinary action or optional decision within cycle, hidden bit unchanged, one repair unit consumed on entry. Latest clue can be stored at C but zero-bit controller cannot carry it to H. Terminal safe partial cycles count actual ticks. Original model is r_R=r_C=1. No preparation cost is hidden in these safe ticks. This is a parameterized extension, not a replacement of frozen inputs.

Let T>=1 total ticks, B>=0 integral repair cap, k=max(0,T-1-rB), n=B+1, L=floor(k/n), j=k mod n. Let S_i and U_i be survival from pure and uniform H beliefs under a fixed majority action, with S_0=U_0=1. Let a=(g+h)/2,b=(g-h)/2,c=1-2eta. Their exact recurrence is the prior M=[[a,b],[cb,ca]] acting on (safe mass, absolute signed bias). Then

V0(T,B,r)=U_k; V1(T,B,r)=S_L^(n-j) S_(L+1)^j.

V1 equals unrestricted deterministic history optimum. Proof: prior majority componentwise domination, monotonicity, homogeneity, and reset-to-pure argument are unchanged by replacing a two-tick safe pause with r ticks. A complete reset consumes r ticks; an unfinished terminal reset consumes fewer, never reveals information used by a future ordinary action. In every calendar the ordinary count is at least k. If k>0, take any calendar with f full resets and possibly one unfinished reset; its survival product over f+1 segments increases weakly by removing ordinary ticks down to k and inserting B-f empty segments, giving B full resets and exactly k ordinary ticks. A terminal unfinished reset can be discarded in this construction (all B full resets are paid). If k=0, a safe prefix of a reset calendar attains one. For zero memory, no reset changes the hidden marginal and the deterministic H action calendar cannot carry C clues; majority optimality and minimizing count give U_k. For full history, reset branches are pure and symmetric, optimal segment lengths may be chosen independent of clue, so one overwritten bit suffices. S_(i+1)/S_i is nonincreasing because normalized bias u evolves by the increasing map c(b+a u)/(a+b u), from u_0=1. Pairwise balancing proves the product formula. For T=0 both classes equal one. This argument is within declared observer/time/cost semantics, not all possible delayed observation protocols.

## 2. Sharp nonvanishing phase criterion

Fix 0<q<1, 0<eta<=1/2 and r; permit epsilon to vary in (0,q) with preparation. Define D=max(0,k-n)=max(0,T-2-(r+1)B). At most n ordinary ticks are first in their segments; after any surviving ordinary tick each hidden value has probability at least eta, even conditional on the full previous history. Thus a subsequent ordinary action without refreshed clue survives with conditional probability at most (1-eta)g+eta h <= A:=1-eta q<1. Every ordinary tick survives at most g. Consequently V1<=min(g^k,A^D); V0<=min(g^k,A^max(0,k-1)). These bounds include every calendar via the exact optimum formula. They establish necessity of bounded k epsilon and bounded D for survival bounded away from zero along k->infinity. Conversely if D is bounded, eventually k<=2n. There the balanced lengths are zero/one (D=0) or one/two (D>0), hence the following *exact* formula:

V1 = g^(k-D) [(1-eta)g+eta h]^D.

This proves sufficiency for liminf V1>0 whenever k epsilon=O(1) and D=O(1), using g^k bounded away from zero and the second factor bounded below by a positive constant. More precisely along k->infinity, k epsilon->C>=0, D->d in nonnegative integers,

V1 -> exp(-C) A^d; V0 -> 0.

High-fidelity limit V1->1 holds iff k epsilon->0 and D=0 eventually, since A<1. A fixed B cannot maintain positive survival for unbounded T by precision alone. The obstruction is a counted number of unrefreshed ordinary ticks, not an assumption that any finite residual is unstable.

## 3. Exact feasibility and minimum repairs for a target probability

Fix target p in (0,1) and preparation family epsilon(P)=alpha/P^beta, P positive integer, alpha rational in (0,q), beta positive integer. P is a priced precision resource index; the cost law is a declared auxiliary model, not a physical calibration. Finite preparations have epsilon>0, and V1 and V0 are strictly decreasing in epsilon for k>=1: for any finite fixed ordinary majority segment, survival is a sum of positive path products; g occurs on a path of positive weight from pure or uniform initialization. The product and uniform sequence are therefore strictly increasing in g with h,eta fixed. The endpoint epsilon=0 is a supremum, not an attainable finite preparation (unless k=0).

Let Dmax=max{d integer >=0:A^d>p}. This is finite; strict inequality matters at exact powers of A. For any feasible one-bit policy, D<=Dmax by V1<=A^D, and if D>0 and equality A^D=p, the finite-precision formula/bound is strict because every counted unrefreshed tick has survival <= A-(1-eta)epsilon. For k=0 feasibility is automatic. Define b1=max(0,ceil((T-2-Dmax)/(r+1))). If b1+1>=Dmax, then b1 is the exact minimum repair cap permitting target p with *some finite preparation*. Necessity follows from D bound, sufficiency from k<=2(b1+1) and endpoint A^D>p in the exact formula. In particular the condition holds for all sufficiently large T.

For zero memory define K0=max{k integer >=0:U_k(epsilon=0)>p}. This finite number exists by A^(k-1) bound (U0=1); U_k(0) is strictly decreasing in k because h<1, q>0, and eta>0 ensure positive wrong-bit mass before each ordinary action. By the same continuity/strict monotonicity, the exact minimum repair cap is b0=max(0,ceil((T-1-K0)/r)). Thus asymptotically b0-b1=T/(r(r+1))+O(1). This is a repair-count saving at the specified target with finite preparation allowed to vary, not yet equal *total* costs.

For a fixed B with D fixed and k->infinity, D<=Dmax, the least P reaching target satisfies

P_min ~ [alpha*k / log(A^D/p)]^(1/beta).

Proof: let X=log(A^D/p)>0. Evaluate exact product at P comparable to (alpha*k/X)^(1/beta). Then k epsilon tends to X times the inverse beta-power of the comparison factor, epsilon->0, and V1 tends to exp(-k epsilon limit) A^D. Values at any fixed factors 1-delta and 1+delta bracket p for all large k; strict monotonicity and integer rounding give the asymptotic. This pays the preparation scale and explains why minimizing repairs and minimizing precision are distinct. If B/T->b with 1/(r+1)<b<1/r then D=0 eventually and k/T->1-rb, yielding the same asymptotic with A^D=1. No physical preparation-cost law asserted.

## 4. Exact branch-mass calculations

Frozen q=1/2,eta=1/8, alpha=1/16, beta=1, r=2, p=1/2. All calculations below use integer numerators of the declared positive rational branches with common denominator D0=128P, preserving hidden-bit labels. The Bellman recursion below independently compares each action and paid repair, including terminal partial repair; failure absorbs and is omitted only from safe mass because future safe mass from F is zero. No native BRC trajectory or classical/native comparison is claimed.

For one-bit Dmax=10 since 2*15^10>16^10 and 2*15^11<16^11. For zero memory K0=3, checked by exact U3,U4 at epsilon=0. Table and exact boundary checks follow (P=null means impossible for every finite P, not a search timeout). The code checked 324 horizon/repair/latency/precision combinations in both memory classes against independent action Bellman (648 equality assertions, plus exact price and boundary assertions).

```json
{
  "cases": 324,
  "assertions": 670,
  "rows": [
    {
      "T": 100,
      "B": 29,
      "k": 41,
      "D": 11,
      "P": null
    },
    {
      "T": 100,
      "B": 30,
      "k": 39,
      "D": 8,
      "P": 14
    },
    {
      "T": 100,
      "B": 31,
      "k": 37,
      "D": 5,
      "P": 7
    },
    {
      "T": 100,
      "B": 33,
      "k": 33,
      "D": 0,
      "P": 4
    },
    {
      "T": 100,
      "B": 49,
      "k": 1,
      "D": 0,
      "P": 1
    },
    {
      "T": 1000,
      "B": 329,
      "k": 341,
      "D": 11,
      "P": null
    },
    {
      "T": 1000,
      "B": 330,
      "k": 339,
      "D": 8,
      "P": 120
    },
    {
      "T": 1000,
      "B": 331,
      "k": 337,
      "D": 5,
      "P": 57
    },
    {
      "T": 1000,
      "B": 333,
      "k": 333,
      "D": 0,
      "P": 31
    },
    {
      "T": 1000,
      "B": 499,
      "k": 1,
      "D": 0,
      "P": 1
    }
  ],
  "zeroRows": [
    {
      "T": 100,
      "B": 48,
      "k": 3,
      "P": 5,
      "previous": null
    },
    {
      "T": 1000,
      "B": 498,
      "k": 3,
      "P": 5,
      "previous": null
    }
  ],
  "U3": [
    "2174976",
    "4194304"
  ],
  "U4": [
    "242712576",
    "536870912"
  ]
}
```

Reproduction code (standard ECMAScript BigInt, no IO):
```js
// Exact task-local positive rational branch masses, not a native physical BRC execution.
function check(){
const pow=(x,n)=>x**BigInt(n);
function model(P,zero=false){
  const den=16n*BigInt(P),g=den-(zero?0n:1n),h=den/2n,D=8n*den;
  function step(x,y,a){return a===0?[7n*g*x+h*y,g*x+7n*h*y]:[7n*h*x+g*y,h*x+7n*g*y]}
  function series(x,y,k){let z=[x+y];for(let i=1;i<=k;i++){[x,y]=step(x,y,0);z.push(x+y)}return z}
  return {D,step,series};
}
let assertions=0,cases=0;function eq(x,y){assertions++;if(x!==y)throw Error(String(x)+" != "+String(y))}
for(const P of [1,2,5])for(const r of [2,3,5]){
 const {D,step,series}=model(P);const memo=new Map();
 function V(x,y,t,B,mem){
   if(t===0)return x+y;
   const key=[x,y,t,B,mem].join(",");if(memo.has(key))return memo.get(key);
   let v=0n;for(let a=0;a<2;a++){const [xx,yy]=step(x,y,a);const z=V(xx,yy,t-1,B,mem);if(z>v)v=z}
   if(B>0){let z=t<r?(x+y)*pow(D,t):pow(D,r)*(mem?V(x,0n,t-r,B-1,mem)+V(0n,y,t-r,B-1,mem):V(x,y,t-r,B-1,mem));if(z>v)v=z}
   memo.set(key,v);return v;
 }
 for(let t=0;t<=8;t++)for(let B=0;B<=3;B++){
   let k=Math.max(0,t-r*B),n=B+1,l=Math.floor(k/n),j=k%n;
   let U=series(1n,1n,k),S=series(1n,0n,k);
   let z=U[k]*pow(D,t-k),w=pow(S[l],n-j)*pow(S[l+1]??1n,j)*pow(D,t-k);
   eq(z,V(1n,1n,t,B,false));eq(w,V(1n,0n,t,B,true));cases++;
 }
}
function value(T,B,r,P,zero=false,mem=true){
 let k=Math.max(0,T-1-r*B),n=B+1,deficit=Math.max(0,k-n);
 const {D,series}=model(P,zero);let l=Math.floor(k/n),j=k%n;
 if(!mem)return {k,n,deficit,num:series(1n,1n,k)[k],den:2n*pow(D,k)};
 let S=series(1n,0n,k);return {k,n,deficit,num:pow(S[l],n-j)*pow(S[l+1]??1n,j),den:pow(D,k)};
}
function minPrep(T,B,r,mem){
 const limit=value(T,B,r,1,true,mem);if(limit.k&&2n*limit.num<=limit.den)return null;
 let lo=1,hi=1;const pass=p=>{let z=value(T,B,r,p,false,mem);return 2n*z.num>=z.den};
 while(!pass(hi))hi*=2;
 while(lo<hi){let m=Math.floor((lo+hi)/2);if(pass(m))hi=m;else lo=m+1}
 eq(pass(lo),true);if(lo>1)eq(pass(lo-1),false);return lo;
}
let rows=[];for(const T of [100,1000])for(const B of [Math.ceil((T-12)/3)-1,Math.ceil((T-12)/3),Math.ceil((T-12)/3)+1,Math.ceil((T-2)/3),Math.floor((T-1)/2)]){
 const z=value(T,B,2,1);rows.push({T,B,k:z.k,D:z.deficit,P:minPrep(T,B,2,true)})
}
eq(2n*15n**10n>16n**10n,true);eq(2n*15n**11n<16n**11n,true);
const z3=value(4,0,2,1,true,false),z4=value(5,0,2,1,true,false);
eq(2n*z3.num>z3.den,true);eq(2n*z4.num<z4.den,true);
const zeroRows=[100,1000].map(T=>{const B=Math.ceil((T-4)/2);return {T,B,k:value(T,B,2,1).k,P:minPrep(T,B,2,false),previous:minPrep(T,B-1,2,false)}});
return {cases,assertions,rows,zeroRows,U3:[String(z3.num),String(z3.den)],U4:[String(z4.num),String(z4.den)]};
}
return check();
```

## 5. Remaining question

Derive a minimal paid resource frontier with joint preparation price, separate repair and observation costs, and possibly noisy clues or a restricted controller. In particular the positive target phase boundary is solved for deterministic exact clue resets, not when the observation channel is itself noisy or has state-dependent timing. A native BRC correspondence would require preserving joint hidden/observable branch provenance and proving the model's transition semantics; no native residual/temperature claim. Original task frozen parameters remain unchanged, no review or formal completion asserted.
