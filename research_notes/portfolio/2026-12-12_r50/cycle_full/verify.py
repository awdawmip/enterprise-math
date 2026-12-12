"""Exact finite checks for the #1162 full-response reconstruction theorem."""
import json
from fractions import Fraction as F
from math import isqrt, lcm

counts = {}


def count(name, n=1):
    counts[name] = counts.get(name, 0)+n


def positions(edge):
    """Centered coordinates times 2N, from positive edge resistances."""
    N = len(edge)
    assert all(v > 0 for v in edge)
    scale = F(2*N, sum(edge))
    data = [scale*sum(edge[:i]) for i in range(N)]
    center = sum(data)/N
    return [v-center for v in data]


def lengths(X):
    N = len(X)
    assert sum(X) == 0
    out = [F(y-x, 2*N) for x,y in zip(X, X[1:]+[X[0]+2*N])]
    assert min(out)>0 and sum(out)==1
    return out


def refine(edge, j, theta):
    return edge[:j]+[edge[j]*theta, edge[j]*(1-theta)]+edge[j+1:]


def direct(edge):
    """n^4 beta2 / 2, by the double-centered kernel and rooted cut forests."""
    n = len(edge)
    D = lcm(*(v.denominator for v in edge))
    e = [int(v*D) for v in edge]
    assert sum(e) == D and min(e)>0
    R = [0]*n
    area = q = tri = 0
    for i in range(n):
        distance = 0
        for j in range(i+1,n):
            distance += e[j-1]
            K = distance*(D-distance)
            area += 2*K*K
            R[i] += K
            R[j] += K
            q += e[i]*e[j]*(j-i)*(n+i-j)
            for k in range(j+1,n):
                tri += e[i]*e[j]*e[k]*(j-i)*(k-j)*(n+i-k)
    ans = n*n*area-2*n*sum(v*v for v in R)+sum(R)**2
    assert ans == 4*q*q-8*n*tri*D
    count('kernel_forest_comparisons')
    return F(ans,D**4)


def beta(edge):
    return 2*direct(edge)/len(edge)**4


def prefix(x):
    p = [F(0)]
    for a in x:
        p.append(p[-1]+a)
    return p


def ranks(N):
    return [2*i+1-N for i in range(N)]


def phi(X):
    N = len(X)
    n = N+1
    r = ranks(N)
    T = sum(v*v for v in X)
    L = sum(x*y for x,y in zip(r,X))
    M = sum(x*y*y for x,y in zip(r,X))
    return (N*(n+1)*T+F(n*T*T,2*N*N)+F(2*L*L,n)-2*M
            +sum(F(2*n,N)*(2*p+y)*y*y-(x*x-1)*y*y-8*p*p
                 for x,y,p in zip(r,X,prefix(X))))


def probe(X, J):
    """All five raw responses for each requested edge, compared with (4)-(7)."""
    N = len(X)
    n = N+1
    edge = lengths(X)
    x = [F(v,2*N) for v in X]
    r = ranks(N)
    p = prefix(x)
    T = sum(v*v for v in x)
    L = sum(a*b for a,b in zip(x,r))
    M = sum(a*a*b for a,b in zip(x,r))
    constant = F(n,2*N*N)*phi(X)
    rows = {}
    for j in J:
        i = j+1
        S = p[i]
        terms = (
            -2*L*S-2*N*S*S+n*sum(r[k]*x[k]**2 for k in range(i)),
            2*i*L+2*N*(2*i-N)*S-2*n*sum(N*x[k]**2+r[k]*x[k] for k in range(i)),
            -(N-1)*sum(r[:i])+2*N*(N+2)*S,
            -2*N*i)
        row = []
        for t in range(1,6):
            theta = F(t,6)
            y = x[j]+theta*edge[j]
            P0 = 4*N*N*y*y*(1+y)**2 +8*(n*N*T+L)*y*(1+y)-8*n*M*y+constant
            expect = P0+8*sum(a*y**u for u,a in enumerate(terms))
            value = direct(refine(edge,j,theta))
            assert value == expect
            row.append(value)
        a,b,c,d,e = row
        # Endpoints checked in the physical orientation, including the last edge.
        c4 = (a-4*b+6*c-4*d+e)*54
        c3 = (e-2*d+2*b-a)*18
        assert c4 == 4*N*N*edge[j]**4
        mid = x[j]+edge[j]/2
        assert c3 == 4*N*edge[j]**3*(4*N*mid-2*(2*i-N))
        rows[j] = row
        count('quartics')
    return rows


