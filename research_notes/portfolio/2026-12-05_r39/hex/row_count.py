"""Count zero-carry pairs by slicing the six half-planes into integer row intervals."""


def interval(s, r):
    lower = max(-((s+r)//2), -s-2*r, r-s)
    upper = min((s-r)//2, s-2*r, r+s)
    return lower, upper


def triangular(k):
    return (k+1)*(k+2)//2 if k>=0 else 0


def below(k, length_x, length_y):
    """Count x+y<=k inside [0,length_x) × [0,length_y)."""
    return (triangular(k) - triangular(k-length_x) - triangular(k-length_y)
            + triangular(k-length_x-length_y))


def count(a):
    # Elimination of q gives |r|<=2a when s=3a.
    rows = {r:interval(3*a,r) for r in range(-2*a,2*a+1)}
    answer = 0
    for r,(lo_x,hi_x) in rows.items():
        for t,(lo_y,hi_y) in rows.items():
            target = rows.get(r+t)
            if target is None:
                continue
            lo_sum,hi_sum = target
            offset = lo_x+lo_y
            lengths = hi_x-lo_x+1, hi_y-lo_y+1
            answer += below(hi_sum-offset,*lengths) - below(lo_sum-1-offset,*lengths)
    return answer


if __name__=='__main__':
    for a in [*range(31), 40, 64, 85, 128, 180]:
        actual = count(a)
        numerator = 189*a**4+126*a**3+63*a*a+6*a+4
        assert 4*actual==numerator
        if a<=4 or a>=40:
            print(a,actual)
