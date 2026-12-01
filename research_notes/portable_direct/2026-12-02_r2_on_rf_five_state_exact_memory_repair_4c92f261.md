# Five-state residual fidelity: exact memory/repair tradeoff for all horizons

Author: ChatGPT informed independent portable research, worker 6aca191dbd7c8191a2ba3714fcc5be7d, platform run 4c92f261-ab24-8324-b6b3-229b5243f588. Native SID and Activity association not confirmed. Author proof and exact author recalculation; NOT_REVIEWED. No Task/CLAIM/Result or physical/native attribution asserted.

Mother: OBJ-RESIDUAL-FAITHFUL-DISCRETE-RELATIONS. Exact reference publication TP2-ACD65BE361CA5F7874E6, task RTASK-RF-FINITE-BUDGET-STABILITY-20260927. Frozen taskbook https://github.com/awdawmip/enterprise-math/blob/7a19cc17df741f4f41277b9b60484009dccc4dd3/research_tasks/RTASK-RF-FINITE-BUDGET-STABILITY-20260927.md (blob caf6b378251217716fe9e4c7c6f9f99665bec7de). Source inputs at 71c2ed5444fab5388f9e2c8dc1414cb55f46f400: definitions/RESIDUAL_FAITHFUL_DISCRETE_RELATIONAL_SYSTEM.json; enterprise_toolbox_registry.json; research_notes/BRC_TRANSPORT_RESIDUAL_EXTRACTED_RESULT_20260919.md. Current P000 global V4 and Source V5 and ACTIVE worldview retained. The model is the explicitly frozen five-state rational probability model, not a native physical experiment. Reuse positive mass serial/alternative composition semantics of T0 BRC; retain hidden-state/observer association because the extracted state-independent affine moment tool does not cover this conditional action model. JS is an exact evaluation of the task's rational branch weights, not execution of a native BRC physical backend.

Control observation r2-4c92f261-owner-1 SUCCEEDED, observed 2026-12-01T16:08:48.864234Z, READY/NEEDS_DISPATCH, claim_id=null, owner taskbook/unassigned, publication unchanged. No Result directory found at the queried exact task path (404, not a proof of no historical work). Reserve 2001f63de9eb541ece147f5b53d1cb37d70a128e and start c851459791fa2dd2bc85c743cb9526f7d223486f both full immutable byte readback matched. Independent portable route, no shared task-state mutation.

## 1. Exact reduction and theorem

Write g=1-epsilon, h=1-q, 0<h<g<1; 0<=eta<=1/2. H ordinary action a=b survives with g, otherwise with h, then hidden bit flips with eta conditional on survival. Repair H_b -> C_b uses one repair unit and one tick; C_b -> H_b uses a second tick, exposes b at C, and is deterministic. Initially uniform C0,C1, observation b. T is integer total ticks, B nonnegative integer repair budget. Policies deterministic, current observation/time/budget available to both, m extra bits. Terminal C states are safe too.

Let a=(g+h)/2, b=(g-h)/2 (here b denotes a scalar, not hidden bit), c=1-2 eta. For unnormalized posterior H masses x,y define s=x+y, d=|x-y|. Choosing the majority hidden bit maps
(s,d) -> (a s+b d, c(b s+a d)).
Minority maps (s,d) -> (a s-b d, c|a d-b s|).
The first image dominates the second componentwise, including d=0. Both majority coordinates are increasing in s,d. Set M=[[a,b],[c b,c a]]. Define U_n=(M^n (1,0)^T)_1 and S_n=(M^n (1,1)^T)_1. U_0=S_0=1. These are exact survival from a uniform and a pure initial posterior respectively under a constant majority action. Because eta<=1/2, once a bit is majority, choosing it preserves its orientation, including ties.

Theorem. For T>=1 let k=max(0,T-1-2B), L=floor(k/(B+1)), r=k mod (B+1). The exact optimum in the zero-bit class and the exact optimum in the one-bit class are
V0(T,B)=U_k,
V1(T,B)=S_L^(B+1-r) S_(L+1)^r.
The one-bit optimum equals the unrestricted observation-history optimum, hence equals Vm for all integer m>=1. For T=0 both are 1. For every k>=1, V1>V0. No advantage if k=0. This is a result for the declared observer/resource model, not a claim about external physical lifetime.

