"""Finite checks of W59A history observers. Only exact CWM ports and integer certificates."""
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as F
from hashlib import sha256
from io import StringIO
from itertools import permutations, product
import json
from pathlib import Path
import runpy
import sys


ROOT = Path(__file__).resolve().parents[4]
PRIOR = ROOT/"research_notes/portable_direct/20261118_fair_queue_6b0fba/seventeenth/normalization_check.py"
assert sha256(PRIOR.read_bytes()).hexdigest() == "bec9daf9110e512aa85ea69000a9d9e5e987161fad81ac48a0c0b2e4ac8d43df"
source = runpy.run_path(str(PRIOR))
files = source["FILES"]
if not __debug__:
    raise RuntimeError("Use Python with assertions enabled")
for path, pin in files.values():
    assert sha256((ROOT/path).read_bytes()).hexdigest() == pin
with redirect_stdout(StringIO()):
    frame = runpy.run_path(str(ROOT/files["frame"][0]))
path = runpy.run_path(str(ROOT/files["signed_path"][0]))
R, step = frame["R"], frame["F"]
sys.path.insert(0,str(ROOT/"src"))
from enterprise_math import brc_weighted as brc
assert Path(brc.__file__).resolve()==ROOT/files["cwm"][0]
ZERO = (brc.CWM_ZERO,brc.CWM_ZERO)
ONE = (brc.CWM_ONE,brc.CWM_ZERO)
counts = Counter()


def term(x):
    if x==0:
        return ZERO
    counts["cwm_edge"]+=1
    g=brc.cwm_edge(abs(x))
    return (g,brc.CWM_ZERO) if x>0 else (brc.CWM_ZERO,g)


def add(x,y):
    counts["cwm_recoalesce"]+=2
    return (brc.cwm_recoalesce(x[0],y[0]),brc.cwm_recoalesce(x[1],y[1]))


def mul(x,y):
    # Signs are endpoint labels. The propagated CWM masses are positive.
    if x==ZERO or y==ZERO:
        return ZERO
    counts["cwm_propagate"]+=4
    return add((brc.cwm_propagate(x[0],y[0]),brc.cwm_propagate(x[0],y[1])),
               (brc.cwm_propagate(x[1],y[1]),brc.cwm_propagate(x[1],y[0])))


def value(x):
    return x[0].total-x[1].total


def scaled(x,factor):
    return mul(x,term(factor))


def source_orbit(initial):
    history=source["token_history"](initial,6,R)
    ports=source["typed_corners"](history)
    assert len(ports)==39
    axis={t:[] for t in range(3)}
    complete=[]
    state=(initial,0)
    for i,(k,mode,marks) in enumerate(history):
        assert k==i//2 and (mode=="out")==bool(i%2)
        row=[]
        for t,p,q,u,v in marks:
            assert state[0][t]==p and R(state[0])[t]==q
            assert ports[i,t][2]==u and ports[i+1,t][2]==v
            move=source["minus"](v,u)
            signed=-p if mode=="in" else q
            assert move==source["vector"](signed)
            assert path["shortest_event_count"](move)==1
            axis[t].append(signed)
            row.append(signed)
        complete.append(tuple(row))
        state=step(state)
    assert state==(initial,0)
    for t,word in axis.items():
        i,j,k=[abs(initial[(t+z)%3]) for z in range(3)]
        assert list(map(abs,word))==[i,j,j,k,k,i]*2
        assert Counter(word)==Counter({a:2 for s in initial for a in (s,-s)})
    return history,complete


def chain(weights):
    n=len(weights)-1
    matrix={}
    for r,w in enumerate(weights):
        block=term(w)
        for i,sign_i in ((r,-1),(r+1,1)):
            for j,sign_j in ((r,-1),(r+1,1)):
                if 1<=i<=n and 1<=j<=n:
                    x=block if sign_i==sign_j else block[::-1]
                    matrix[i,j]=add(matrix.get((i,j),ZERO),x)
    return matrix


def matrix_product(a,b):
    score={}
    for (i,k),x in a.items():
        for (l,j),y in b.items():
            if k==l:
                score[i,j]=add(score.get((i,j),ZERO),mul(x,y))
    return score


