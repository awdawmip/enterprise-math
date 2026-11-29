"""Regrid stored certified radial rows; reuse original coefficient certificates."""
from fractions import Fraction as F
from math import floor,ceil
from pathlib import Path
from hashlib import sha256
import json,sys
sys.set_int_max_str_digits(0)
assert sha256(Path('grid1180_tight.json').read_bytes()).hexdigest()=='e46e915ca474f48e6dbb68c74acf16438a9b33df48ffda48e1ae2fbe8f3d04f0'
# Reuse exact Frobenius recurrence only to bound its tail more tightly. No new integration rows.
exec(Path('radial1180_tight.py').read_text().split("from math import floor,ceil")[0])
R=F(36,25);root=F(6,5);w=1-R/36
T=sum(64*t*root**int(2*a)*(R/2)**(N+1)/(1-R/2) for a,z,h,err,t in basis)
assert T*R**3<F(1,10**268)
D=json.load(open('grid1180_tight.json')); G=10**178; scale=G//D['G']; J=10**175; M=10**175
m=[x*scale for x in D['m']];e=[x*scale for x in D['e']]; C=[[x*scale for x in c] for c in D['cols']]
pkt=json.load(open('anchor_compact.json'));cc=[F(int(x),10**120) for x in pkt['center']];W=[[F(int(x),10**140) for x in row] for row in pkt['weighted_columns_rows']];dr=[F(int(x),10**140) for x in pkt['rounding_radii']]
assert max(abs(cc[i])+sum(map(abs,W[i]))+dr[i] for i in range(6))<1
raw={(int(k),int(j)):int(v) for k,j,v in map(str.split,open('moment1183.txt'))};assert len(raw)==13
rows=[]
for rec in D['rows']:
 i,k,j=map(rec.__getitem__,('i','k','channel'));v=raw[k,j];assert v//10**6==int(rec['raw']);row=list(map(F,rec['row']))
 center=sum(x*y for x,y in zip(row,cc))-F(2*v+1,2*M)
 cols=[sum(row[t]*W[t][l] for t in range(6)) for l in range(6)]+[row[t]*dr[t] for t in range(6)]
 err=(F(6**(j+1),j+1) if j else F(1))*w**k+F(1,2*M)+T*R**(1+bool(j))+F(4*(N+1)+1,J)
 m[i]=floor(center*G);e[i]=ceil(err*G)+13
 for col,x in zip(C,cols):col[i]=floor(x*G)
 payment=abs(m[i]-D['m'][i]*scale)+sum(abs(col[i]-oc[i]*scale) for col,oc in zip(C,D['cols']))+e[i]
 assert payment<=D['e'][i]*scale,(i,payment)
 print(i,e[i],float(F(D['e'][i]*scale,e[i])),float(F(payment,D['e'][i]*scale)),flush=True)
 rows.append(dict(rec,raw=str(v),radius=e[i],nesting_payment=payment))
json.dump(dict(G=G,m=m,e=e,cols=C,rows=rows,R=str(R)),open('grid1183.json','w'))