Proof, zero memory. At C no action choice is available; without memory the exposed bit cannot affect future H actions. Because deterministic H decisions depend only on t and remaining budget, every surviving path follows the same repair/ordinary calendar, including possible terminal half repair. The budget and clock cannot covertly encode the C clue here. Any repair pauses the hidden bit without changing its marginal; after it, the C observation is discarded. For any fixed calendar, backwards induction using componentwise dominance and monotone majority update proves that majority actions are optimal. The smallest possible number of ordinary ticks is k, since the initial C step costs one tick, at most B repairs can supply at most 2B safe ticks. That minimum is attainable (if k=0, alternate safe R,C ticks and end in either phase; no need to spend unused repairs). Additional ordinary ticks cannot raise survival, since g<1. This proves V0 and also constructs an attaining policy with the same fixed ordinary action throughout.

Proof, unrestricted history upper bound. Given the history at H, the unnormalized posterior is sufficient for future survival. Let F_t(s,d;B) be optimum future safe mass in t ticks under full observation history. F_0=s. Symmetry in hidden-bit labels, positive homogeneity, and monotonicity in (s,d) hold by induction. Ordinary majority dominates minority, and majority preserves componentwise order. Repair for t=1 returns s; for t>=2 the next observed C bit splits masses x,y, and after its forced step the sum of optimal continuations is (x+y)F_(t-2)(1,1;B-1), independent of d. Max of these monotone homogeneous terms is monotone homogeneous; the two-dimensional cone 0<=d<=s is closed under ordinary transitions. Thus majority is optimal even when repair is optional; the repair decision and segment length depend only on normalized posterior and t,B. Starting from a revealed bit, any fixed segment of n ordinary ticks has survival S_n, and repair reveals the current bit again. The optimum can therefore be represented by a deterministic schedule of segment lengths (the same maximizing choices for both symmetric pure beliefs). A terminal repair does not reveal a bit that will be used. In the k>0 regime every feasible schedule has f full repairs, at most one terminal half repair, f<=B, and n ordinary ticks >=k. Dropping n-k ordinary ticks from its segment lengths weakly increases the product of S values, and padding with B-f zero-length segments yields a feasible schedule with B full repairs and exactly k ordinary ticks. For k=0 the safe schedule attains 1. The same reset calendar and latest revealed bit realize all these schedules with just one bit; no posterior arithmetic or hidden-state access is needed at runtime.

Proof, balance. For pure initial posterior u_0=d/s=1, u_(n+1)=c(b+a u_n)/(a+b u_n). This increasing map sends 1 to c<=1; hence u_n is nonincreasing and S_(n+1)/S_n=a+b u_n is nonincreasing. Thus if segment lengths differ by at least two, moving one ordinary tick from a longer to a shorter segment weakly increases the product. Iteration gives the balanced lengths L,L+1. When 0<eta<1/2 the decrease is strict (a²-b²=gh>0); endpoints eta=0 or 1/2 need only weak log-concavity. Strict memory advantage for k>=1 follows from choosing one nonempty segment and B empty ones: S_k-U_k=(M^k (0,1)^T)_1>0 because b>0,a>0; balance cannot reduce this feasible product. This completes the theorem.

## 2. Frozen numerical example and exact mass certificate

epsilon=1/16,q=1/2,eta=1/8,T=5,B=1. g=15/16,h=1/2,a=23/32,b=7/32,c=3/4; k=2,L=1,r=0. V0=2263/4096; V1=225/256; gap=1337/4096. Both policies: initial C tick, ordinary tick, repair tick, C tick, ordinary tick. The zero-bit policy always plays 0; one-bit stores C clue and plays it. Branch probabilities for correct action: same=105/128, flip=15/128, F=8/128. Wrong: same=56/128, flip=8/128, F=64/128. Repair and C step carry full mass. F absorbs.

Mass table (all entries exact; omitted zero; H0:1 is hidden 0, controller bit 1; m=0 no stored bit):
- m0 t0 C0=C1=1/2; t1 H0=H1=1/2; t2 H0=113/256,H1=71/256,F=9/32; t3 C0=113/256,C1=71/256,F=9/32; t4 H0=113/256,H1=71/256,F=9/32; t5 H0=12433/32768,H1=5671/32768,F=1833/4096.
- m1 t0 C0=C1=1/2; t1 H0:0=H1:1=1/2; t2 H0:0=H1:1=105/256,H1:0=H0:1=15/256,F=1/16; t3 same masses in C; t4 H0:0=H1:1=15/32,F=1/16; t5 H0:0=H1:1=1575/4096,H1:0=H0:1=225/4096,F=31/256.
These masses sum to 1 at each step; multiplication and summation with the preceding explicit branch probabilities are a complete compact branch certificate. Each H action consumes one real tick, R costs one unit and tick, the C return one tick. No free repair.

