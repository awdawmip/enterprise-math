# Run in a folder with the two frozen inputs and verify1193.py.
from verify1193 import *
assert box==[(0,225),(-264,307),(-17,71)] and len(rows)==43
assert zero==[next(v for v in rows if v[0]==qstar)]
assert sum(q<qstar for q,p,h in rows)==7
assert max(t for (q,p,h),t in zip(rows,thresholds) if q<qstar)==225653633
assert max(t for t in thresholds if t is not None)==5020213111
q,p,h=zero[0]
v=[x*(F(p,q)-r)+y*(F(h,q)-u)-w for x,y,w in zip(A,B,m)]
piv=[5,0,3,15,16,4,1,19,20,21,22,23,2,25,26]
free=[6,7,8,9,10,11,12,13,14,17,18,24]
assert sorted(piv+free)==list(range(27))
z=[F(0)]*27
for i,sg in zip(free,[-1,-1,-1,-1,-1,-1,1,1,1,1,-1,1]): z[i]=sg*F(18663537511,25000000000)
res=[v[i]-sum(U[j][i]*z[j] for j in free) for i in range(15)]
for j,n in zip(piv,Z): z[j]=dot(n,res)
assert all(sum(c[i]*s for c,s in zip(U,z))==v[i] for i in range(15))
assert 1-max(map(abs,z))>F(1,4)
print('PASS: exact primal witness; slack > 1/4; 42 strict exclusions and 7 lower-denominator thresholds')
