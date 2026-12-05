"""Integer Newton certificates for every branch, then a separate raw integer-fibre oracle."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil, floor, prod
from functools import cache

EDGES = [(i,j) for i,j in combinations(range(6),2) if i//2 != j//2]
INDICES = (0,4,1,3,2,2)
GLOBAL = ('S','S','L','H','L','L')


@cache
def algebra(m):
    rows = {}
    for j in (1,2,3):
        d = 8*m*m-m-j
        a = Q(-j*m,m+j)
        b = Q((8-j)*m,m+j)
        low_fine = j+Q(j*(2*m+j),d)
        high_fine = j-Q((8-2*j)*m-j*j,d)
        rows[j] = {'L': (a,low_fine), 'H': (high_fine,b)}
    groups = [{ 'S': (Q(0),Q(0)) },{ 'S': (Q(4),Q(4)) }]+[rows[j] for j in INDICES[2:]]
    edge_data = {}
    for i,j in EDGES:
        if i == 0:
            optimum = rows[INDICES[j]]['L'][1]
            keys = ('S','L')
        elif i == 1:
            optimum = 4-rows[INDICES[j]]['H'][0]
            keys = ('S','H')
        elif i == 2:
            optimum = rows[2]['L'][1]-rows[1]['L'][0]
            keys = ('L','L')
        else:
            optimum = rows[2]['H'][1]-rows[3]['H'][0]
            keys = ('H','H')
        edge_data[i,j] = (keys,optimum)
    e = max(4, rows[3]['H'][1]) - rows[2]['L'][0]
    return groups,edge_data,e


def directed(x,y):
    return (x[1]-y[0],y[1]-x[0])


def comparisons(m):
    gs, tab, e = algebra(m)
    base, second = tab[0,3][1], tab[1,2][1]
    yield 'second strictly above 3', True, second-3
    yield 'winner minus second', True, base-second
    for edge,(choice,local) in tab.items():
        i,j=edge
        if edge not in ((0,3),(1,2)):
            yield f'other edge {edge} below 3', True, 3-local
        for k,z in enumerate(directed(gs[i][choice[0]],gs[j][choice[1]])):
            yield f'optimal upper {edge} {k}', False, local-z
        for pair in product(gs[i],gs[j]):
            if pair != choice:
                # Pick a fixed directed witness using M=16 (not a varying max).
                profile16, _, _ = algebra(16)
                witness = directed(profile16[i][pair[0]],profile16[j][pair[1]])
                k = int(witness[1] > witness[0])
                z = directed(gs[i][pair[0]],gs[j][pair[1]])[k]
                yield f'nonoptimal branch {edge} {pair} {k}', True, z-local
        for k,z in enumerate(directed(gs[i][GLOBAL[i]],gs[j][GLOBAL[j]])):
            # For M>=16 only B3 (high) against either C2 (low) is tight.
            # At M=8 the fixed 4 against either C2 (low) is tight instead.
            tight = edge in (((1,4),(1,5)) if m == 8 else ((3,4),(3,5))) and k==0
            yield f'global upper {edge} {k}', not tight, e-z
    # Lower constraints exclude every other assignment, including unequal copies of C2.
    for name,z in (('B1 high',gs[2]['H'][1]),('B3 low',4-gs[3]['L'][0]),
                   ('some C2 high',gs[4]['H'][1]-gs[2]['L'][0])):
        yield name, True, z-e


def common_den(m):
    return prod((m+j)*(8*m*m-m-j) for j in (1,2,3))


def newton_check():
    # For M>=16 each numerator after multiplication by common_den has degree <=9.
    # They are sums of bounded rational entries with denominators dividing common_den.
    table={}
    for m in range(16,26):
        for name,strict,z in comparisons(m):
            val=z*common_den(m)
            assert val.denominator == 1, name
            table.setdefault((name,strict),[]).append(int(val))
    counts={'strict':0,'weak':0,'zero':0}
    for (name,strict),values in table.items():
        assert len(values) == 10
        coeffs=[]
        while values:
            coeffs.append(values[0])
            values=[y-x for x,y in zip(values,values[1:])]
        assert (not strict or coeffs[0]>0) and min(coeffs)>=0, (name,coeffs)
        counts['strict' if strict else 'weak' if any(coeffs) else 'zero']+=1
    return counts


def epslarge(m):
    return Q(166*m*m+408*m+90,3*(m+3)*(m+2)*(8*m+1))


def algebra_checks(m):
    gs,tab,e=algebra(m)
    for name,strict,z in comparisons(m):
        assert z>0 if strict else z>=0, (name,m,z)
    for edge,(choice,v) in tab.items():
        i,j=edge
        costs={k:max(directed(gs[i][k[0]],gs[j][k[1]])) for k in product(gs[i],gs[j])}
        assert costs[choice]==v and [k for k,c in costs.items() if c==v]==[choice]
    r=tab[0,3][1];second=tab[1,2][1]
    assert r == Q(3*m*(8*m+1),8*m*m-m-3)
    assert r-second == Q(80*m*m+2*m-12,(8*m*m-m-1)*(8*m*m-m-3))
    if m>=16:
        assert e == Q(m*(7*m+16),(m+3)*(m+2))
        assert Q(7,3)-e/r == epslarge(m)
    return r,e


def raw_optimum(m):
    vertices=[((8*m,),m),((8*m,),m+4)]
    vertices.extend(((m+j,8*m*m-m-j),m*(m+j)) for j in (1,3,2,2))
    def val(k,w):
        return Q(8*m*k,w)-m
    def coords(ws,total,k):
        values=[val(k,ws[0]),val(total-k,ws[1])]
        return min(values),max(values)
    known=[(val(v,ws[0]),)*2 if len(ws)==1 else coords(ws,v,m//8) for ws,v in vertices]
    upper=max(max(directed(known[i],known[j])) for i,j in EDGES)
    assert upper<=12
    # Every coordinate in an improving witness is within upper of an adjacent
    # mean, all of which lie in [0,4]. Enumerate independently of the two branches.
    groups=[]
    for ws,total in vertices:
        if len(ws)==1:
            groups.append([((total,), (val(total,ws[0]),)*2)])
            continue
        w=ws[0];options=[]
        for k in range(ceil(Q(w*(m-upper),8*m)),floor(Q(w*(m+4+upper),8*m))+1):
            span=coords(ws,total,k)
            if -upper<=span[0]<=span[1]<=4+upper:
                options.append(((k,total-k),span))
        groups.append(options)
    local={edge:min(max(directed(x,y)) for (_,x),(_,y) in product(groups[edge[0]],groups[edge[1]]))
           for edge in EDGES}
    e=None; witnesses=[]
    for p in product(*groups):
        cost=max(max(directed(p[i][1],p[j][1])) for i,j in EDGES)
        if e is None or cost<e:
            e=cost;witnesses=[]
        if e==cost:
            witnesses.append(tuple(row for row,span in p))
    return local,e,witnesses


def main():
    cert=newton_check()
    ms=tuple(range(8,257,8))+(512,2048,8192,65536,8*10**12,8*10**50)
    for m in ms:
        r,e=algebra_checks(m)
        local,raw,choices=raw_optimum(m)
        _,tab,_=algebra(m)
        assert all(value==tab[key][1] for key,value in local.items()) and raw==e==algebra(m)[2]
        assert max(local.values())==r and len(choices)==1
        counts=tuple(row[0]-m//8 for row in choices[0][2:])
        assert counts==(0,1,0,0)
    # Numerator for comparison epsilon(M)>epsilon(M+8) has degree <=4.
    seq=[]
    for m in range(16,21):
        den=lambda t: 3*(t+3)*(t+2)*(8*t+1)
        z=(epslarge(m)-epslarge(m+8))*den(m)*den(m+8)
        assert z.denominator==1
        seq.append(int(z))
    signs=[]
    while seq:
        signs.append(seq[0])
        seq=[y-x for x,y in zip(seq,seq[1:])]
    assert min(signs)>0 and Q(7,3)-Q(1169,650)>epslarge(16)
    print('PASS',cert,'degree <=9 Newton sign identities; positive monotonicity coefficients',signs)
    print(f'{len(ms)} raw integer-fibre instances, {12*len(ms)} local optima, all global minimizers unique; largest M={ms[-1]}')
    for m in (8,16,32,256,65536):
        r,e=algebra_checks(m)
        print(m,r,e,Q(7,3)-e/r)


if __name__=='__main__':
    main()