def compressed(history,rule,offset,m):
    arms=[]
    for t in range(3):
        w=[rule[abs(history[(offset+i)%12][t])-1] for i in range(m)]
        arms.append(chain(w))
    powers=arms
    result=[]
    for k in (1,2,3):
        state={}
        for arm in powers:
            for ij,x in arm.items():
                state[ij]=add(state.get(ij,ZERO),x)
        numeric={ij:value(x)/3 for ij,x in state.items()}
        result.append((numeric,state))
        if k!=3:
            powers=[matrix_product(a,b) for a,b in zip(powers,arms)]
    return result


def polynomial_product(x,y):
    z=[ZERO]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            z[i+j]=add(z[i+j],mul(a,b))
    return z


def polynomial_add(x,y):
    z=[ZERO]*max(len(x),len(y))
    for t in (x,y):
        for j,a in enumerate(t):
            z[j]=add(z[j],a)
    return z


def period_trace(weights):
    # Propagate the two actual scalar columns of the signed readout transfer.
    t=([ONE],[ZERO],[ZERO],[ONE])
    for w in weights:
        a,b,c,d=t
        inv=[term(1/F(w))]
        z=[ZERO,term(-1)]
        u=polynomial_add(c,polynomial_product(z,a))
        v=polynomial_add(d,polynomial_product(z,b))
        t=(polynomial_add(a,polynomial_product(inv,u)),
           polynomial_add(b,polynomial_product(inv,v)),u,v)
    a,b,c,d=t
    det=polynomial_add(polynomial_product(a,d),
                       [x[::-1] for x in polynomial_product(b,c)])
    assert list(map(value,det))==[1]+[0]*(len(det)-1)
    return list(map(value,polynomial_add(a,d))),list(map(value,b))


def positive_definite(weights,numer,denominator):
    # Integer Sylvester recurrence for (D^T W D - numer/denominator I)*denominator.
    # Each w is a Fraction whose denominator divides denominator.
    prev,cur=ZERO,ONE
    w=[int(v*denominator) for v in weights]
    assert all(a==b*denominator for a,b in zip(w,weights))
    for i in range(1,len(w)):
        counts["principal_minors"]+=1
        v=add(mul(cur,term(w[i-1]+w[i]-numer)),mul(prev,term(-w[i-1]**2)))
        if value(v)<=0:
            return False
        prev,cur=cur,v
    return True


def interval(weights):
    den=3<<36
    low,high=0,4*den
    assert positive_definite(weights,low,den) and not positive_definite(weights,high,den)
    while low+1<high:
        mid=(low+high)//2
        if positive_definite(weights,mid,den):
            low=mid
        else:
            high=mid
    return low,high


def harmonic(w):
    s=ZERO
    for x in w:
        s=add(s,term(1/F(x)))
    return len(w)/value(s)


def native_cases():
    frames=frame["frames"]
    original=source["native_checks"](frames,R,step,path)
    assert original["C12_orbits"]==160
    seen=set()
    for start in frames:
        history,states=source_orbit(start)
        seen.add(tuple(states))
    assert len(seen)==960
    return original


def moment_checks():
    _,states=source_orbit((1,-2,3))
    w=tuple(F(x,3) for x in (1,4,4))
    u=tuple(F(x,3) for x in (2,2,5))
    assert harmonic(w)==F(2,3) and harmonic(u)==F(5,6)
    tests=0
    for offset in range(6):
        for m in range(2,15):
            x,y=compressed(states,w,offset,m),compressed(states,u,offset,m)
            assert x[0][0]==y[0][0]=={ij:value(v) for ij,v in chain([1]*m).items()}
            assert x[1][0]==y[1][0]
            assert x[1][0][1,1]>4 if m==2 else x[1][0][1,1]>5
            tests+=1
    pair=[]
    for v in [w,u]:
        z=compressed(states,v,0,2)
        pair.append(dict(weights=v,h=harmonic(v),one_window=[p[0][1,1] for p in z],
                         dominant=z[0][1][1,1][0].dominant))
    assert [z["one_window"] for z in pair]==[[2,F(38,9),F(254,27)],[2,F(38,9),F(250,27)]]
    # Same first full CWM (including counts, dominant mass), different harmonic means.
    low=(1,3,4)
    high=(2,2,4)
    assert harmonic(low)==F(36,19) and harmonic(high)==F(12,5)
    for m in range(2,14):
        x,y=compressed(states,low,0,m),compressed(states,high,0,m)
        assert x[0]==y[0] and x[1][0]!=y[1][0]
    # A 3-edge window detects orientation for distinct weights.
    sample=(1,2,4)
    for a,b,c in permutations(sample):
        m3=compressed(states,(a,b,c),0,3)[2][0]
        assert m3[2,2]==F(sum(13*y**3+x*y*y for x,y in [(a,b),(b,c),(c,a)]),3)
        rev=compressed(states,(a,c,b),0,3)[2][0]
        assert m3[2,2]!=rev[2,2]
    return dict(signed_moves=states,cut_pairs=tests,extreme=pair,
                equal_first_CWM=dict(pair=[low,high],h=[harmonic(low),harmonic(high)]),
                orientation_tests=6)


