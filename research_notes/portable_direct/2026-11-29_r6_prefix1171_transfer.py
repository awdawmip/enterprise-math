import json,sys
from fractions import Fraction as F
from itertools import product
from math import ceil
sys.set_int_max_str_digits(0)
# Reuse inherited derivative interval definitions, not their old search.
ns={};exec(open('verify_section.py').read().split('assert A[1]<0')[0],ns)
T,R,C,A,D,s,c0=[ns[k] for k in ('T','R','C','A','D','s','c0')];mul,mag,sub=[ns[k] for k in ('mul','mag','sub')];DG=tuple(x+y for x,y in zip(D,mul(s,A)));J=(-T[1]**3/72,-T[0]**3/72);AJ=mul(A,J);DJ=mul(DG,J)
d=json.load(open('fixture1141.json'));am,aj,dj=[F(d[k]) for k in ('am','aj','dj')];assert (am,aj,dj)==(sum(A)/2,sum(AJ)/2,sum(DJ)/2)
P=[tuple(map(F,v)) for v in json.load(open('section1171.json'))['vertices']];r,u=F(d['r0']),F(d['u']);assert all(R[0]<=r+x<=R[1] and C[0]<=u+y<=C[1] for x,y in P)
G=10**170
# For any true parameter in P, both derivative coefficient errors lie in the inherited intervals. Bound signed linear expression at all vertices and interval endpoints.
# Independent signs are included in both symmetric interval hulls, so this is valid for either convention of affine transfer.
new=[ceil(G*max(abs(a*x) for (x,y),a in product(P,sub(AJ,aj)))),ceil(G*max(abs(b*y+c*x) for (x,y),b,c in product(P,sub(A,am),sub(DJ,dj))))]
E=json.load(open('point1170.json'));D=json.load(open('grid1170.json'));assert all(a<=b for a,b in zip(new,E['transfer']));assert D['e'][:2]==[a+b for a,b in zip(E['point_error'],E['transfer'])];D['e'][:2]=[a+b for a,b in zip(E['point_error'],new)]
print('old transfer',E['transfer'],'new transfer',new,'new radii',D['e'][:2]);json.dump(D,open('grid1171.json','w'));json.dump(dict(old=E['transfer'],new=new,vertices=len(P)),open('transfer1171.json','w'))
