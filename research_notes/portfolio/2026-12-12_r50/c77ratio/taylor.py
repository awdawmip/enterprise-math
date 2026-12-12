"""Bivariate implicit inverse jets, independently of the 14-row Hessian test."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from geometry import I, D, q, T, inverse, point, patch, times

ZERO = q(0)
UNIT = q(1)
IDX = (0,0)


def layer(n):
    return [(n-j,j) for j in range(n+1)]


def indices(n):
    return [e for k in range(n+1) for e in layer(k)]


def scaled(a,t):
    return {k:x*t for k,x in a.items()}


def add(a,b):
    return {k:a.get(k,ZERO)+b.get(k,ZERO) for k in a.keys() | b.keys()}


def mul(a,b,n):
    C = {}
    for (i,j),x in a.items():
        for (k,l),y in b.items():
            if i+j+k+l <= n:
                h = (i+k,j+l)
                C[h] = C.get(h,ZERO) + x*y
    return C


def powers(X,exponents,n):
    x = X[IDX]
    change = {k:v/x for k,v in X.items() if k != IDX}
    terms = [{IDX:UNIT}]
    for j in range(1,n+1):
        terms.append(mul(terms[-1],change,n))
    for e in exponents:
        out,f = {},x.root4()**e
        for j,U in enumerate(terms):
            out = add(out,scaled(U,f))
            f = f*(e-4*j)/(4*(j+1))
        yield out


def series(j,N,tube=False):
    # Solve numerator = denominator * target at each positive homogeneous degree.
    xy, J,_,_ = patch(j) if tube else point(j)
    inv = inverse(J)[0]
    X,Y = {IDX:xy[0]}, {IDX:xy[1]}
    for e,rhs in (((1,0),(UNIT,ZERO)),((0,1),(ZERO,UNIT))):
        X[e],Y[e] = times(inv,rhs)
    for n in range(2,N+1):
        x6,x9,x15,x51,x66 = powers(X,(6,9,15,51,66),n)
        y9,y42 = powers(Y,(9,42),n)
        C = mul(mul(x6,y42,n),add(x9,scaled(y9,-4)),n)
        coeff = []
        one = {IDX:UNIT}
        for t,s,ax in ((UNIT,2**25,(1,0)),(T,2**21,(0,1))):
            A = scaled(mul(C,add(one,scaled(x15,-4*t)),n),s)
            assert A[IDX].l*A[IDX].h>0
            if A[IDX].l<0:
                A = scaled(A,-1)
            B = mul(add(one,scaled(mul(x51,y9,n),448*t**4)),
                    add(one,scaled(mul(x66,y9,n),1792*t**5)),n)
            Z = {IDX:A[IDX]/B[IDX], ax:UNIT}
            F = add(mul(Z,B,n),scaled(A,-1))
            coeff.append({e:F[e]/B[IDX] for e in layer(n)})
        for e in layer(n):
            X[e],Y[e] = times(inv,[f[e] for f in coeff])
    return X,Y


def inverse_rows(A):
    n = len(A)
    rows = [list(row)+[q(int(i==j)) for j in range(n)] for i,row in enumerate(A)]
    for i in range(n):
        k = max(range(i,n),key=lambda j:abs(rows[j][i]).l)
        rows[i],rows[k] = rows[k],rows[i]
        assert abs(rows[i][i]).l>0
        rec = rows[i][i].inv()
        for j in range(i+1,2*n):
            rows[i][j] *= rec
        for t in range(n):
            if t != i:
                a = rows[t][i]
                for j in range(i+1,2*n):
                    rows[t][j] -= a*rows[i][j]
    return [t[n:] for t in rows]


def check():
    from geometry import implicit_hessians, PREC, mult, ceil
    from math import comb
    C = sum((series(j,7,False) for j in range(7)),())
    T = sum((series(j,8,True) for j in range(7)),())
    # Cross-check the three quadratic entries against implicit differentiation.
    for j in range(7):
        _,J,H,_ = point(j)
        for e, pair in zip(layer(2),implicit_hessians(J,H)):
            for i,p in enumerate(pair):
                z = C[2*j+i][e]*(1 if e==(1,1) else 2)
                assert (z-p).l <= 0 <= (z-p).h
    selected = indices(4)[3:] + [(3,2),(2,3)]
    assert len(selected)==14
    def block(cols,r,s):
        return [[column[i+r,j+s]*comb(i+r,r)*comb(j+s,s)/(100**(i+j-2))
                 for column in cols] for i,j in selected]
    A = block(C,0,0)
    inv = inverse_rows(A)
    norm = ceil(max(sum(x.mag() for x in w) for w in inv),D)
    assert norm < 10**10
    # For terms of total order three the Taylor point can vary by row.
    contributions = []
    for degree in range(1,4):
        offsets = layer(degree)
        cols = T if degree == 3 else C
        bounds = [mult(block(cols,i,j),inv) for i,j in offsets]
        upper = max(sum(z.mag() for B in bounds for z in B[k])
                    for k in range(14))
        contributions.append(ceil(upper*10**15,D*10**(9*degree)))
    assert sum(contributions)<10**12
    return {"precision_bits":PREC,"derivative_rows":selected,
            "inverse_inf_norm_upper":norm,
            "inf_norm_contributions_1_2_remainder_times_1e15":contributions}


if __name__ == "__main__":
    import json
    print(json.dumps(check(),indent=2,sort_keys=True))
