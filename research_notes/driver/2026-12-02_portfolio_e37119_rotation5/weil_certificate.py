"""Complete endpoint certificate. Requires python-flint 0.9.0."""
from fractions import Fraction
from math import prod
from time import monotonic
import argparse
from flint import acb, arb, arb_mat, ctx

args = argparse.ArgumentParser()
args.add_argument("--repeat", action="store_true", help="72 nodes and 512-bit precision")
args.add_argument("--witness", action="store_true", help="test the T=200 odd lower surrogate")
args = args.parse_args()
ctx.prec = 512 if args.repeat else 448
ctx.threads = 4
order = 72 if args.repeat else 64
cutoff = 200 if args.witness else 240
degrees = 44 if args.witness else 300
head = degrees // 2
L = arb(5).log() / 2
pi = arb.pi()
half = arb(1) / 2
comb = [(arb(n).log(), 2*arb(p).log()/arb(n).sqrt()) for n,p in [(2,2),(3,3),(4,2)]]
beta = (cutoff/(2*pi)).log() - arb(1)/cutoff - sum(c for ell,c in comb)
assert arb(4)/5 < L < arb(81)/100 and half < beta < 1
assert sum(c for ell,c in comb) < 3 and arb(4).log() < arb(14)/10
assert (arb(56)/10).exp() < 300 and (2*L).sqrt()*(4*L).exp() < 34
scale = [(2*L*(2*n+1)).sqrt() for n in range(degrees)]
phase = [(-1)**(n//2) for n in range(degrees)]

def fourier_column(t, crosscheck=False):
    x = L*t
    prefactor = (pi/(2*x)).sqrt()
    values = [None]*(degrees+1)
    values[degrees] = prefactor*x.bessel_j(degrees+half)
    values[degrees-1] = prefactor*x.bessel_j(degrees-half)
    for n in range(degrees-1,0,-1):
        values[n-1] = (2*n+1)*values[n]/x - values[n+1]
    if crosscheck:
        for n in (0,1,10,degrees//2,degrees-2):
            assert values[n].overlaps(prefactor*x.bessel_j(n+half))
    return [phase[n]*scale[n]*values[n] for n in range(degrees)]

x = L/2
pole = [scale[n]*(pi/(2*x)).sqrt()*x.bessel_i(n+half) for n in range(degrees)]
heads = [arb_mat(head,head), arb_mat(head,head)]
for parity in (0,1):
    for i in range(head):
        for j in range(head):
            heads[parity][i,j] = ((beta if i==j else 0)
                + (-2 if parity else 2)*pole[2*i+parity]*pole[2*j+parity])

nodes = [arb.legendre_p_root(order,k,weight=True) for k in range(order)]
edges = [arb(k)/8 for k in range(33)] + list(range(5,21)) + list(range(24,cutoff+1,4))
assert edges[0] == 0 and edges[-1] == cutoff
start = monotonic()
for panel,(lo,hi) in enumerate(zip(edges,edges[1:])):
    center,width = (arb(lo)+hi)/2,(arb(hi)-lo)/2
    vectors = [arb_mat(head,order),arb_mat(head,order)]
    weighted = [arb_mat(head,order),arb_mat(head,order)]
    for j,(node,weight) in enumerate(nodes):
        t = center + width*node
        symbol = (acb(arb(1)/4,t/2).digamma().real - pi.log() - beta
                  - sum(c*(t*ell).cos() for ell,c in comb))
        multiplier = symbol*width*weight/pi
        column = fourier_column(t, panel in (0,31,32,47,48,len(edges)-2) and j==0)
        for n,value in enumerate(column):
            parity,i = n%2,n//2
            vectors[parity][i,j] = value
            weighted[parity][i,j] = value*multiplier
    for parity in (0,1):
        heads[parity] += weighted[parity]*vectors[parity].transpose()

entry_error = 4*arb(cutoff)*2000000/arb(2)**(2*order)
shift = arb(1)/10**19
if args.witness:
    # Unit-normalized Rayleigh quotient, using a fixed dimension-20 odd leading block.
    m=19
    odd=heads[1]
    principal=arb_mat(m,m)
    rhs=arb_mat(m,1)
    for i in range(m):
        rhs[i,0]=-odd[i,m].mid()
        for j in range(m):
            principal[i,j]=odd[i,j].mid()-(shift if i==j else 0)
    sol=principal.solve(rhs).mid()
    candidate=[sol[i,0] for i in range(m)]+[arb(1)]
    rq=sum(odd[i,j]*candidate[i]*candidate[j] for i in range(m+1) for j in range(m+1))
    rq/=sum(z*z for z in candidate)
    print("odd upper at T=200",rq+(m+1)*entry_error)
    assert rq+(m+1)*entry_error < -arb(8)/10**18
else:
    for parity,A in enumerate(heads):
        factor = arb_mat(head,head)
        for i in range(head):
            for j in range(i+1):
                y = (A[i,j].mid()-(shift if i==j else 0)
                     - sum((factor[i,k]*factor[j,k] for k in range(j)),arb(0))).mid()
                if i==j: assert y>0
                factor[i,j] = (y.sqrt() if i==j else y/factor[j,j]).mid()
        discrepancy = A-factor*factor.transpose()
        residual = max(sum(abs(discrepancy[i,j]-(shift if i==j else 0))
                           for j in range(head)).upper() for i in range(head))
        floor = shift - residual - head*entry_error
        print("parity",parity,"row norm",residual,"head floor",floor)
        assert floor > arb(9)/10**20
    n,z=degrees,195
    u=(2*n+1)*(2*n+3)
    S=Fraction(2*(2*n+1)*z**(2*n)*u, prod(range(1,2*n+2,2))**2*(u-z**2))
    assert S < Fraction(947,10**38)
    assert Fraction(1,2)-1047*S > Fraction(1,4)
    assert 180000*S < Fraction(2,10**30)
    assert Fraction(9,10**20)-180000*S > Fraction(8,10**20)
print("nodes",order*(len(edges)-1),"entry error",entry_error,"seconds",round(monotonic()-start,2))