Actual author checks: all 6^4=1296 zero-memory deterministic H policy tables on t=1,2,3,4 and budget 0,1 were enumerated (two choices with budget0, three with budget1; unreachable cells included). 456 tables attain maximum 2263/4096. Separate exact full-history Bellman returns 225/256 from either pure initial C clue and separate no-memory Bellman agrees. General formula checked for 4 parameter cases (including both eta endpoints), all H horizons 0..9 and B 0..4: 200 exact pairs, zero discrepancies. These computations are author verification, not independent review. Proof, not finite tests, supports all T,B and parameter quantifiers.

## 3. Long horizon and resource tradeoff

Fixed epsilon,q,eta with eta>0. Let lambda_+ be the larger eigenvalue of M, lambda_- the other:
lambda_±=(a(1+c) ± sqrt(a²(1-c)²+4 c b²))/2.
For 0<c<1, positive M has distinct positive eigenvalues, lambda_+<g (strict row-sum bound using positivity and second row c*g<g), lambda_+>a. At c=0, lambda_+=a,lambda_-=0 and explicit U_n=a^n, S_n=g a^(n-1) for n>=1. In all eta>0 cases, U_n ~ A_u lambda_+^n, S_n ~ A_s lambda_+^n where A_u=(a-lambda_-)/(lambda_+-lambda_-)>0, A_s=(g-lambda_-)/(lambda_+-lambda_-)>A_u. This follows from the two-eigenvalue recurrence and initial values. For fixed B as T->infty, k=T-1-2B and both optimal survivals are Theta(lambda_+^k), ratio tends to A_s^(B+1)/A_u. This gives matching exponential-order upper/lower bounds and the exact asymptotic ratio (not a permanent stable state).

When T=3B+2, k=B+1, every segment has exactly one ordinary tick. V1=g^(B+1), V0=U_(B+1). For fixed eta>0 their ratio grows as (g/lambda_+)^(B+1)/A_u, strictly exponentially; both decay at fixed epsilon>0. At eta=0 (no flips) U_n=(g^n+h^n)/2 and S_n=g^n, so ratio stays bounded by 2 even when B grows, a useful boundary.

Preparation-dependent epsilon with fixed q,eta>0: after any ordinary survival the probability of either hidden value is <=1-eta, even if the previous bit was perfectly known. In m0 this bound persists through repair since C is discarded. Consequently every ordinary tick after the first has conditional survival <=(1-eta)g+eta h=1-(1-eta)epsilon-eta q<=1-eta q. Thus for k>=1, V0<= (1-eta q)^(k-1), uniformly even as epsilon tends to zero. In m1 at most B+1 segment-first ordinary ticks escape this bound, giving V1<=(1-eta q)^max(0,k-(B+1)). Also all ordinary ticks have survival <=g, so V1<=g^k. In the balanced T=3B+2 family V1=g^k exactly: if epsilon_k ~ C/k then survival tends to exp(-C), whereas V0->0. If k epsilon_k->0 then V1->1; if k epsilon_k->infty then V1->0. Here B grows as k-1 and observation/repair costs are paid; fixed B and eta,q>0 cannot produce a uniform positive survival as T->infty by improving epsilon alone. Physical preparation cost as a function of epsilon is not supplied; no claim of equal physical resources or inexpensive preparation.

Controller cost: m0 extra memory=0; m1 exactly one clue bit overwritten at each C. Both have clock ceil(log2(T+1)) bits and budget counter ceil(log2(B+1)) bits, both model ticks T and <=B actual repair operations, and identical uniform initial preparation. Balanced calendar can be stored as a length T schedule or computed from integer division of k by B+1 and counters; disclose this policy-description/control arithmetic overhead instead of treating it as free if comparing full implementation costs. No private controller randomness. Input rational representation costs their integer bit lengths. Exact masses have denominator dividing 2D^T for a common branch denominator D, so arithmetic bit length O(T log D+1). The upper bound on history is mathematical; the exhaustive check is not proposed as the runtime controller. Initial preparation precision and full implementation cost comparison remain open.

