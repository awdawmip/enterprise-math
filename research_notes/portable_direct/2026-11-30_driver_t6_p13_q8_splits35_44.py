# Reuse the exact saturated affine kernel and integer search from split17.
from pathlib import Path
from hashlib import sha256
from multiprocessing import Pool
from math import isqrt
src=Path(__file__).with_name('2026-11-30_driver_t6_p13_q8_split17.py').read_bytes()
assert sha256(src).hexdigest()=='28d69e99f08ecf2de7792fe8e68e19b03060ab52797ca2d56c100eb41226c2d4'
exec(src.decode().split('R=list(roster(1));')[0])
import sys
qa,qb=map(int,sys.argv[1:]);assert (qa,qb) in [(3,5),(4,4)]
R=list(roster(qa));S=list(roster(qb));assert len(R)==dp_count(qa) and len(S)==dp_count(qb)
assert len({x[0] for x in R})==len(R) and len({x[0] for x in S})==len(S)
# Independent bivariate disjoint-pair DP. For any q<=5, 13a-1<=324*floor(a/13), so no high-mass cutoff is active.
assert all(x[1]<=324*qa for x in R) and all(y[1]<=324*qb for y in S)
dp={(0,0):1}
for a in range(p+1,p*(max(qa,qb)+1)):
 if a%p==0:continue
 q=a//p;nd={}
 for (i,j),v in dp.items():
  for x,y in [(i,j)]+[(k,j) for k in range(i+q,qa+1,q)]+[(i,k) for k in range(j+q,qb+1,q)]:nd[x,y]=nd.get((x,y),0)+v
 dp=nd
expected=dp[qa,qb]//(2 if qa==qb else 1)
assert qa!=qb or (dp[qa,qb]%2==0 and R==S)
radset={(B-x)**2+(B-y)**2 for x in {a[1] for a in R} for y in {a[1] for a in S}}
threshold={r:isqrt(r*K//(di[-1]*T*T)) for r in radset}
def part(bounds):
 lo,hi=bounds;pairs=hits=nodes=0;leaves=[]
 for i in range(lo,hi):
  x=R[i];xc=x[2][-1];rx=(B-x[1])**2
  for j in range(i+1 if qa==qb else 0,len(S)):
   y=S[j]
   if x[3]&y[3]:continue
   pairs+=1;d=abs(xc-y[2][-1]);d=min(d,L-d)
   if d>threshold[rx+(B-y[1])**2]:continue
   hits+=1;nn,ll=solve(x,y);nodes+=nn;leaves+=ll
 return [lo,hi,pairs,hits,nodes,leaves]
if __name__=='__main__':
 st=time.monotonic();step=(len(R)+39)//40;bounds=[(i,min(i+step,len(R))) for i in range(0,len(R),step)]
 with Pool(5) as pool:
  parts=list(pool.imap(part,bounds))
 assert [tuple(v[:2]) for v in parts]==bounds
 assert sum(v[2] for v in parts)==expected
 leaves=[l for v in parts for l in v[5]]
 print(json.dumps({'split':[qa,qb],'rosters':[len(R),len(S)],'expected_pairs':expected,'pairs':sum(v[2] for v in parts),'filter_hits':sum(v[3] for v in parts),'search_nodes':sum(v[4] for v in parts),'leaves':leaves,'admissible':sum(l['admissible'] for l in leaves),'interval_counts':[v[:5]+[len(v[5])] for v in parts],'seconds':time.monotonic()-st}),flush=True)