def scalar_certificates():
    _,states=source_orbit((1,-2,3))
    traces=[]
    finite=[]
    for name,rule in [("uniform",(1,1,1)),
                      ("lower",tuple(F(x,3) for x in (1,4,4))),
                      ("upper",tuple(F(x,3) for x in (2,2,5)))]:
        words=[[F(rule[abs(states[i][t])-1]) for i in range(6)] for t in range(3)]
        trace=None
        for w in words:
            d,b=period_trace(w)
            # A signed rational transfer and the independent continuant determinant.
            if trace is not None:
                assert trace==d
            assert d[0]==2 and d[1]==-36/harmonic(w)
            assert b[0]==6/harmonic(w)
            trace=d
            for lam in (0,1,2,3,4,5,6):
                prev,cur=ZERO,ONE
                for j in range(1,6):
                    prev,cur=cur,add(scaled(cur,w[j-1]+w[j]-lam),scaled(prev,-w[j-1]**2))
                prod=ONE
                for q in w:
                    prod=scaled(prod,q)
                x=ZERO
                for k in reversed(b):
                    x=add(scaled(x,lam),term(k))
                assert value(cur)==value(mul(x,prod))
        traces.append(dict(case=name,word=words[0],trace=trace,effective=harmonic(words[0])))
        for m in (6,12,15,24,32,60):
            brackets=[interval([word[i%6] for i in range(m)]) for word in words]
            if m%6==0 and m>=12:
                assert len(set(brackets))==1
            finite.append(dict(case=name,M=m,token_min=brackets,minimum=min(brackets)))
    for m in (6,12,15,24,32,60):
        selected=[v["minimum"] for v in finite if v["M"]==m]
        assert selected[1][1]<selected[2][0] and selected[2][1]<selected[0][0]
    return dict(transfer=traces,common_denominator=3<<36,finite=finite)


def marked_frames():
    triples=[(1,2,3),(1,2,4),(1,5,6),(2,5,6),(3,4,5),(3,4,6)]
    det=source["det_signed_permutations"]([[int(i in t) for i in range(1,7)] for t in triples])
    assert det==9
    signed={i:F(20+i,7) for j in range(1,7) for i in (j,-j)}
    mat=[]
    records=[]
    for a,b,c in triples:
        _,moves=source_orbit((a,b,-c))
        observed=[]
        for layer in moves:
            vals=ZERO
            for x in layer:
                vals=add(vals,term(signed[x]))
            assert vals[0].count==3 and vals[1].count==0
            # Recover signed sums from the CWM mass, normalized per token.
            observed.append(value(vals)/3)
            mat.append([F(int(i in layer),3) for j in range(1,7) for i in (j,-j)])
        records.extend(observed)
        target=harmonic([signed[i] for i in (a,-a,b,-b,c,-c)])
        assert all(harmonic([signed[layer[t]] for layer in moves])==target for t in range(3))
    augmented=[row+[v] for row,v in zip(mat,records)]
    for j in range(12):
        pos=next(i for i in range(j,len(augmented)) if augmented[i][j])
        augmented[j],augmented[pos]=augmented[pos],augmented[j]
        augmented[j]=[x/augmented[j][j] for x in augmented[j]]
        for i in range(len(augmented)):
            if i!=j and augmented[i][j]:
                augmented[i]=[x-augmented[i][j]*y for x,y in zip(augmented[i],augmented[j])]
    restored=[row[-1] for row in augmented[:12]]
    assert restored==list(signed.values()) and all(not any(row) for row in augmented[12:])
    return dict(triples=triples,determinant=det,rank=12,recovered=restored)


def main():
    output=dict(source_pins={path:pin for path,pin in files.values()},
                original=native_cases(),moments=moment_checks(),
                transfer=scalar_certificates(),full_axis=marked_frames(),calls=counts)
    print(json.dumps(output,sort_keys=True,indent=2,default=str))


if __name__=="__main__":
    main()