## 4. Reproduction (standard JS BigInt; no IO)

The following combines the exact enumeration and the formula-vs-Bellman author checks. The code is the arithmetic kernel used above; output verified: 1296 tables, 456 maxima, fractions 2263/4096 and 225/256; 200 formula comparisons for each memory class across the 4 parameter settings. It uses the frozen probability packet, explicitly retains failure mass in the finite enumeration, and no floating-point decision.

```js
const D=128n, den=2n*D**5n;
let best=0n,bestCount=0,count=0;
for(let mask=0;mask<1296;mask++){
 let c=mask,policy=[];
 for(let t=1;t<=4;t++){policy[t]=[c%2,Math.floor(c%6/2)];c=Math.floor(c/6)}
 let v={"C0:1":1n,"C1:1":1n};
 for(let t=0;t<5;t++){
  let z={};let add=(key,x)=>z[key]=(z[key]||0n)+x;
  for(const [key,x] of Object.entries(v)){
   if(key==="F"){add(key,D*x);continue}
   let [state,bb]=key.split(":"),b=+state[1],B=+bb;
   if(state[0]==="C"){add("H"+b+":"+B,x*D);continue}
   let a=policy[t][B];
   if(a===2){add("C"+b+":0",x*D);continue}
   let good=a===b;
   add("H"+b+":"+B,x*(good?105n:56n));
   add("H"+(1-b)+":"+B,x*(good?15n:8n));
   add("F",x*(good?8n:64n));
  }
  v=z;
 }
 let total=den-(v.F||0n);
 if(total>best){best=total;bestCount=1}else if(total===best)bestCount++;
 count++;
}
if(count!==1296||bestCount!==456||best*4096n!==2263n*den)throw Error("enum");
function run(g,h,e,f,Tmax){
 const D=f*g[1]*h[1], G=g[0]*h[1], H=h[0]*g[1],
 p=G*(f-e),q=G*e,r=H*(f-e),s=H*e;
 const pow=n=>D**BigInt(n),memo=new Map();
 function V(x,y,t,B,mem){
  if(t===0)return x+y;
  const key=[x,y,t,B,mem].join(",");
  if(memo.has(key))return memo.get(key);
  let z=V(p*x+s*y,q*x+r*y,t-1,B,mem),
      w=V(r*x+q*y,s*x+p*y,t-1,B,mem);
  if(w>z)z=w;
  if(B){
   w=t===1?(x+y)*D:mem?
    (V(x,0n,t-2,B-1,mem)+V(0n,y,t-2,B-1,mem))*D*D:
    V(x,y,t-2,B-1,mem)*D*D;
   if(w>z)z=w;
  }
  memo.set(key,z);return z;
 }
 function M(x,y,k){for(let i=0;i<k;i++)[x,y]=[p*x+s*y,q*x+r*y];return x+y}
 let cases=0;
 for(let t=0;t<=Tmax;t++)for(let B=0;B<=4;B++){
  const k=Math.max(0,t-2*B),l=Math.floor(k/(B+1)),j=k%(B+1);
  const z=M(1n,1n,k)*pow(t-k),
  w=M(1n,0n,l)**BigInt(B+1-j)*M(1n,0n,l+1)**BigInt(j)*pow(t-k);
  if(z!==V(1n,1n,t,B,false)||w!==V(1n,0n,t,B,true))throw Error("mismatch");
  cases++;
 }
 return {cases,memo:memo.size};
}
const rows=[
 [[15n,16n],[1n,2n],1n,8n],
 [[3n,4n],[1n,4n],1n,3n],
 [[7n,8n],[2n,3n],0n,1n],
 [[9n,10n],[1n,3n],1n,2n]
].map(z=>run(...z,9));
// rows: 50 cases each; memo sizes 15789,15789,1678,1318.
```

## Frontier

Declared finite model's optimal memory/repair survival solved analytically, including fixed-budget, growing-budget and epsilon-varying regimes. Do not repeat finite enum or re-prove formula unless checking a new hypothesis. Independent mathematical review and native Activity association remain pending. Next actual science: introduce an explicitly priced preparation schedule epsilon(R) and nonidentical repair/observation costs, then derive a sharp Pareto resource bound; separately ask whether a typed native BRC observable admits this finite-state model without erasing joint branch provenance. The mother residual-fidelity problem remains OPEN; no physical application, Task closure or mathematical admission claimed.
