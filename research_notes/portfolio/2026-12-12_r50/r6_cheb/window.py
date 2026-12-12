"""Dual two-dimensional lattice certificate through the first uncertain integer."""
from bisect import bisect_right
from hashlib import sha256
import json
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
START = 10**8
E = 400000

if not __debug__:
    raise RuntimeError("keep assertions enabled")


def parameters():
    data = json.loads((HERE/"parameters.json").read_bytes())
    p = data["parameters"]
    g = 10**data["grid_digits"]
    assert g == 10**1050
    assert all(b-a==1 for a,b in p.values())
    r,c,d = (p[k][0] for k in ("rho","c","d"))
    assert 21*g<r<22*g and 99*g<c<100*g and 9*g<d<d+1<10*g
    return g,r,c,d


def candidates(g, r, stop):
    a,b = r,g
    p0,p1,q0,q1 = 0,1,1,0
    pp,qq = [],[]
    while b:
        k,t = divmod(a,b)
        p,q = k*p1+p0,k*q1+q0
        if q>stop:
            break
        pp.append(p)
        qq.append(q)
        a,b,p0,p1,q0,q1 = b,t,p1,p,q1,q
    return pp,qq


def scan(g, r, c, d):
    stop = 32*10**525
    pp,qq = candidates(g,r,stop)
    log = sha256()
    count = lines = visits = hits = maxlines = maxvisits = 0
    first = None
    minima = []
    weighted = []
    L = START
    while L<stop:
        H = min(2*L,stop)-1
        ix = bisect_right(qq,L)-1
        q,p = qq[ix],pp[ix]
        assert 0<q<=L and gcd(q,p)==1
        a = q*r-p*g
        b = a+q
        low = -((-(H*(min(a*L,a*H)+q*c)+q*(d-g)))//(g*H))
        high = (L*(max(b*L,b*H)+q*(c+1))+q*(d+1+g))//(g*L)
        inverse = pow(p,-1,q)
        considered = 0
        active = 0
        for h in range(low,high+1):
            y = L+(-h*inverse-L)%q
            for m in range(y,H+1,q):
                considered += 1
                j,rem = divmod(p*m+h,q)
                assert not rem
                left = (m*r+c-j*g)*m+d
                right = left+m*m+m+1
                delta = max(0,left,-right)
                if delta>g:
                    continue
                active += 1
                err = delta*m
                record = (err, m,j,left,right)
                if err <= E*g:
                    if not first or m<first[1]:
                        first = record
                    continue
                minima.append(record)
                weighted.append((delta, m,j,left,right))
        count += 1
        lines += max(0,high-low+1)
        visits += considered
        hits += active
        maxlines = max(maxlines,high-low+1)
        maxvisits = max(maxvisits,considered)
        line = [L,H,p,q,low,high,considered,active]
        log.update((json.dumps(line,separators=(",",":"))+"\n").encode())
        if first:
            break
        L = H+1
    assert first and first[1]>10**525 and first[3]<0<first[4]
    assert first[3]*first[1] < -E*g and first[4]*first[1] > E*g
    assert first[1]*g > max(map(abs,first[3:]))
    minima = sorted(z for z in minima if z[1]<first[1])
    weighted = sorted(z for z in weighted if z[1]<first[1])
    assert E*g < minima[0][0] < START*g
    assert 0 < weighted[0][0] < g
    # Certify the very same argument attains the minimum for every parameter choice.
    assert minima[1][0] > minima[0][1]*max(map(abs,minima[0][3:]))
    assert START*g > minima[0][1]*max(map(abs,minima[0][3:]))
    return {"grid_digits":1050, "E":E, "begin":START, "last_window_end":H, "windows":count,
            "lines":lines,"visits":visits,"active":hits,"max_lines":maxlines,
            "max_visits":maxvisits,"windows_sha256":log.hexdigest(),
            "first_unresolved":first,"squared_minimum_and_runner":minima[:2],
            "weighted_minimum":weighted[0]}


if __name__ == "__main__":
    print(json.dumps(scan(*parameters()),sort_keys=True,indent=2))