def pair(plus, minus, chosen, depth):
    """Check equality of the five leading coefficients (or first depth of them)."""
    assert plus != minus and chosen
    rows = probe(plus,chosen)
    other = probe(minus,chosen)
    difference = []
    for j in chosen:
        d = [a-b for a,b in zip(rows[j],other[j])]
        if depth == 4:
            assert len(set(d)) == 1 and d[0] != 0
            difference.append(d[0])
        elif depth == 3:
            assert len(set(a-b for a,b in zip(d,d[1:]))) == 1
        else:
            assert depth == 5 and not any(d)
    if depth == 4:
        assert len(set(difference)) == 1
    count('collisions_top_'+str(depth))
    return difference[:1]


def hidden_four(N,start):
    r = ranks(N)
    b = F(32*N,33*(N+1))
    out = []
    for sign in (-1,1):
        x = r[:]
        c = r[start]+3
        h = (-1,3,-3,1)
        for i in range(4):
            x[start+i] = c+b*(2*i-3+sign*F(h[i],4))
        out.append(x)
    return out


def two_triples(N,d):
    grid = list(range(-N+((d+N)%2),N,2))
    anchors = [0,d-2,d,d+2,N]
    value = [0]+[1-F(1,z-1) for z in anchors[1:4]]+[N]

    def base(z):
        if z<0:
            return -base(-z)
        for i,(a,b) in enumerate(zip(anchors,anchors[1:])):
            if a <= z <= b:
                return value[i]+(value[i+1]-value[i])*F(z-a,b-a)
        raise ValueError(z)

    A = [z+base(z) for z in anchors[1:4]]
    D = dict(zip(anchors[1:4],[A[2]-A[1],A[0]-A[2],A[1]-A[0]]))
    h = [D.get(abs(z),F(0)) for z in grid]
    Y = [base(z)-grid[0]+1-N for z in grid]
    t = min(lengths(Y))*2*N/(4*(1+max(abs(x) for x in h)))
    chosen = [j for j in range(N) if h[j]==h[(j+1)%N]==0]
    assert all(base(u)*u == u+base(u)-2 for u in anchors[1:4])
    plus,minus = ([y+sign*t*x for y,x in zip(Y,h)] for sign in (-1,1))
    assert beta(lengths(plus)) == beta(lengths(minus))
    pair(plus,minus,chosen,5)


def block_data(m,slot,varied):
    N = 4*m+1
    g = [4]*m
    g[slot] = 5
    n = N+1
    r = ranks(N)
    Y = list(map(F,r))
    H = [F(0)]*N
    spans = []
    chosen = []
    eta = F(0)
    shift = F(0)
    for j,width in enumerate(g):
        start = sum(g[:j])
        spans.append((start,start+width))
        chosen.append(start+width-1)
        if width == 5:
            u = start
            continue
        if varied:
            b = F(j+1,8*m*m)
            delta = F(1,8*m)
            d = 3+F(j,4*m)
        else:
            b = F(1,16*m)
            delta = F(0)
            d = 3
        center = r[start]+3
        Y[start:start+4] = [center+(1-b)*delta-d,center+(1+b)*delta-b,
                            center+(1+b)*delta+b,center+(1-b)*delta+d]
        H[start+1:start+3] = [-2/(1+b),2/(1+b)]
        eta += 4/(1+b)
        shift += 4*delta
    R = n-eta
    a,b = F(1,4),F(1,32)
    r1 = (5-R-b*R)/(a-b)
    r2 = R-r1
    y = (-shift-2*(r2*b-r1*a))/R
    q = (-shift-5*y)/2+a-b
    if not varied:
        assert R == 6+F(4*(m-1),16*m+1)
        assert y == (90-19*R)/(7*R)
    center = r[u]+4
    Y[u:u+5] = [center+y+q-3,center+y-2*a,center+y,center+y+2*b,center+y+q+3]
    H[u+1:u+4] = [-r1/2,(r1-r2)/2,r2/2]
    return Y,H,F(1,1024*m),spans,chosen


