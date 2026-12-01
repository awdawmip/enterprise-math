"""Regrid stored rational radial rows; no new moments or recurrence."""
from quotient1225 import *
from math import floor,ceil
D=json.load(open('grid1222.json'));s=10**4;G=D['G']*s
m=[s*x for x in D['m']];e=[s*x for x in D['e']];C=[[s*x for x in c] for c in D['cols']]
pkt=json.load(open('anchor_compact.json'));cc=[F(int(x),10**120) for x in pkt['center']];W=[[F(int(x),10**140) for x in row] for row in pkt['weighted_columns_rows']];dr=[F(int(x),10**140) for x in pkt['rounding_radii']]
assert max(abs(cc[i])+sum(map(abs,W[i]))+dr[i] for i in range(6))<1
R=F(169,100);w=1-R/36;M=10**221;J=10**224;N=600
# Inherited exact tail bound: tails*R^3 < 2e-226 (PREFIX-1220 and 1217c).
# With R>1, all radial channel powers used in err are <=R^3.
for rec in D['rows']:
 i,k,j=map(rec.__getitem__,('i','k','channel'))
 if i<3:continue
 row=list(map(F,rec['row']));v=int(rec['raw']);center=dot(row,cc)-F(2*v+1,2*M)
 cols=[sum(row[t]*W[t][l] for t in range(6)) for l in range(6)]+[row[t]*dr[t] for t in range(6)]
 tail=(F(6**(j+1),j+1) if j else F(1))*w**k
 err=tail+F(1,2*M)+F(2,10**226)+F(4*(N+1)+1,J)
 # old row coefficient and moment binding verified by reproducing old rounded center/columns and bound.
 assert floor(center*D['G'])==D['m'][i] and all(floor(x*D['G'])==col[i] for x,col in zip(cols,D['cols']))
 assert ceil(err*D['G'])+13<=D['e'][i]
 m[i]=floor(center*G);e[i]=ceil(err*G)+13
 for col,x in zip(C,cols):col[i]=floor(x*G)
 pay=abs(m[i]-D['m'][i]*s)+sum(abs(col[i]-oc[i]*s) for col,oc in zip(C,D['cols']))+e[i]
 assert pay<=D['e'][i]*s
 print('row',i,'new radius in old grid units',e[i]/s,'nesting pay',float(F(pay,D['e'][i]*s)),flush=True)
for i in range(15):assert abs(m[i]-D['m'][i]*s)+sum(abs(c[i]-oc[i]*s) for c,oc in zip(C,D['cols']))+e[i]<=D['e'][i]*s
out=dict(D,G=G,m=m,e=e,cols=C);json.dump(out,open('grid1225.json','w'));print('PASS 15/15 nested',flush=True)
