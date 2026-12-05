"""Exact direct first-hit transfer, modular dyadic Schur circuit and Hankel witnesses."""
from argparse import ArgumentParser
from fractions import Fraction
from functools import reduce
from math import gcd
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
PRIME = 65537


def kernel(k, h):
    """Return integer numerator rows 8Q and 8b in oriented-residue coordinates."""
    size = 2**h
    threshold = k + h + 2
    states = []
    for d in range(1-threshold, threshold):
        for a in range(size):
            j = 0 if not a else h - ((a & -a).bit_length()-1)
            if 2*j-threshold+1 <= d:
                states.append((d, a))
    index = {state:i for i,state in enumerate(states)}
    rows, hits = [], []
    for d,a in states:
        step = 2**(h+k-d) if k < d <= threshold-2 else 0
        row = {}
        hit = 0
        for target, weight in [((d+1,a),1), ((d+1,(a+step)%size),1), ((d-1,a),2)]:
            if target in index:
                i = index[target]
                row[i] = row.get(i,0)+weight
            else:
                hit += weight
        rows.append(list(row.items()))
        hits.append(hit)
        assert sum(row.values()) + hit == 4
    assert len(states) == (2*k+5)*size-2
    return rows, hits, index[0,0]


def coefficients(rows, hits, initial, length):
    """a[n] = 8^n Pr(T=n), including the empty prefix."""
    out = [0]
    vector = hits
    for _ in range(length):
        out.append(vector[initial])
        vector = [sum(v*vector[j] for j,v in row) for row in rows]
    return out


