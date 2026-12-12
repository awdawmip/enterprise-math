"""Check exact pure and mixed occupation identities and the five component readout."""
from fractions import Fraction as F
from math import factorial, prod
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from jet import BASE, NUMS, branch, S


def split(n, k):
    if k == 1:
        yield (n,)
        return
    for x in range(n+1):
        for tail in split(n-x,k-1):
            yield (x,)+tail


def ct(ell,d):
    d = d+(0,)*(6-len(d))
    a = tuple(max(0,i) for i in d)
    b = tuple(max(0,-i) for i in d)
    base = factorial(ell+sum(a))*factorial(ell+sum(b))
    total = 0
    for x in split(ell,6):
        y,rem = divmod(base,prod(factorial(j+u)*factorial(j+v)
                                for j,u,v in zip(x,a,b)))
        assert not rem
        total += y
    return total


def identities():
    out = []
    for ell in range(9):
        assert 6*ct(ell,(1,)) == ct(ell+1,())
        assert ct(ell,(1,)*6) == 6*ct(ell,(1,)*5)
        assert ct(ell,(2,))+5*ct(ell,(1,1)) == ct(ell+1,(1,))
        assert 2*ct(ell,(2,1))+4*ct(ell,(1,1,1)) == ct(ell+1,(1,1))
        row = []
        for q in (1,2):
            pure = ct(ell,(q,1))
            mixed = ct(ell,(q,-1))
            assert mixed*(ell+q+1) == pure*(ell+1)
            assert 5*mixed == ct(ell+1,(q,))-ct(ell+1,(q-1,))
            row.append([pure,mixed])
        out.append(row)
    return out


def reduced():
    # Scale the readout by 60/96 = 5/8 for integral polynomial coefficients.
    def combine(*items):
        a = [0]*14
        for index,shift,scale in items:
            for k,v in enumerate(NUMS[index]):
                a[k+shift] += scale*v
        assert all(x%96==0 for x in a)
        while a and not a[-1]:
            a.pop()
        return [x//96 for x in a]

    rows = [combine((0,0,60),(1,0,10),(7,0,12),(7,1,-2),(8,1,1),(8,2,-1)),
            combine((2,0,60),(7,0,60),(8,1,45)),combine((3,0,60),(8,1,-60)),
            combine((4,0,60)),combine((5,0,60),(6,0,360))]
    assert max(map(len,rows)) <= 11
    # Undo the elimination at 11 points, on all five basis vectors.
    for R in range(11):
        def val(poly):
            return sum(a*R**k for k,a in enumerate(poly))
        for i in range(5):
            x,b,c,d,e = [F(int(j==i)) for j in range(5)]
            h1 = b + (6-R)*x/30
            h2 = R*(3*b/4-c+(1-R)*x/60)
            full = (x,x/6,b,c,d,e,6*e,h1,h2)
            assert 8*val(rows[i]) == 5*sum(t*val(p) for t,p in zip(full,NUMS))
    return rows


def modes():
    src = json.loads(BASE.read_bytes())["recurrence"]
    V = [list(map(F,row)) for row in src["V"]]
    test = [x-6*y for x,y in zip(V[6],V[5])]
    assert test == [0]*6+[F(-4,25)]
    assert [r[3] for r in V[:4]] == [1,F(1,6),0,0]
    for i in range(3,7):
        it = branch(i)
        for n in range(3):
            row,_ = next(it)
            if int(2*F(src["es"][i]))+2*n==4:
                diff = row[6]-6*row[5]
                assert abs(25*diff.c+int(i==6)*4*S)<=25*diff.r
    num = json.loads((HERE/"parameters.json").read_bytes())["anchor_grid_1050"]
    assert num[3][0] <= 0 <= num[3][1]
    for j,d in ((4,5),(5,60)):
        assert num[0][0]<=d*num[j][1] and d*num[j][0]<=num[0][1]
    return list(map(str,test))


if __name__ == "__main__":
    print(json.dumps({"mixed_tables":identities(),"scaled_readout":reduced(),
                      "mode_functional":modes()},sort_keys=True,indent=2))
