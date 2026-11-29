"""Fixed 96-corner witness replay; only frozen inputs and Python standard library."""
import base64,zlib,json,sys
from fractions import Fraction as F
from itertools import product
from hashlib import sha256
from pathlib import Path
sys.set_int_max_str_digits(0)
for name,digest in [('grid1171.json','cbd2846c92b7867662206fcbaf47ac5566c5e54568815ee13147eb7bbc47de1d'),('section1171.json','6a4b8e85a39baf6285a29a40bce03a3cb0e34c72dfdf76dc6b52213dfb47fa73'),('fixture1141.json','cb38649b5a98a767b9658c9792af8d21f66b1c2f9290d1e7160b6cc602b6481a')]:
 assert sha256(Path(name).read_bytes()).hexdigest()==digest
D=json.load(open('grid1171.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];D0=json.load(open('fixture1141.json'));r,u,aj,am,dj=[F(D0[k]) for k in ('r0','u','aj','am','dj')];A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13
U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)];dot=lambda a,b:sum(x*y for x,y in zip(a,b));R=json.load(open('section1171.json'))['runs'][0];lines=R['records'];assert len(lines)==12 and (R['L'],R['Q'])==(10**156,10**102)
p=[5,0,14,15,16,17,18,3,20,21,22,23,1,4,2];free=[6,7,8,9,10,11,19,24,26];J=[12,13,25];assert sorted(p+free+J)==list(range(27))
T=[[F(U[h][i]) for h in p]+[F(int(i==j)) for j in range(15)] for i in range(15)]
for k in range(15):
 h=next(h for h in range(k,15) if T[h][k]);T[h],T[k]=T[k],T[h];a=T[k][k];T[k]=[x/a for x in T[k]]
 for j in range(15):
  if j!=k:
   a=T[j][k];T[j]=[x-a*y for x,y in zip(T[j],T[k])]
assert all(T[i][j]==int(i==j) for i in range(15) for j in range(15));inv=[row[15:] for row in T]
raw=zlib.decompress(base64.b64decode('eNrtnE1u4zAMRu+SdYXyRySlsxS9/zVGdgq0iWJl6kbOYPp1kUUeaMb63oK25b69nUqtkp2pcI5Xpi9/p5dTGtLnlKY5bd9f3k7MYuy1OkXDYhcHHsHjC9OElssSQAfoAB2gA3SADnd1SJ7b4pRKEnpdOUDHlj262XriLDVTKFuW+vqFrms2YMcXTmiI6BE9okf0iP4XRS9azIWE2jCkn+vTCo8iaR/K1Ia4lq0pX0xxg17L+YZrCEuwX9Uthc+A6SeUiSNzERfugh9UIngEj+ARPIL/FcGntnxCms0KxatdHnjEji+c0PBjBSismJi1MbA77jY7vnBCQzgAB+AAHIADcGB93FNqYQ+xNkhcPhrZAumhZLtE2Fp4oZG9i/XbjdaZV4RzVg5yvj7giKU5cFiYVbyyuZP1T612tkTciBtxI27E/Z/EbZWMo1i74NfuuEOYptEhFItouFTpLdjd87xRI2pUl9w+v6py3t+wzdIcOGLG6lmkROb+zs7OjpABMkAGyAAZIMMdGVJRFcumpa3Sjd2Sz6H7YXKVyMHKNddvdT3f/2HPbsVd/cadk+PhXpZYgnjZzaqknRLblVACSkAJKAEloMS3lciVmUJN6o2eB7O0Gy6bIY2KVi18vZliu245/1qkTZrGQjf8egZMP6DazrMZr7qMjfbXTeEBPIAH8AAewINuSGJb1smXBfzckLkOHRvgUd+nx4Hb33+8MNIGyMjSPvjGqxbbcAZLc+A2Q8JIGAkjYST8ryfM1bld43MR5u4ZxMEszYHb7DyQkrG1tVn86IbHY1maA7cZDIABMAAGwIDfbkAq2bxdskst1j/yGMLnlM5p+rEUOaq4V63X75EO0LFlj24GB+AAHIADcAAOrK+LkGZiiepxY/PECKZpdFzqQczqriz8uF+8TsdOZu24xN7v0xywNAfeKYwalJd/d9HfCdrXETpAB+gAHaADdLivw/sfqG16zw=='))
assert sha256(raw).hexdigest()=='c9733f4530bface35751aa748fc6e8cbecfa1990dfa1606cfd346424814ca8e6'
values=json.loads(raw);assert len(values)==96;sl=[]
for k,((q,a,b),signs) in enumerate(product(lines,product((-1,1),repeat=3))):
 v=[x*(F(a,q)-r)+y*(F(b,q)-u)-c for x,y,c in zip(A,B,m)];z=[F(0)]*27
 for j,t in zip(J,signs):z[j]=F(t)
 for j,t in zip(free,values[k],strict=True):z[j]=F(t)
 w=[v[i]-sum(z[j]*U[j][i] for j in J+free) for i in range(15)]
 for j,n in zip(p,inv):z[j]=dot(n,w)
 assert all(dot(row,z)==t for row,t in zip(zip(*U),v));sl.append(1-max(abs(z[j]) for j in p+free));assert sl[-1]>0
print('PASS 96 exact triple-corner certificates; minimum unfixed slack',float(min(sl)))
