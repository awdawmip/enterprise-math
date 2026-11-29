# T6: p17 vertical orders >=14 without maximal-prime or H0 equality restriction

2026-11-29, existing RESEARCH_DRIVER EM-DVR-DEBB5E, informed context. Author-side strengthening, not independent admission. Progress-Event-ID dvr-20261129-1102-t6-p17-unrestricted-high-order.

## Theorem

For positive exponent shapes with denominator d=e+1, each side mass <=2331, assume H1..H6 equal, where Hk=sum(1-1/d)^k. Cancel common denominations. Among the remaining once-17-divisible denominators write d=17a with 17 not dividing a and let Q=sum floor(a/17) over both sides, with multiplicity. Then Q<=13, without restricting any other denominator prime. In fact H1..H4 suffice for this conclusion, using the earlier 67-profile 17² cancellation certificate (which needs only H1..H3, by the integer-residual observation below).

Proof: inverse binomial transformation gives Delta S_k=Delta H0 an integer for all k=1..4; S_k=sum d^(-k). Hence scaling by 17^(2k) and reducing mod17 gives the three previously certified 17²-profile moments, since 17³ exceeds 2332. The complete 67-profile signature (sum m_j*j^(-k) mod17, k=1..3) is injective (existing proof 3af9771cfdacb44a3932a79bc54f1f790d812ea5:research_notes/driver/2026-11-23_t6_p17_q14_full_valuation_cancellation_synthesis.md). Cancel all 17² terms. Multiplying by 17^k now implies equal once-17 signature sigma=(sum a^(-k) mod17^k) for k=1..4. This argument works with every 17-free completion and does not assume its moments separately equal.

On each side q=sum floor(a/17)<=8 by mass. If q=8, each positive-order atom costs at least 289*q_atom+16; two would cost >=2344. The unique possible atom is a=137 (d=2329, cost2328), leaving only 3 mass, so no q0 atom. q>8 impossible. For Q>=14 the only unordered splits are (6,8),(7,7),(7,8),(8,8). The last is impossible on disjoint supports. For q=7, exact enumeration below gives 204322 distinct states and 204322 distinct FOUR-component signatures, with no matching q8 singleton. For q=6, target-complement join finds no four-component hit against q8 singleton among all 25406103 admissible states. Thus all splits excluded.

Domain: all cofactors a=1..137 with 17 not dividing a; no smoothness filtering whatsoever. Vertical DFS enumerates every sorted multiset uniquely, pruning by q and a lower bound 289*remaining q. q0 DFS enumerates every sorted multiset under the maximum residual budget. Joining by actual cost yields exactly the feasible side states; q6 complement-index lookup is exhaustive since any equality determines its q0 signature uniquely, and all entries sharing that signature are retained. The independent unbounded knapsack count in (q,mass) confirms q6/q7/q8 counts. All arithmetic is exact integer arithmetic. This extends the earlier 55347-state smooth q7 result and addresses the previously omitted q8 singleton; no repeat of the old 809566 affine systems.

## Executed Python calculation

```python
from collections import defaultdict,Counter
from bisect import bisect_right
P=17; B=2331; mods=[P**k for k in range(1,7)]
def sig(a): return tuple(pow(a,-k,m) for k,m in enumerate(mods,1))
def add(s,t):return tuple((a+b)%m for a,b,m in zip(s,t,mods))
def sub(s,t):return tuple((a-b)%m for a,b,m in zip(s,t,mods))
zero=(0,)*6
atoms=[(a//P,P*a-1,a,sig(a)) for a in range(18,138) if a%P]
def vert(q):
 def rec(i,left,cost,s,ids):
  if not left: yield cost,s,ids;return
  for j in range(i,len(atoms)):
   v,w,a,t=atoms[j]
   if v>left:break
   if cost+w+(left-v)*289>B:continue
   yield from rec(j,left-v,cost+w,add(s,t),ids+(a,))
 return list(rec(0,q,0,zero,()))
def q0(cap):
 out=[]
 def rec(j,cost,s,ids):
  out.append((cost,s,ids))
  for a in range(j,17):
   w=P*a-1
   if cost+w>cap:break
   rec(a,cost+w,add(s,sig(a)),ids+(a,))
 rec(1,0,zero,());return out
v7=vert(7);v6=vert(6);v8=vert(8); print('rosters',len(v6),len(v7),len(v8),v8,flush=True)
q=q0(B-min(x[0] for x in v6));print('q0',len(q),flush=True)
q.sort(); costs=[x[0] for x in q]; counts=Counter(); seen={}; pairs=Counter()
for w,s,ids in v7:
 for j in range(bisect_right(costs,B-w)):
  c,t,low=q[j]; k=add(s,t); counts['states']+=1
  key=k[:4]
  if key in seen:
   for prev in seen[key]:
    pairs['4']+=1
    if prev[0][:5]==k[:5]:pairs['5']+=1
    if prev[0]==k:pairs['6']+=1;print('six collision',prev,(k,ids,low),flush=True)
   seen[key].append((k,ids,low))
  else:seen[key]=[(k,ids,low)]
print('7',counts,len(seen),pairs,flush=True)
target=v8[0][1];print('8 vs 7 four hits',len(seen.get(target[:4],[])), '6 hits',sum(x[0]==target for x in seen.get(target[:4],[])),flush=True)
lookup=defaultdict(list)
for c,t,low in q:lookup[t[:4]].append((c,t,low))
hits=Counter(); n6=0
for w,s,ids in v6:
 n6+=bisect_right(costs,B-w)
 for c,t,low in lookup.get(sub(target,s)[:4],[]):
  if c+w<=B:
   hits['4']+=1
   k=add(s,t)
   if k[:5]==target[:5]:hits['5']+=1
   if k==target:hits['6']+=1;print('6 vs 8 collision',ids,low,flush=True)
print('6 states',n6,'8 vs 6 hits',hits,flush=True)
```

Actual stdout:
```
rosters 47628 8697 1 [(2328, (1, 18, 2483, 71418, 99893, 13701831), (137,))]
q0 65124
7 Counter({'states': 204322}) 204322 Counter()
8 vs 7 four hits 0 6 hits 0
6 states 25406103 8 vs 6 hits Counter()
```

Separately executed count:
```python
B=2331; dp=[[0]*(B+1) for _ in range(9)];dp[0][0]=1
for a in range(1,138):
 if a%17==0:continue
 q=a//17;w=17*a-1
 for j in range(q,9):
  for b in range(w,B+1):dp[j][b]+=dp[j-q][b-w]
print([sum(dp[j]) for j in (6,7,8)])
```
Output [25406103, 204322, 1].

## Provenance and boundaries
Prior authors: EM-EMF6D046-5A2844 roster, EM-X6-FB6990 pure H012, EM-DVR-F73673 and EM-PARITYREV-12B648 frozen planning, EM-DVR-DEBB5E prior smooth full-observer and new extension. Prior uniform large-prime bridge 36ce964841036117b732e9503d783823ff4c36f2:research_notes/driver/2026-11-29_t6_q13_exact_observer_bridge_and_uniform_large_prime_valuation_audit.md retained. Not independent review of own work. Global T6, Q<=13 at p17, binary 188-candidate frontier, and approximate observer envelopes remain open. No formal Result, Review, Task or parent completion. Prior three Reference pass4 CAS failures preserved; no blind replay.