def sign_checks(Y,h,t,spans,chosen):
    """Independent evaluation before and after the regroupings (10)-(17)."""
    N = len(Y)
    n = N+1
    r = ranks(N)
    kap = F(2*n,N)
    assert sum(a*b for a,b in zip(r,h)) == n
    assert sum(Y) == sum(h) == 0
    for l,e in spans:
        assert sum(h[l:e]) == 0 and h[l]==h[e-1]==0
        assert sum((Y[i]+r[i])*h[i] for i in range(l,e)) == e-l
        assert sum(Y[i]*r[i]*h[i] for i in range(l,e)) == sum(Y[l:e])
    plus,minus = ([v+eps*t*w for v,w in zip(Y,h)] for eps in (1,-1))
    D = (phi(plus)-phi(minus))/(2*t)
    H = prefix(h)
    U = prefix(Y)
    T = sum(v*v for v in Y)
    L = sum(u*v for u,v in zip(r,Y))
    A = -2*N*(n+1)-F(2*n,N*N)*T+4*L
    D2 = (kap*sum((2*p+e)*e*e for p,e in zip(H,h))
          -F(2*n,N*N)*sum(e*e for e in h))
    s = [y-u for y,u in zip(Y,r)]
    Z = prefix(s)
    G = sum(x*x-y*y for x,y in zip(r,s))
    common = (-2*N*N-F(16*N,3)+F(4,3*N)-2*(1-F(1,N*N))*G
              -F(4,N*N)*sum(x*y for x,y in zip(r,s)))
    L11 = L15 = common
    t11 = Bstar = 0
    gap_sum = 0
    regular = []
    for l,e in spans:
        g = e-l
        c = l+e-N
        d = (Y[e-1]-Y[l])/2
        gap_sum += 2*d*(N-d)
        alpha = [r[i]-c for i in range(l,e)]
        total = sum(s[l:e])
        raw = (-kap*sum(p*p for p in s[l:e])+(4-F(4,N))*sum(a*b for a,b in zip(alpha,s[l:e]))
               -F(2,N)*sum(a*a for a in alpha))
        info = []
        for j in range(l+2,e-1):
            eta = -2*H[j]
            b = (Y[j]-Y[j-1])/2
            y = (Y[j]+Y[j-1])/2
            v = 2*j-N
            z = y-v
            w = eta*(1+b)
            nu = v-c
            info.append((j,b,eta))
            A += eta*(kap*(y*y+b*b+4*b*U[j])-4*v*y-2*v*v*b+8*U[j])
            t11 += eta*b*Z[j]
            raw += (kap*eta*(z*z+b*b)+8*w*(Z[j]-Z[l]-total/2)
                    +F(4,N)*eta*nu*z+F(2,N)*w*nu*nu)
        L11 += raw
        if g == 4:
            j,b,eta = info[0]
            gap = total/4
            assert d>b+2*b*abs(gap)
            value = (8+16*d-16*b+kap*(4*b*(1-b)*gap*gap-2*d*d+2*b*b*(1-b)/(1+b)))
            assert value == raw
            assert value-4*(1-F(1,N*N))*d*(N-d) <= 8+16*d-4*(N-F(1,N))*b-F(4*n,N*N)*d*d
            regular.append((j,eta*b))
        else:
            (j,a,r1),(k,b,r2) = info
            R = r1+r2
            Bstar = R-5
            y = Y[l+2]-c
            q = (Y[e-1]+Y[l])/2-Y[l+2]
            W = r2*b-r1*a
            assert 2*q == Bstar*y+2*W+2*(a-b)
            Zstar = (Z[j]+Z[k])/2
            value = (10+(6-F(2,N))*Bstar+24*d-8*(a+b)
                     -kap*(Bstar*y*y+2*q*q+2*d*d+2*Bstar*(a+b)+2*R*a*b+4*(a*a+b*b)))
            assert value == raw+F(4,N)*W*y
        L15 += value
    L11 += F(8,N)*t11
    L15 += F(8,N)*(sum(b*(Z[j]-Zstar) for j,b in regular)-Zstar)
    assert G>=gap_sum and Bstar==1+sum(b for j,b in regular)
    assert A == L11 == L15 and A<0 and D2<0
    assert D == A+t*t*D2 < 0
    diff = pair(plus,minus,chosen,4)[0]
    assert diff == D*t*n/(N*N)
    count('sign_identities')
    return dict(N=N,selection=chosen,scalar_difference=str(2*diff/n**4))


