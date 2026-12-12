"""Generate the paired, preregistered summaries and elapsed times from fixed.cc."""
import json
from math import comb, log, sqrt, prod, log2, gcd
from pathlib import Path
from statistics import mean, median
import runpy
import sys

base=runpy.run_path(str(Path(__file__).with_name("readout.py")))
widths, rows, SIZE, SCALES, hit, divisors, exact_digest = (
    base[k] for k in "widths rows SIZE SCALES hit divisors exact_digest".split())
assert SIZE==512 and len(SCALES)==6
NTEST=2*5*len(SCALES)
EPS=sqrt(log(2*NTEST/.05)/(2*SIZE))


def bracket(a):
    # At fixed P=0.30, exact two-sided union bounds over 60 marginal classifiers.
    masses=[comb(SIZE,j)*3**j*7**(SIZE-j) for j in range(SIZE+1)]
    i=next((j for j,n in enumerate(a) if sum(masses[:n+1])*40*NTEST>10**SIZE),None)
    k=next((j for j,n in enumerate(a) if sum(masses[n:])*40*NTEST<=10**SIZE),None)
    return i,k


def thresholds(a):
    lower=next((j for j,n in enumerate(a) if n/SIZE+EPS>=.3),None)
    upper=next((j for j,n in enumerate(a) if n/SIZE-EPS>=.3),None)
    out=[]
    for z in (.2,.3,.4):
        j=next((i for i,n in enumerate(a) if n/SIZE>=z),None)
        w=None if not j else j-1+(z*SIZE-a[j-1])/(a[j]-a[j-1])
        out.append((j,w))
    return (lower,upper),bracket(a),out


def slope(xs, ys):
    if any(y is None for y in ys):
        return None
    m=mean(xs)
    return sum(y*(x-m) for x,y in zip(xs,ys))/sum((x-m)**2 for x in xs)


def trend(t,px):
    boxes=[]
    for method in (0,1):
        box=[x[method] for x in t]
        bounds=[]
        for high in (0,1):
            y=[]
            for i,(l,r) in enumerate(box):
                v=(r if (i>2)==high else l)
                y.append(None if v is None else i+v)
            bounds.append(slope(range(6),y))
        boxes.append((box,bounds))
    fit=[]
    for level in range(3):
        z=[x[2][level] for x in t]
        y=[[None if p[k] is None else i+p[k] for i,p in enumerate(z)] for k in (0,1)]
        fit.append(([p[0] for p in z],slope(range(6),y[0]),slope(range(6),y[1]),slope(px,y[1])))
    return dict(hoeffding=boxes[0],exact30=boxes[1],fitted_20_30_40=fit)


def power_ops(n,r,s):
    # Count exact GMP squares, digit reductions, seed-shift residue additions.
    d=divisors(r)
    slots={1:1,2:1,3:2,5:4,6:2,10:4,15:6,30:6}
    phi={1:1,2:1,3:2,5:4,6:2,10:4,15:8,30:8}
    q=gcd
    return [n.bit_length()-1, r*(n.bit_length()-1), r*(n.bit_count()-1)*(1+(s!=1)),
            r, r*len(d)-sum(d),sum(d),sum((j-j//q(j,30)*phi[q(j,30)])*slots[q(j,30)] for j in d),
            sum(d)+r]


def measured(a):
    return [sum(a), median(a), sorted(a)[(95*len(a)-1)//100]]


def report(data):
    exact=dict(digest=exact_digest(data),n=SIZE,epsilon=EPS,scales={},fitted={})
    timing={}
    t={1:[],2:[]}
    px=[]
    for b in SCALES:
        rs=widths(b)
        z=[(u,v) for u,v in data if u['b']==b]
        assert len(z)==SIZE
        samples=[u for u,v in z]
        logs=mean(log2(u['p']) for u in samples)
        px.append(logs)
        entry=exact['scales'][b]=dict(widths=rs,p_geo=2**logs,
            distinct=len({u['N'] for u in samples}),seeds={})
        tm=timing[b]={}
        for alg in ('rho','fer'):
            vals=[u[alg] for u in samples]
            entry[alg]=dict(ok=sum(bool(v[0]) for v in vals),
                            ops=[measured(list(w)) for w in list(zip(*vals))[1:]])
            tm[alg]=measured([v[alg] for u,v in z])
        for s in (1,2,3):
            obs=[u['seeds'][s] for u in samples]
            h=[]
            for j,r in enumerate(rs):
                # Label by presence in fine, proper, cyclotomic, respectively.
                counts=[0]*8
                cells=[0]*3
                for a,hot,_ in obs:
                    counts[sum(1<<i for i,num in enumerate(a[j][:3]) if num)] += 1
                    for k in range(3):
                        cells[k]+=a[j][k]
                n=[sum(v for i,v in enumerate(counts) if i & mask) for mask in (1,3,7)]
                h.append((n,counts,cells))
            if s==1:
                for fam in (1,2):
                    t[fam].append(thresholds([row[0][fam] for row in h[:5]]))
            pos=[]
            for near in (True,False):
                subset=[(a,hot) for u,(a,hot,_) in zip(samples,obs) if (u['q']-u['p']<=256)==near]
                pos.append([len(subset),sum(bool(a[-1][0]) for a,y in subset),
                            sum(a[-1][0] for a,y in subset)]+
                           [sum(bool(y[j]) for a,y in subset) for j in range(4)])
            ops=[power_ops(u['N'],rs[2],s) for u in samples]
            entry['seeds'][s]=dict(h=h,pos=pos,ops=list(map(sum,zip(*ops))))
            tm[str(s)]=[measured(list(w)) for w in zip(*(v[s] for u,v in z))]
    for fam in (1,2):
        exact['fitted']['DC'[fam-1]]=trend(t[fam],px)
    return exact,timing


if __name__=='__main__':
    if len(sys.argv)!=2:
        raise SystemExit('run report.py /path/to/raw')
    tables=report(list(rows(sys.argv[1])))
    for name,tab in zip(('summary.json','timing.json'),tables):
        s=json.dumps(tab,ensure_ascii=False,separators=(',',':'),allow_nan=False)
        # One record per scale and seed in the released compact table.
        s=s.replace('{"widths"', '\n{"widths"').replace('{"h"', '\n{"h"')
        Path(name).write_text(s+'\n')
        print(name, len(s)+1)
