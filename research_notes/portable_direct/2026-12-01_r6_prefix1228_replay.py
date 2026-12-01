"""Replay PREFIX-1228 from the verified PREFIX-1227 archive and its nested parents.
Execute in the extracted parent working directory (Python, SciPy import, GMP C++).
The new radial model is regenerated; no LP is trusted or used.
"""
import subprocess,sys
from pathlib import Path
from hashlib import sha256
sys.set_int_max_str_digits(0)
def check(p,h):
 assert sha256(Path(p).read_bytes()).hexdigest()==h,(p,h)
def run(*args):
 subprocess.run(args,check=True)
check('grid1225.json','b8ede1f80f71e91547d23ca0b5b30ff0ffc1a794c42f1e78e93b704371733a4d')
check('extend1226.json','3fc4dd6a89280192f86e189dce3563438016f7145896f6c0f5f0bf6ca6fc96f2')
check('compact1227.json','9552b97aa45cb4e0ff2532524e18f592b0b0d97d9bb16471337a401b0cbce299')
for old,new,h in [('moment1220.cpp','moment1228.cpp','53ef6a91c5f16be79bd688df4c5a7ee34f0076707f5ffc6598fe994e78ac8733'),('moment1220b.cpp','moment1228b.cpp','5f945b251c6c8ea14cde494741072a61b5fba3e975f989c3e264787a63abab29')]:
 s=Path(old).read_text().replace(',10,221)',',10,225)')
 if old.endswith('b.cpp'):s=s.replace('14400,20000','14400,16000,20000')
 Path(new).write_text(s);check(new,h)
 run('g++','-O3',new,'-lgmpxx','-lgmp','-o',new[:-4])
 with open(new[:-4]+'.txt','w') as f:subprocess.run(['./'+new[:-4]],stdout=f,check=True)
check('moment1228.txt','179223f72a1938f6fdd56cf5a02c83938d1de954a24230447bb61fa4bfad3e69')
check('moment1228b.txt','4117cbafc5a073ea37e28543513ff329ed95c148e08ab46161d66e15818032ee')
s=Path('refine1220b.py').read_text()
s=s.replace('J=10**224','J=10**228').replace("D=json.load(open('grid1220.json'));s=1;G=D['G']*s;assert G==10**218","D=json.load(open('grid1225.json'));s=10**4;G=D['G']*s;assert G==10**226").replace('M=10**221','M=10**225').replace("open('moment1220b.txt')","open('moment1228b.txt')").replace('S={3,4,7,8,9,10,12}; rows=[]',"raw.update({(int(k),int(j)):int(v) for k,j,v in map(str.split,open('moment1228.txt'))}); S=set(range(4,15)); rows=[]").replace('assert tails*R**3 < F(1,10**170)','assert tails*R**3 < F(2,10**226)').replace('tails*R**(1+bool(j))','F(2,10**226)').replace('grid1220b.json','grid1228.json')
Path('regrid1228.py').write_text(s);check('regrid1228.py','98ac158d2c8baf42289607e4219d630e7759770a65ad236904180d2c80e5710c')
run(sys.executable,'regrid1228.py')
check('grid1228.json','e18b947e0eb685c7e0f54568cd405455c5fa3f012d00cad4be4a56d17d078cea')
run(sys.executable,'check1227.py')
from quotient1225 import *
old=json.load(open('grid1225.json'));D=json.load(open('grid1228.json'));s=D['G']//old['G'];assert D['G']==s*old['G'] and s==10**4
for i in range(15):
 pay=abs(D['m'][i]-s*old['m'][i])+sum(abs(c[i]-s*d[i]) for c,d in zip(D['cols'],old['cols']))+D['e'][i];assert pay<=s*old['e'][i]
 if i<4:assert pay==s*old['e'][i]
ns,cuts=setup(D);J=json.load(open('fixture1141.json'));r,u=F(J['r0']),F(J['u']);T=10**30
rows=json.load(open('extend1226.json'))[1]['rows'];cert=json.load(open('compact1227.json'));assert len(rows)==len(cert)==70
out=[]
for idx,((q,p,h),c) in enumerate(zip(rows,cert)):
 if len(c)!=12:continue
 x=F(p,q)-r;y=F(h,q)-u;best=None
 for i,(na,nb,nm,aa,bb,es) in enumerate(cuts):
  val=na*x+nb*y-nm;cost=sum(es)
  for sg in (-1,1):
   d=sg*val-F(max(0,sg*aa))/T**2-F(max(0,sg*bb))/T
   ratio=d/cost
   if best is None or ratio>best[0]:best=(ratio,i,sg)
 assert best[0]>1
 out.append([idx,best[1],best[2],str(best[0])])
assert len(out)==45
json.dump(out,open('clear1228.json','w'))
check('clear1228.json','719b6be7a20b94bd4eab6dd8d47a490889620a0970a200061e14b5531d84b01e')
print('PASS 15 nested rows; 45 new strict exclusions, 25 inherited; min ratio',float(min(F(x[3]) for x in out)))
