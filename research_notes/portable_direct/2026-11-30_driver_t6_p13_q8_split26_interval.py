# Requires exact sibling 2026-11-30_driver_t6_p13_q8_split17.py, Git blob 9b7dfea300c173376d04ebe5eeafd7f0c8c77387.
from pathlib import Path
from hashlib import sha256
import sys
src=Path(__file__).with_name('2026-11-30_driver_t6_p13_q8_split17.py').read_bytes()
assert sha256(src).hexdigest()=='28d69e99f08ecf2de7792fe8e68e19b03060ab52797ca2d56c100eb41226c2d4'
exec(src.decode().split('R=list(roster(1));')[0])
from bisect import bisect_left,bisect_right
from math import isqrt
from collections import defaultdict
# Use integer exact radius per mass group; sorted top residue index.
R=list(roster(2)); S=list(roster(6)); assert len(R)==dp_count(2);assert len(S)==dp_count(6)
assert len({r[0] for r in R})==len(R);assert len({r[0] for r in S})==len(S)
groups=defaultdict(list)
for y in S:groups[y[1]].append(y)
idx=[]
for m,g in sorted(groups.items()):
 g.sort(key=lambda y:y[2][-1]);idx.append((m,[y[2][-1] for y in g],g))
# Independent DP count for each support exclusion (not just total roster).
def dp_excluded(Q,excluded):
 dp=[{} for _ in range(Q+1)];dp[0][0]=1
 for a in range(p+1,(B+1)//p+1):
  if a%p==0 or a in excluded:continue
  q=a//p;m=p*a-1
  for j in range(q,Q+1):
   for v,count in dp[j-q].items():
    if v+m<=B:dp[j][v+m]=dp[j].get(v+m,0)+count
 return sum(dp[Q].values())
from functools import lru_cache
@lru_cache(None)
def expected(ex):return dp_excluded(6,ex)
# A second coverage count using masks, independent of the interval-index join.
from collections import Counter
mask_counts=Counter(y[3] for y in S)
pairs=hits=nodes=0;leaves=[];st=time.monotonic()
start,end=map(int,sys.argv[1:3]);assert 0<=start<end<=len(R)
for i in range(start,end):
 x=R[i]
 count=sum(v for mask,v in mask_counts.items() if not(mask&x[3]));assert count==expected(tuple(sorted(set(x[0]))));pairs+=count
 xc=x[2][-1]
 for m,res,g in idx:
  radius=(B-x[1])**2+(B-m)**2
  # di[-1]*T^2*delta^2 <= radius*K, using floor before integer sqrt.
  delta=isqrt((radius*K)//(di[-1]*T*T))
  if 2*delta>=L: intervals=[(0,L-1)]
  elif xc-delta<0:intervals=[(0,xc+delta),(xc-delta+L,L-1)]
  elif xc+delta>=L:intervals=[(xc-delta,L-1),(0,xc+delta-L)]
  else:intervals=[(xc-delta,xc+delta)]
  for lo,hi in intervals:
   for j in range(bisect_left(res,lo),bisect_right(res,hi)):
    y=g[j]
    if x[3]&y[3]:continue
    d=(y[2][-1]-xc)%L;d=min(d,L-d);assert di[-1]*(d*T)**2<=radius*K
    hits+=1;nn,ll=solve(x,y);nodes+=nn;leaves+=ll
print(json.dumps({'split':[2,6],'interval':[start,end],'rosters':[len(R),len(S)],'mass_groups':len(idx),'pairs':pairs,'filter_hits':hits,'search_nodes':nodes,'leaves':leaves,'seconds':time.monotonic()-st}),flush=True)
