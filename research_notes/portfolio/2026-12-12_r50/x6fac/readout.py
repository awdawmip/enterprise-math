"""Validate the fixed batch log and return exact, untimed values separately."""
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("run without -O")
source = runpy.run_path(str(Path(__file__).with_name("cases.py")))
cases, widths, SCALES, SIZE = (source[k] for k in ("cases", "widths", "SCALES", "SIZE"))


def divisors(r):
    return [i for i in range(1, r+1) if r % i == 0]


def rows(filename):
    for line, (b,i,p,q,sel) in zip(Path(filename).read_text().splitlines(), cases(), strict=True):
        it = iter(line.split())
        def take(k):
            return tuple(int(next(it)) for _ in range(k))
        n = p*q
        assert take(3) == (b,i,n)
        rho, fer = take(6), take(6)
        assert rho[0] in (0,p,q) and rho[3]==0 and rho[4]<=16*16384
        nfer = (p+q)//2 - isqrt(n)
        assert fer[:-1] == (p, 2*nfer, 0, nfer+1, nfer)
        z = dict(b=b,i=i,p=p,q=q,N=n,sel=sel,rho=rho[:-1],fer=fer[:-1],seeds={})
        times = {'rho': rho[-1], 'fer':fer[-1]}
        for s in (1,2,3):
            tf,td,tc,first,ngcd,w=take(6)
            assert w in (0,p,q) and 0 < tf <= td <= tc and 0<=first<=tc
            times[s]=(tf,td,tc,first or tc)
            a=[]
            for r in widths(b):
                f,d,c=take(3)
                h=next(it)
                assert 0<=f<=r and d>=0 and 0<=c<=r and len(h)==16
                if s==1 and r%2==0:
                    assert f%2==0
                a.append((f,d,c,h))
            for j,r in enumerate(widths(b)):
                for k,u in enumerate(widths(b)):
                    if r==u:
                        assert a[j]==a[k]
                    if r%u==0:
                        assert sum(a[j][:2])>=sum(a[k][:2]) and a[j][2]>=a[k][2]
            r=widths(b)[2]
            assert ngcd==r+sum(divisors(r))
            assert bool(w)==bool(sum(a[2][:3]))==bool(first)
            if first:
                x,y=(0,tf) if a[2][0] else ((tf,td) if a[2][1] else (td,tc))
                assert x<=first<=y
            hot=take(4)
            assert 0<=hot[0]<=hot[1]<=a[-1][0] and 0<=hot[2]<=hot[3]<=a[-1][0]
            z['seeds'][s]=(a,hot,w)
        assert not list(it)
        yield z,times


def hit(a):
    return tuple(int(any(a[:k])) for k in (1,2,3))


def exact_digest(data):
    import json
    s = json.dumps([u for u,v in data],separators=(',',':'),sort_keys=True)
    return sha256(s.encode('ascii')).hexdigest()
