"""PREFIX-1203 exact certificate replay. Parent inputs: PREFIX-1202 evidence directory."""
from advance1202 import *
import diagnose1202 as d
qstar=6533699649344164250772752658400717306060207814008925842177323405687996078476220195495147013706224328642594093441655266430533
Tstar=F(1328028395146,10**6)
S=(2,8,9,10,11,12)
# LLL supplies a proposal only: chart() checks integer inverse and enum() exhausts it.
def cover(T,Q):
    P,J=polygon(F(T));V,W=chart(J)
    active=[(x,y,z) for x,y,z in J if any(x*p+y*q==z for p,q in P)]
    rows,box=enum(P,J,V,W,Q,2);other,b2=enum(P,active,V,W,Q,1)
    assert rows==other and box==b2 and len(rows)==len(set(rows))
    assert all(0<q<=Q for q,p,h in rows)
    return [z for z in rows if gcd(*z)==1],len(rows)
rows,total=cover(10**6,10**124)
assert total==len(rows)==7
wide,count=cover(10**7,10**125)
assert count==4907 and len(wide)==4087 and wide[0][0]==qstar
smaller=[z for z in rows if z[0]<qstar];assert len(smaller)==1
q,p,h=smaller[0]
assert any((x*p+y*h-s*q)*Tstar**2>q*(ca+cb*Tstar) for x,y,s,ca,cb in Jall)
permanent=[z for z in wide if z[0]<=10**124];assert len(permanent)==3
# Floating LP is a witness proposer only. Validate every exact witness independently.
def witness(T,lines,point=F(1),radial=F(1)):
    d.e=[x*(point if i<2 else radial) for i,x in enumerate(e)]
    d.U=C+[[d.e[i] if i==j else 0 for i in range(15)] for j in range(15)]
    scale=[[x/(2*T*T) for x in a],[x/(2*T) for x in b]] if T else []
    cols=d.U+scale;center=[m[i]+sum(c[i] for c in scale) for i in range(15)]
    records=d.solve(T,lines)
    for rec,line in zip(records,lines):
        q,p,h=line;assert rec['line']==list(line)
        tgt=[aa*(F(p,q)-r)+bb*(F(h,q)-u)-cc for aa,bb,cc in zip(A,B,center)]
        if rec['kind']=='feasible':
            z=list(map(F,rec['z']));assert len(z)==len(cols) and 1-max(map(abs,z))==F(rec['slack'])>0
            assert all(sum(c[i]*w for c,w in zip(cols,z))==tgt[i] for i in range(15))
        else:
            assert rec['kind']=='excluded';n=rec['normal'];ratio=abs(dot(n,tgt))/sum(abs(dot(n,c)) for c in cols)
            assert ratio==F(rec['ratio'])>1
    return records
# solve() returns input line as list, but accepts tuples as input.
P=witness(F(0),[list(z) for z in permanent]);assert all(z['kind']=='feasible' for z in P)
assert min(F(z['slack']) for z in P)>F(3562,10000)
P100=witness(F(0),[list(z) for z in permanent],point=F(1,100));assert all(z['kind']=='feasible' for z in P100)
T=F(10**6);R=witness(T,[list(z) for z in rows],radial=F(1,10));assert all(z['kind']=='excluded' for z in R)
scale=[[x/(2*T*T) for x in a],[x/(2*T) for x in b]];center=[m[i]+sum(c[i] for c in scale) for i in range(15)]
weights=[]
for rec in R:
    q,p,h=rec['line'];n=rec['normal'];tgt=[aa*(F(p,q)-r)+bb*(F(h,q)-u)-cc for aa,bb,cc in zip(A,B,center)]
    w=[abs(n[i])*e[i] for i in range(15)]
    gap=sum(abs(dot(n,c)) for c in C+scale)+sum(w)-abs(dot(n,tgt))
    weights.append((w,gap))
    assert F(852,1000)*sum(w[i] for i in S)>gap
# Minimality is only for these seven fixed normals, uniform 1/10 factor, and unchanged other rows.
for k in range(6):
    assert not any(all(F(9,10)*sum(w[i] for i in s)>gap for w,gap in weights) for s in combinations(range(2,15),k))
assert [s for s in combinations(range(2,15),6) if all(F(9,10)*sum(w[i] for i in s)>gap for w,gap in weights)]==[S]
cap=min(1-gap/sum(w[i] for i in S) for w,gap in weights)
assert F(148,1000)<cap<F(149,1000)
print('PASS: narrow and wide coverage, qstar threshold, 3 permanent witnesses, 3 point-only witnesses, 7 radial dual certificates, selective budget',float(cap),flush=True)
