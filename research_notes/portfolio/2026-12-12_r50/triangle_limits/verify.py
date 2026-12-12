"""Exact finite checks for triangle_limits. Python 3.10+, standard library."""
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod
import json


def check(test):
    if not test:
        raise ValueError("finite certificate failed")


# Coordinates (x,y) stand for (x,sqrt(3)*y). Physical dual vectors
# have an extra factor d, primal vectors d*sqrt(3); d^2*sqrt(3)=2.
def dot(u,v):
    return u[0]*v[0]+3*u[1]*v[1]


def act(A,u):
    return tuple(a*u[0]+b*u[1] for a,b in A)


def det(A):
    return A[0][0]*A[1][1]-A[0][1]*A[1][0]


def inverse(A):
    (a,b),(c,d) = A
    t = det(A)
    check(t>0)
    return ((d/t,-b/t),(-c/t,a/t))


def u(i,j):
    return (F(2*i+j,2),F(j,2))


def p(i,j):
    x,y = u(i,j)
    return (-y,x/3)


DIRECTIONS = [(1,0),(0,1),(-1,1)]
MASKS = list(product((0,1),repeat=3))


def masks():
    out = {}
    tested = 0
    for beta in MASKS:
        r,s,t = [1-2*b for b in beta]
        K = ((F(r),F(s-t)),(F(s-t,3),F(2*s+2*t-r,3)))
        frob = K[0][0]**2+K[1][1]**2+2*K[0][1]*K[1][0]
        check(frob<9)
        for i,j in DIRECTIONS:
            z = u(i,j)
            check(dot(z,z)==1)
            check(dot(z,act(K,z))==1-2*beta[DIRECTIONS.index((i,j))])
        label = "".join(map(str,beta))
        out[label] = {"Frobenius_squared":str(frob),"selected_mass":2*sum(beta)}
        for eps in (F(1,100),F(1,1000),F(11**4,100*2**110)):
            M = tuple(tuple(int(i==j)+eps*K[i][j] for j in range(2)) for i in range(2))
            A = inverse(M)
            U = [act(M,u(*v)) for v in DIRECTIONS]
            P = [act(A,p(*v)) for v in DIRECTIONS]
            pairing = tuple(tuple(2*dot(x,y) for y in U[:2]) for x in P[:2])
            check(pairing==((0,1),(-1,0)) and det(pairing)==1)
            check((1-3*eps)**2<=det(M)<=(1+3*eps)**2)
            count = close = 0
            for i,j in product(range(-5,6),repeat=2):
                if i==0 and j==0:
                    continue
                tested += 1
                q = i*i+i*j+j*j
                check(dot(u(i,j),u(i,j))==3*dot(p(i,j),p(i,j))==q)
                y,x = act(M,u(i,j)),act(A,p(i,j))
                a,b = dot(y,y),3*dot(x,x)
                check(a>=q*(1-3*eps)**2 and b>=q/(1+3*eps)**2)
                check(b>F(97,100)**2)
                if q==1:
                    count += 1
                    direction = (i,j) if (i,j) in DIRECTIONS else (-i,-j)
                    mark = beta[DIRECTIONS.index(direction)]
                    if mark:
                        check(a<(1-eps/2)**2)
                        close += 1
                    else:
                        check(a>(1+eps/2)**2)
                    check(max(0,1-b)**2<=36*eps**2)
                else:
                    check(q>=3 and a>F(9,4) and b>F(9,4))
            check(count==6 and close==2*sum(beta))
            # On one block, affine correction must restore ideal primal edges.
            center = (F(17,3),F(-5,7))
            def undo(v):
                return tuple(z+c for z,c in zip(act(M,tuple(x-c for x,c in zip(v,center))),center))
            origin = undo((F(0),F(0)))
            for v,index in zip(P,DIRECTIONS):
                check(tuple(x-y for x,y in zip(undo(v),origin))==p(*index))
            if eps==F(1,1000):
                out[label]["density_at_epsilon_0.001"] = str(det(M))
    return {"masks":out,"nonzero_vectors":tested}


