"""Rebuild PREFIX-1197 from the verified PREFIX-1196 evidence archive.
Place this file, the published verify1197.py and check1197.py (rename the remote
files to these names) in the extracted parent archive directory. Python 3.11+,
SciPy/HiGHS for proposing certificates, g++ and GMP for raw moment regeneration.
Final primal/dual checks are exact. LP witness bytes may vary by solver version.
"""
from pathlib import Path
from hashlib import sha256
from subprocess import run
from fractions import Fraction as F
from math import floor,ceil
import sys,json
sys.set_int_max_str_digits(0)
def check(p,h):
 assert sha256(Path(p).read_bytes()).hexdigest()==h,p
def call(*args):
 run(args,check=True)
check('verify1196.py','e071115fdfc3c5ea122930c0f08bd5919d9a2dc66aac5b43ccae779817381f44')
check('refine1194.py','939f7aea18d4b52866706317eb9f7ce74e5571ed0ad430d0e4d2c4d8037375aa')
check('moment1195.cpp','f5ecd13a4f319a5547099e78d76ec11b00d231c8a8182124d60fa222ebe1a48a')
check('fiber1154.py','d145c6b55e8b634d396c9ad50bc9b7f71215db101c970970d389faeda7cd9c31')
check('verify1197.py','5034dfdd30728effcd1fd3b94392e2b33c5b7d5a10f4f67af0a026de0729e27a')
check('check1197.py','0a2281df5da68a119c3a789f1d3e81ef249acac370cd197b01b0144a6ff318fc')
call(sys.executable,'verify1197.py','1','10','100','0')
check('verified1197.json','0779dc132546674f2d9723181b2e37860e3bab6351694d16a153a648f1649d2c')
s=Path('refine1194.py').read_text().replace('R=F(25,16); root=F(5,4); w=1-R/36; J=10**196','R=F(169,100); root=F(13,10); w=1-R/36; J=10**202').replace("D=json.load(open('grid1191.json'));G=D['G'];assert G==10**190","D=json.load(open('grid1195.json'));G=D['G'];assert G==10**196").replace('10**37','10**43').replace('10**187','10**193').replace("open('grid1194.json','w')","open('grid1197.json','w')")
Path('refine1197.py').write_text(s)
check('refine1197.py','9471affc4dab08e7f263d4334fe967207efa655fb9582f1591f6597de8511584')
call(sys.executable,'refine1197.py')
check('grid1197.json','dae5c9457d23b26d1aaba5ae31a2ab59d0dbd188d2fd94d52f10014853792688')
Path('moment1197.cpp').write_text(Path('moment1195.cpp').read_text().replace(',10,193)',',10,199)'))
check('moment1197.cpp','537ad93fca8687a0805eae0de28a0ae114d6c9aa86e898f118d1762d42c95a0b')
call('g++','-O3','moment1197.cpp','-lgmpxx','-lgmp','-o','moment1197')
with open('moment1197.txt','w') as f:run(['./moment1197'],stdout=f,check=True)
check('moment1197.txt','10d06d905bb61966399700db087a5ec0ec8b061a9197112e18797abb77358840')
D=json.load(open('grid1197.json'));s=10**6;G=D['G']*s;M=10**199;J=10**202;R=F(D['R']);w=1-R/36
m=[v*s for v in D['m']];e=[v*s for v in D['e']];C=[[v*s for v in col] for col in D['cols']]
pkt=json.load(open('anchor_compact.json'));cc=[F(int(x),10**120) for x in pkt['center']];W=[[F(int(x),10**140) for x in row] for row in pkt['weighted_columns_rows']];dr=[F(int(x),10**140) for x in pkt['rounding_radii']]
assert max(abs(cc[i])+sum(map(abs,W[i]))+dr[i] for i in range(6))<1
raw={(int(k),int(j)):int(v) for k,j,v in map(str.split,open('moment1197.txt'))};assert len(raw)==13
rows=[]
for rec in D['rows']:
 i,k,j=map(rec.__getitem__,('i','k','channel'));v=raw[k,j];assert v//s==int(rec['raw']);row=list(map(F,rec['row']))
 center=sum(x*y for x,y in zip(row,cc))-F(2*v+1,2*M)
 cols=[sum(row[t]*W[t][l] for t in range(6)) for l in range(6)]+[row[t]*dr[t] for t in range(6)]
 err=(F(6**(j+1),j+1) if j else F(1))*w**k+F(1,2*M)+F(1,10**225)+F(2405,J)
 m[i]=floor(center*G);e[i]=ceil(err*G)+13
 for col,x in zip(C,cols):col[i]=floor(x*G)
 payment=abs(m[i]-D['m'][i]*s)+sum(abs(col[i]-oc[i]*s) for col,oc in zip(C,D['cols']))+e[i]
 assert payment<=D['e'][i]*s,(i,payment)
 rows.append(dict(rec,raw=str(v),radius=e[i],nesting_payment=payment))
json.dump(dict(G=G,m=m,e=e,cols=C,rows=rows,R=str(R)),open('grid1197_hi.json','w'))
check('grid1197_hi.json','aff93d14946ab003469144c6e6dd0baea96b781401645416b0ecb85744188ab1')
import verify1197 as v
import fiber1154 as f
D=json.load(open('verified1197.json'))
for name,grid,t,which in [('diagnosis1197.json','grid1195.json',False,-1),('diagnosis_refined1197.json','grid1197.json',True,0),('diagnosis_hi1197.json','grid1197_hi.json',True,0),('diagnosis_hi_zero1197.json','grid1197_hi.json',False,0)]:
 E=json.load(open(grid));s=E['G']//v.G
 f.m,f.e,f.C=[E[k] for k in ('m','e','cols')];f.A,f.B=[s*x for x in v.A],[s*x for x in v.B]
 f.U=f.C+[[f.e[i] if i==j else 0 for i in range(15)] for j in range(15)]
 f.scale=[[s*x/2 for x in v.a],[s*x/2 for x in v.b]];f.lines=D[which]['rows']
 json.dump(f.solve(t),open(name,'w'))
call(sys.executable,'check1197.py')