def minimum_counts(N):
    minimum = [N+1]*5
    for mask in range(1,1<<N):
        tags = [j for j in range(N) if (mask>>j)&1]
        g = [b-a for a,b in zip(tags,tags[1:]+[tags[0]+N])]
        q = [max(0,d-2) for d in g]
        all_five = max(q)<=3 and q.count(3)<=1
        rules = (len(tags)>=N-1,sum(q)<=1,max(q)<=2 and q.count(2)<=1,
                 all_five and (3 not in q or min(q)<2),all_five)
        for i,ok in enumerate(rules):
            if ok:
                minimum[i] = min(minimum[i],len(tags))
    assert minimum == [N-1,N//2,(N+1)//3,(N+3)//4,(N+2)//4]
    count('nonempty_subsets',(1<<N)-1)
    return minimum


def rational_sqrt(x):
    x = F(x)
    if x < 0:
        return None
    root = F(isqrt(x.numerator),isqrt(x.denominator))
    return root if root*root == x else None


def interpolate(ys,values):
    result = [F(0)]*5
    for i,y in enumerate(ys):
        p = [values[i]]
        for j,z in enumerate(ys):
            if i != j:
                p = [(a-z*b)/(y-z) for a,b in zip([0]+p,p+[0])]
        result = [x+v for x,v in zip(result,p)]
    return result


def quadratic(a,b,c):
    if a == 0:
        assert b != 0
        return [-c/b]
    d = rational_sqrt(b*b-4*a*c)
    assert d is not None
    return list({(-b+d)/(2*a),(-b-d)/(2*a)})


def decode_rational(N,beta_rows):
    """Exact decoder on the rational fast branches of recover.md, cut at N-1."""
    n = N+1
    J = sorted(beta_rows)
    assert J[-1] == N-1
    r = ranks(N)
    X = [None]*N
    poly = {}
    for j in J:
        row = [n**4*v/2 for v in beta_rows[j]]
        a,b,c,d,e = row
        i = j+1
        ell = rational_sqrt(rational_sqrt((a-4*b+6*c-4*d+e)*54/(4*N*N)))
        midpoint = ((e-2*d+2*b-a)*18/(4*N*ell**3)+2*(2*i-N))/(4*N)
        X[j] = midpoint-ell/2
        X[i%N] = midpoint+ell/2-int(i==N)
        points = [X[j]+F(k,6)*ell for k in range(1,6)]
        poly[i] = interpolate(points,row)
        if i == N:
            poly[0] = interpolate([x-1 for x in points],row)
    p = F(0)
    candidates = None
    blocks = []
    for l,e in zip([0]+[j+1 for j in J], [j+1 for j in J]):
        g = e-l
        D0,D1,D2 = [(poly[e][j]-poly[l][j])/8 for j in range(3)]
        S = (D2+(N-1)*sum(r[l:e]))/(2*N*(N+2))
        A = (4*N*g*p+2*N*(2*e-N)*S-D1)/(2*n)
        M = (D0+4*N*p*S+2*N*S*S)/n
        slope,ms = F(g,n),2*S/n
        p += S
        s = S
        for i in {l,e-1}:
            s -= X[i]
            A -= N*X[i]*X[i]+r[i]*X[i]
            M -= r[i]*X[i]*X[i]
        if g <= 3:
            if g == 3:
                X[l+1] = s
                A -= N*s*s+r[l+1]*s
            candidates = [-A/slope]
            continue
        center = F(r[l]+r[e-1],2)
        mu = s/(g-2)
        blocks.append((l,g,center,mu,A,M,slope,ms))
        if g == 4 and candidates is None:
            coef = 2*mu-center/N
            h = M-center*A/N+2*center**2*mu/N
            k = ms-center*slope/N
            if coef:
                v,w = h/coef,k/coef
                candidates = quadratic(N*w*w/2,N*w*v+w-slope,
                                       N*v*v/2+v+2*N*mu**2+2*center*mu-A)
            elif k:
                candidates = [-h/k]
    if candidates is None:
        return None  # General radical elimination is outside this demonstration.
    out = []
    count('fast_candidates',len(candidates))
    for L in candidates:
        Y = X[:]
        for l,g,center,mu,A,M,slope,ms in sorted(blocks,key=lambda row:row[1]):
            if g == 4:
                z = rational_sqrt(1+2*N*(A+slope*L-2*N*mu**2-2*center*mu))
                if z is None or z<=1:
                    break
                d = (z-1)/N
                Y[l+1:l+3] = [mu-d/2,mu+d/2]
            else:
                assert g == 5
                L3 = L-sum(t*v for t,v in zip(r,Y) if v is not None)
                d = (L3-3*center*mu)/2
                if d<=0:
                    break
                w = (M+ms*L-center*(A+slope*L-L3)/N)/(2*d)
                Y[l+1:l+4] = [(w-d)/2,3*mu-w,(w+d)/2]
        else:
            if sum(Y) or any(v>=w for v,w in zip(Y,Y[1:]+[Y[0]+1])):
                continue
            edge = lengths([2*N*v for v in Y])
            if all(beta(refine(edge,j,F(k+1,6))) == v
                   for j,row in beta_rows.items() for k,v in enumerate(row)):
                out.append(edge)
    assert len(out) == 1
    count('fast_decodes')
    return out[0]


def decoder_checks():
    for N in range(3,23):
        if N == 5:
            continue
        for g in (3,4):
            m = (N+g-2)//g
            J = [g*j-1 for j in range(1,m)]+[N-1]
            for s in (1,2):
                raw = [3+(s*i*i+2*i+3*s)%31 for i in range(N)]
                edge = [F(v,sum(raw)) for v in raw]
                rows = {j:[beta(refine(edge,j,F(k,6))) for k in range(1,6)] for j in J}
                decoded = decode_rational(N,rows)
                assert decoded == edge
                for j,t in ((0,F(2,9)),(N-1,F(7,15))):
                    edge = refine(edge,j,t)
                    decoded = refine(decoded,j,t)
                    assert beta(decoded) == beta(edge)


def main():
    decoder_checks()
    # Direct checks at unequal lengths and all cuts, including wrap-around.
    for N in range(3,17):
        for j in (1,2,3):
            edge = [2+(i*i+7*i*j+5*j*j)%23 for i in range(N)]
            probe(positions(edge),range(N))
    for N in range(5,18):
        x = ranks(N)
        for tri in (True,False):
            if not tri and N<8:
                continue
            h = [0]*N
            if tri:
                h[1:4] = [1,-2,1]
            else:
                h[1:3],h[5:7] = [-1,1],[1,-1]
            pair([v+F(w,10) for v,w in zip(x,h)],[v-F(w,10) for v,w in zip(x,h)],
                 [j for j in range(N) if h[j]==h[(j+1)%N]==0],3)
    for N in range(6,17):
        for start in sorted({1,(N-4)//2,N-5}):
            x,y = hidden_four(N,start)
            pair(x,y,[j for j in range(N) if not start-1<=j<=start+3],5)
    for N in range(10,21):
        for d in range(5,N//2+1):
            two_triples(N,d)
    scalar = []
    for m in range(1,7):
        for slot in range(m):
            for varied in (False, True):
                out = sign_checks(*block_data(m,slot,varied))
                if not varied and slot==0 and m<=3:
                    scalar.append(out)
    x,y = map(lengths,hidden_four(6,1))
    assert [924*z for z in x] == [209,64,224,64,209,154]
    assert [924*z for z in y] == [177,192,32,192,177,154]
    rows = []
    for stage in range(3):
        rows.append([str(beta(x)),str(beta(y))])
        if stage<2:
            j,theta = [(5,F(2,7)),(0,F(3,11))][stage]
            x,y = refine(x,j,theta),refine(y,j,theta)
    assert [a==b for a,b in rows] == [False,True,False]
    table = [minimum_counts(N) for N in range(3,15)]
    return dict(counts=counts,constant_shift=scalar,beta_steps=rows,
                minimal_selections_N3_to_14=table)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    print(json.dumps(main(),indent=2,sort_keys=True))
