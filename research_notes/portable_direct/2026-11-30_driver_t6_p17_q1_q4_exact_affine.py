from fractions import Fraction as F
from itertools import combinations
import json
U=[[47,44,-50,30,-3,1,2,18,-9,-5,0,10,-5,6,-4,-2],[76,87,-16,-2,-18,17,-13,13,-3,10,12,4,-11,-4,-3,-1],[-89,-26,23,10,-3,8,13,13,7,-8,-16,11,1,3,-13,-4],[-139,-1,31,52,7,17,0,-2,12,-21,-10,2,-1,0,-1,-1],[116,7,-33,10,-26,8,-7,21,-4,16,-14,4,-1,-11,-9,-4],[0,22,-14,3,-28,-18,-10,3,1,0,-9,15,3,-11,-9,-2],[28,-65,2,-35,-18,9,16,15,4,-3,-5,-5,-3,-13,1,-1],[188,51,-20,23,24,27,-14,4,0,1,-6,2,4,-1,1,6],[64,15,12,-1,-8,-1,-14,12,-1,-9,-21,-4,-4,3,-8,5],[86,24,24,19,-48,11,0,7,-7,10,4,15,5,1,1,-4],[48,-10,41,0,-16,-32,22,19,-21,1,-4,-5,-1,-5,1,0],[187,-8,-3,31,-1,29,-3,-26,-2,-7,9,-4,0,14,0,4],[143,-36,-7,11,18,-30,-20,8,-16,-11,7,-10,-2,-7,-4,-1],[95,117,-48,0,14,-18,15,2,-12,0,4,-9,2,0,-6,-7],[-56,-48,2,-5,-30,9,-12,36,-2,11,1,-3,4,-4,-9,6],[179,-20,26,-4,2,-24,7,-8,20,-4,9,14,1,7,3,0]]
B=2331; M=17**6; w=[17*s-1 for s in range(1,17)]
def inverse(A, modulus=None):
    n=len(A); A=[list(map(F,row))+[F(i==j) for j in range(n)] for i,row in enumerate(A)] if modulus is None else [row[:]+[int(i==j) for j in range(n)] for i,row in enumerate(A)]
    det=1
    for i in range(n):
        j=next(j for j in range(i,n) if (A[j][i] if modulus is None else A[j][i]%17))
        if i!=j: A[i],A[j]=A[j],A[i];det=-det
        p=A[i][i];det*=p
        A[i]=[x/p for x in A[i]] if modulus is None else [x*pow(p,-1,modulus)%modulus for x in A[i]]
        for j in range(n):
            if j==i:continue
            p=A[j][i];A[j]=[x-p*y for x,y in zip(A[j],A[i])] if modulus is None else [(x-p*y)%modulus for x,y in zip(A[j],A[i])]
    return [row[n:] for row in A],det
I,det=inverse(U);assert abs(det)==17**21
for k in range(1,7):
    m=17**k
    assert all(sum(a*pow(s,-k,m) for s,a in enumerate(row,1))%m==0 for row in U)
G=[[sum(a*b*c*c for a,b,c in zip(u,v,w)) for v in U] for u in U];D=[];mu=[[F(0)]*16 for _ in U]
for i in range(16):
    for j in range(i):mu[i][j]=(G[i][j]-sum(mu[i][k]*mu[j][k]*D[k] for k in range(j)))/D[j]
    D.append(F(G[i][i])-sum(mu[i][k]**2*D[k] for k in range(i)))
assert min(D)>2*B*B
Z,_=inverse([[pow(s,-k,M) for s in range(1,7)] for k in range(1,7)],M)
C={}
for a in range(18,85):
    if a%17==0:continue
    t=[pow(a,-k,M) for k in range(1,7)]
    u=[sum(z*v for z,v in zip(row,t))%M for row in Z]+[0]*10
    C[a]=[sum(u[i]*I[i][j] for i in range(16))%1 for j in range(16)]
    assert all(sum(u[s-1]*pow(s,-k,M) for s in range(1,17))%M==t[k-1] for k in range(1,7))
def gen(q,lo=18,cost=0):
    if not q:yield ();return
    for a in range(lo,17*(q+1)):
        if a%17 and cost+17*a-1<=B:
            for v in gen(q-a//17,a,cost+17*a-1):yield (a,)+v
R=[list(gen(q)) for q in range(5)]
assert list(map(len,R))==[1,16,152,1088,6460]
def solve(A,Bb):
    m=sum(17*a-1 for a in A);n=sum(17*a-1 for a in Bb);rad=(B-m)**2+(B-n)**2
    c=[(sum((C[a][j] for a in Bb),F(0))-sum((C[a][j] for a in A),F(0)))%1 for j in range(16)]
    z=[F(0)]*16;nodes=0;leaves=[]
    def go(i,spent):
        nonlocal nodes
        if i<0:
            u=[sum(z[j]*U[j][s] for j in range(16)) for s in range(16)];assert all(a.denominator==1 for a in u);u=list(map(int,u))
            for k in range(1,7):
                mod=17**k;assert (sum(v*pow(s,-k,mod) for s,v in enumerate(u,1))+sum(pow(a,-k,mod) for a in A)-sum(pow(a,-k,mod) for a in Bb))%mod==0
            assert spent==sum((a*b)**2 for a,b in zip(u,w)); p=m+sum(max(x,0)*y for x,y in zip(u,w));q=n+sum(max(-x,0)*y for x,y in zip(u,w));leaves.append({'A':A,'B':Bb,'u':u,'mass':[p,q],'admissible':max(p,q)<=B});return
        nodes+=1; h=c[i]+sum(z[j]*mu[j][i] for j in range(i+1,16)); f=(-h).__floor__()
        for t in (f,f+1):
            new=spent+D[i]*(h+t)**2
            if new<=rad:z[i]=c[i]+t;go(i-1,new)
    go(15,F(0));return nodes,leaves
if __name__=='__main__':
    import sys
    for Q in map(int,sys.argv[1:] or ['1','2']):
        for a in range(Q//2+1):
            b=Q-a;count=nodes=0;leaves=[]
            pairs=combinations(R[a],2) if a==b else ((x,y) for x in R[a] for y in R[b])
            for x,y in pairs:
                if set(x)&set(y):continue
                count+=1;n,l=solve(x,y);nodes+=n;leaves+=l
            print(json.dumps({'split':[a,b],'pairs':count,'nodes':nodes,'leaves':leaves}),flush=True)
