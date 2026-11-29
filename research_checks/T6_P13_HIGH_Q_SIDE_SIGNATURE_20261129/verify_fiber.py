from pathlib import Path
from itertools import product
from hashlib import sha256
p=Path(__file__).parent
mods=[13**k for k in range(1,7)]; L=13**4
F=[[pow(b,-k,13**k) for k in range(1,7)] for b in (1,2,3)]
from sympy import Matrix
A=Matrix([[F[j][k]%L for j in range(3)] for k in range(3,6)])
assert int(A.det())%13!=0
print('det mod13',int(A.det())%13)
def hist(q,cut):
    cap=2331-169*q
    d=[[0]*(cap+1) for _ in range(q+1)];d[0][0]=1
    for b in range(cut+1,180):
        i,t=divmod(b,13)
        if not t:continue
        w=13*t-1
        for j in range(i,q+1):
            for m in range(w,cap+1):d[j][m]+=d[j-i][m-w]
    return {169*q+m:n for m,n in enumerate(d[q]) if n}
for a in [12,13]:
    lines=(p/f'fiber{a}.txt').read_text().splitlines()
    for q,prefix in [(a,'BUILD_HIST'),(23-a,'STREAM_HIST')]:
        actual={int(a):int(b) for a,b in (s.split(':') for s in next(x for x in lines if x.startswith(prefix)).split()[1:])}
        base=hist(q,3); full=hist(q,0); assert actual==base
        rec={}
        for m,n in base.items():
            for x in range((2331-m)//12+1):
                for y in range((2331-m-12*x)//25+1):
                    for z in range((2331-m-12*x-25*y)//38+1):
                        t=m+12*x+25*y+38*z; rec[t]=rec.get(t,0)+n
        assert rec==full
        print('Q',q,'base',sum(base.values()),'full',sum(full.values()),'base_coeffs',len(base),'full_coeffs',len(full))
