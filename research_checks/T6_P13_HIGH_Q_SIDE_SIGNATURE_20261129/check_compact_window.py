# Independent finite checks of interval and bit packing, not execution of Q19 join.
L=13**4
W=(L+63)//64
for x in range(L):
    lo=x-53; hi=x+67
    if lo<0: intervals=[(0,hi),(lo+L,L-1)]
    elif hi>=L: intervals=[(lo,L-1),(0,hi-L)]
    else: intervals=[(lo,hi)]
    observed=[y for a,b in intervals for y in range(a,b+1)]
    expect={(x+j)%L for j in range(-53,68)}
    assert len(observed)==len(set(observed))==121 and set(observed)==expect
    mask=0
    for y in observed:mask|=1<<(y//W)
    assert mask.bit_length()<=64
    # Any actual remaining right budget only shrinks this interval.
    assert all(((x+j)%L)//W<64 for j in (-53,0,67))
from itertools import product
n=0
for h,x,r,s4,s5,s6 in product((0,13**6-1),(0,L-1),(0,641),(0,L-1),(0,13**5-1),(0,13**6-1)):
    a=(h<<25)|(x<<10)|r;b=s4|(s5<<15)|(s6<<34)
    assert a<2**64 and b<2**64
    assert (a>>25,(a>>10)&32767,a&1023,b&32767,(b>>15)&524287,(b>>34)&8388607)==(h,x,r,s4,s5,s6)
    n+=1
print('cyclic centers checked',L,'interval points per center',121,'packed boundary tuples',n)
