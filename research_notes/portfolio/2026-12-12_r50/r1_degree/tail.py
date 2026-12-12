"""Integer checks for the two small-prime envelopes."""
from fractions import Fraction as F


def log_check():
    # 2 atanh(1/3) bounds log(2).
    series = sum(2*F(1,3)**k/k for k in range(1,20,2))
    lo,hi = F(69314,100000),F(69315,100000)
    assert lo < series and series+2*F(1,3)**21/(1-F(1,9)) < hi
    def bounds(v):
        n,d = F(v).as_integer_ratio()
        k = (n**4096).bit_length()-(d**4096).bit_length()
        return (k-1)*lo/4096,(k+1)*hi/4096
    assert bounds(3)[0] > F(108,100)
    assert bounds(500000)[0] > F(131,10)
    assert bounds(500000)[1] < 14
    assert bounds(5000000)[0] > F(154,10)
    assert bounds(F(151,10))[1] < F(275,100)
    assert bounds(F(174,10))[1] < F(29,10)
    assert 5**7*400000 < 500000**2
    assert F(62*14,500000) < F(1,100)
    assert F(211*12*14,100)**4 < 500000**3*F(2,100)**4


def ceiling_scaled(n,k,j):
    # Round n^(k/(j+1)-1) up to one millionth.
    a,b = 0,10**6
    num = 10**(6*(j+1))
    den = n**(j+1-k)
    while b-a > 1:
        m = (a+b)//2
        if m**(j+1)*den < num:
            a = m
        else:
            b = m
    assert b**(j+1)*den >= num
    return F(b,10**6)


def envelope():
    log_check()
    out = []
    for n,L,l,c in ((500000,F(131,10),F(275,100),4041),
                    (5000000,F(154,10),F(29,10),4441)):
        for k in range(2,9):
            low = ((k-1)*L + F(208,100)-l)/3
            rem = F(211,100)*sum(ceiling_scaled(n,k,j) for j in range(k,31))
            high = F(c*(k-1),1000)+rem+F(3,100)
            lower = int(1000*low)
            upper = -((-1000*high)//1)
            assert lower > upper, (n,k,lower,upper)
            out.append([n,k,lower,upper])
    return out