def characteristic(rows):
    """Trace powers and Newton identities for the monic charpoly of 8Q."""
    size = len(rows)
    power = [[int(i==j) for j in range(size)] for i in range(size)]
    traces = [0]
    poly = [1]
    for n in range(1,size+1):
        updated = []
        for row in rows:
            new = [0]*size
            for j,w in row:
                new = [a+w*b for a,b in zip(new,power[j])]
            updated.append(new)
        power = updated
        traces.append(sum(power[i][i] for i in range(size)))
        value = -sum(poly[n-j]*traces[j] for j in range(1,n+1))
        assert value % n == 0
        poly.append(value//n)
    return poly


def primitive(poly):
    while poly and poly[0]==0:
        poly.pop(0)
    if not poly:
        return []
    content = reduce(gcd,poly)
    if poly[0]<0:
        content = -content
    return [v//content for v in poly]


def gcd_poly(left, right):
    while right:
        while len(left)>=len(right):
            common = gcd(left[0],right[0])
            a,b = right[0]//common,left[0]//common
            left = primitive([a*v-(b*right[i] if i<len(right) else 0)
                              for i,v in enumerate(left)])
        left,right = right,left
    return primitive(left)


def divide(poly, divisor):
    """Exact monic division in Z[t]."""
    assert divisor[0] == 1
    result = []
    for i in range(len(poly)-len(divisor)+1):
        c = poly[i]
        result.append(c)
        for j,v in enumerate(divisor):
            poly[i+j] -= c*v
    assert not any(poly)
    return result


def reduced(rows, values):
    d = characteristic(rows)
    degree = len(rows)
    n = [sum(d[i]*values[j-i] for i in range(j+1)) for j in range(1,degree+1)]
    while n and n[0]==0:
        n.pop(0)
    common = gcd_poly(d.copy(),n.copy())
    return divide(n,common),divide(d,common)


def horner(poly,x,p=None):
    value = 0
    for c in poly:
        value = value*x+c
        if p:
            value %= p
    return value


def schur(k,h,z,p=PRIME):
    """Top-down alias recursion and bottom-up reconstruction, field F_p."""
    M = 2**h
    R = k+h+2
    inv = lambda x: pow(x%p,-1,p)
    w = z*inv(4)%p
    root = pow(3,(p-1)//M,p)
    assert pow(root,M,p)==1 and (M==1 or pow(root,M//2,p)!=1)
    betas = {}
    gammas = {}
    n = M
    beta, gamma = [w]*M,1
    for d in range(R-1,-R,-1):
        n = 2**min(h,(d+R-1)//2)
        if d < R-1:
            m = len(beta)//n
            upper_size = len(beta)
            shift = 0 if d<=k else 2**(h+k-d)
            eigen = []
            for t in range(n):
                total = 0
                for l in range(m):
                    u = t+l*n
                    total += (1+pow(root,u*shift,p))*beta[u]
                eigen.append(w*inv(2*m)*total%p)
            assert upper_size in (n,2*n)
            gamma = (1+w*gamma)*inv(1-eigen[0])%p
            beta = [w*inv(1-a)%p for a in eigen]
        if d<=0:
            betas[d],gammas[d] = beta,gamma
    previous = None
    for d in range(1-R,1):
        b = betas[d]
        v = [0]*len(b)
        v[0] = len(b)*gammas[d]
        if previous is not None:
            v = [(x+y*previous[t%len(previous)])%p for t,(x,y) in enumerate(zip(v,b))]
        previous = v
    g = sum(previous)*inv(len(previous))%p
    return (1+(z*inv(2)-1)*g)%p


def determinant(seq, order, p=PRIME):
    matrix = [[seq[i+j]%p for j in range(order)] for i in range(order)]
    det = 1
    for col in range(order):
        pivot = next((j for j in range(col,order) if matrix[j][col]),None)
        if pivot is None:
            return 0
        if pivot!=col:
            det = -det
            matrix[col],matrix[pivot] = matrix[pivot],matrix[col]
        row = matrix[col]
        det = det*row[col]%p
        inv = pow(row[col],-1,p)
        for i in range(col+1,order):
            other = matrix[i]
            mult = other[col]*inv%p
            if mult:
                for j in range(col+1,order):
                    other[j] = (other[j]-mult*row[j])%p
    return det


def sample(k,h):
    rows,b,initial = kernel(k,h)
    S = len(rows)
    values = coefficients(rows,b,initial,5*S+5)
    R = k+h+2
    assert all(n%2==R%2 and n>=R for n,x in enumerate(values) if x)
    n,d = reduced(rows,values)
    rank = len(d)-1
    zero = next(i for i,c in enumerate(reversed(d)) if c)
    finite_degree = rank-zero
    assert finite_degree%2==0
    parity_order = finite_degree//2
    shifted = values[R+2*S::2]
    witnesses = [determinant(values[1:],rank),determinant(shifted,parity_order)]
    assert all(witnesses)
    tested, skipped = 0,0
    z = 0
    while tested < 2*S+1:
        z += 1
        t = 8*pow(z,-1,PRIME)%PRIME
        try:
            expected = horner(n,t,PRIME)*pow(horner(d,t,PRIME),-1,PRIME)%PRIME
            compiled = schur(k,h,z)
        except ValueError:  # a pole of the direct transfer or an intermediate Schur pivot
            skipped += 1
            continue
        assert compiled == expected
        tested += 1
    if h==0:
        assert (rank,parity_order) == (R,R//2)
    if h==1:
        m=R-1
        assert (rank,parity_order) == (4*m-1-m%2,2*m-1)
    return dict(k=k,h=h,R=R,active_states=S,min_linear_dimension=rank,
                finite_denominator_degree_y=parity_order,zero_multiplicity=zero,
                inherited_y_bound=(k+2)*2**h-1,
                hankel_determinant_mod_65537=witnesses[0],
                late_parity_hankel_determinant_mod_65537=witnesses[1],
                late_parity_start_n=R+2*S,schur_evaluation_points=tested,
                excluded_pivots_or_poles=skipped,
                z1_first_hit=str(Fraction(horner(n,8),horner(d,8))))


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    cases=[(k,h) for h,ks in [(0,[1,2,5]),(1,[1,2,3,6,12]),(2,[1,2,4,8]),(3,[1,2,4]),(4,[1])] for k in ks]
    result=[sample(k,h) for k,h in cases]
    if args.check:
        assert result == json.loads((HERE/'verification.json').read_text())
        print(f'PASS {len(result)} direct/Schur and exact Hankel certificates')
    else:
        print(json.dumps(result,indent=2))

if __name__=='__main__':
    main()
