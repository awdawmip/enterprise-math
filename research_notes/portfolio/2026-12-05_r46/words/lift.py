"""Use exact integer specialization and interpolation to check a 32-letter universal collision."""
from count import diagonal

u=tuple(map(int,"0110000011100001"))
v=tuple(map(int,"1000011100000110"))
x,y=u+v,v+u
assert x!=y and sum(x)==sum(y)
# Homogeneity of the entries makes m+1 integer values at B=1 sufficient for a polynomial identity.
for m in range(1,13):
    for q in range(13-m):
        for a in range(m+1):
            assert diagonal(x,m,q,a,1)==diagonal(y,m,q,a,1)
for m in range(1,12):
    # Check the claimed uniform leading coefficient of the seed on every q,
    # using the polynomial degree bound for equal-composition differences.
    for a in range(m+1):
        values=[diagonal(u,m,q,a,1)-diagonal(v,m,q,a,1) for q in range(max(1,m-2))]
        if m<11: assert not any(values)
        else: assert len(set(values))==1
a,b=2,1
print('Universal dimension-13 collision, length 32; first unused diagonal (m=13, q=0, A=2, B=1):',
      diagonal(x,13,0,a,b)-diagonal(y,13,0,a,b))