def selection():
    ps = (F(1,7),F(2,5),F(3,4))
    dist = [prod(q if b else 1-q for b,q in zip(beta,ps)) for beta in MASKS]
    check(sum(dist)==1 and all(x>0 for x in dist))
    check(tuple(sum(w*beta[j] for w,beta in zip(dist,MASKS)) for j in range(3))==ps)
    check(sum(2*sum(beta)*w for w,beta in zip(dist,MASKS))==2*sum(ps))
    return dist,{"pair_probabilities":list(map(str,ps)),"eight_weights":list(map(str,dist)),
                 "selected_mass":str(2*sum(ps))}


def layers(dist):
    # Radial first-circle mass for three disk cuts. The pi factor cancels.
    target = sum(2*sum(beta)*w for w,beta in zip(dist,MASKS))
    partials = [sum(dist[:j+1]) for j in range(len(dist))]
    out = []
    for n in range(100,120):
        l = n-99
        k,w = l*l,F(2**n,l*l)
        g,eps = F(2**n,l**5),F(l**4,100*2**n)
        check(k*w==2**n and k%l==0 and w>=32)
        check(w/g==l**3 and eps*g==F(1,100*l))
        check(F(l**3,2**n)/eps==F(100,l))
        marks = []
        for i in range(l):
            y = F(2*i+1,2*l)
            idx = next(j for j,x in enumerate(partials) if x>=y)
            marks.append(2*sum(MASKS[idx]))
        prefix = []
        value = F(0)
        for j in range(k):
            value += marks[j%l]-target
            prefix.append(value)
        bound = max(map(abs,prefix))
        variation = sum(abs(2*sum(x)-2*sum(y)) for x,y in zip(MASKS,MASKS[1:]))
        check(bound<=variation*(k//l)+6*l)
        error = []
        for fraction in (F(1,3),F(7,10),F(1)):
            stop = (1+fraction)*2**n
            areas = []
            for j in range(k):
                a = min(stop,2**n+j*w)
                b = min(stop,2**n+(j+1)*w)
                areas.append(b*b-a*a)
            check(sum(areas)==stop**2-4**n)
            diffs = [x-y for x,y in zip(areas,areas[1:]+[0])]
            direct = sum(a*(marks[j%l]-target) for j,a in enumerate(areas))
            by_parts = sum(s*d for s,d in zip(prefix,diffs))
            check(direct==by_parts and abs(direct)<=bound*sum(map(abs,diffs)))
            check(sum(map(abs,diffs))<=8*(2**n)*w)
            error.append(str(direct/sum(areas)))
        out.append({"n":n,"rings":k,"group":l,"max_prefix":str(bound),
                    "disk_weighted_error":error})
    return out


def fourthroot(q):
    return isqrt(isqrt(q.numerator//q.denominator))


def strip_counts():
    # L=k^3, eps=1/k, s^2=1-eps. The lattice point (h,j) is
    # (s*d*h/2,s*d*sqrt(3)*j/2) with h and j of equal parity.
    out = []
    for k in (3,4,5,6,7):
        L = k**3
        t = 1-F(1,k)
        w = fourthroot(12*t*t*L**4)
        J = fourthroot(4*L**4/(3*t*t))
        check(w**4<=12*t*t*L**4<(w+1)**4)
        check(3*t*t*J**4<=4*L**4<3*t*t*(J+1)**4)
        Z = {(h,j) for j in range(J+1) for h in range(j%2,w+1,2)}
        offsets = [(2,0),(-2,0),(1,1),(1,-1),(-1,1),(-1,-1)]
        edges = sum((h+u0,j+v0) in Z for h,j in Z for u0,v0 in offsets)
        check(edges==2*(len(Z)-J-1+J*w))
        check(3*t>1 and abs(len(Z)-L*L)<=3*L and 0<=6*len(Z)-edges<=12*L)
        out.append({"k":k,"L":L,"N":len(Z),"oriented_edges":edges,"P":str(F(edges,k*k))})
    return out


def main():
    dist,law = selection()
    out = {"dual":masks(),"example":law,"layers":layers(dist),"strip":strip_counts()}
    print(json.dumps(out,indent=2,sort_keys=True))


if __name__=="__main__":
    main()
