"""Independent audit for R44 labelled endpoint-rank caches. Python standard library."""
from bisect import bisect_left
from collections import Counter
import csv
import gzip
import hashlib
import io
import json
from math import isqrt, prod
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
M = 225
INPUTS = (77,91,119,217)
PERIODS = (15,225,75,45)
ORIGINS = tuple(isqrt(n-1)+1 for n in INPUTS)
COUNT_SHA = 'a4996ad0d82cf5e7eeaf4d906040502a0dd1b459de34738be7ee773e2e206545'
OLD_SHA = '6effade2a63c84f39a4a91e6b5606c0b04134026e18b1bde20a1457796ac43d4'
OLD_PROJECTION = '90d9807dd74394473d92ba2a126fb8704d0ba6b610ee4bc7b1903dbe153a0bd6'
COST_FIELDS = ('generation','method','cache','query_resident_bits','cold_setup',
               'warm_setup','query_stream','repeat_stream','cold_total')


def table(path):
    opener = gzip.open if path.suffix=='.gz' else open
    with opener(path, 'rt', encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def windows():
    return [((43*j*j+19*j+7)%M, 1+(71*j+11)%M) for j in range(257)]


def recover_ranks():
    """Compute absolute and frozen ranks by independent counts of integer positions."""
    ws = windows()
    ends = sorted({t for a,l in ws for t in (a,a+l)})
    assert (len(ends),ends[0],ends[-1]) == (104,1,431)
    data = {}
    for n,T,c in zip(INPUTS,PERIODS,ORIGINS):
        marks = {x for x in range(M) if any((x*x-y*y-n)%M==0 for y in range(M))}
        # A separate sum from frozen t=0 is the truth for every 0 <= t <= 449.
        frozen = [sum((c+j)%M in marks for j in range(t)) for t in range(450)]
        absolute = [0]
        for y in range(449+c):
            absolute.append(absolute[-1] + (y%M in marks))
        origin = absolute[c]
        k = frozen[T]
        assert frozen[0]==0 and len(marks)==frozen[M]
        assert next(d for d in range(1,M+1) if M%d==0 and
                    all(((x+d)%M in marks)==(x in marks) for x in range(M))) == T
        for t,v in enumerate(frozen):
            assert v == absolute[c+t]-origin
            q,r=divmod(t,T)
            assert v == q*k+frozen[r]
            if t:
                assert v-frozen[t-1] == int((t-1+c)%M in marks)
        data[n]=dict(T=T,c=c,marks=marks,origin=origin,absolute=absolute,F=frozen,K=k)
    assert [data[n]['origin'] for n in INPUTS] == [1,0,1,1]
    assert [data[n]['F'][19] for n in INPUTS] == [3,1,2,2]
    assert [data[n]['F'][449] for n in INPUTS] == [60,28,42,40]
    assert [data[n]['F'][431] for n in INPUTS] == [57,28,41,38]
    groups = Counter(len({data[n]['F'][t] for n in INPUTS}) for t in ends)
    assert groups=={2:5,3:26,4:73} and sum(i*v for i,v in groups.items())==380
    return ws,ends,data


def check_counts(ws,data):
    out=io.StringIO()
    writer=csv.writer(out,lineterminator='\n')
    writer.writerow(['j','start','length',*(f'N{n}' for n in INPUTS)])
    for j,(a,l) in enumerate(ws):
        answers=[]
        for n in INPUTS:
            v=data[n]
            count=sum((v['c']+t)%M in v['marks'] for t in range(a,a+l))
            assert count==v['F'][a+l]-v['F'][a]
            answers.append(count)
        writer.writerow([j,a,l,*answers])
    raw=out.getvalue().encode()
    assert hashlib.sha256(raw).hexdigest()==COUNT_SHA
    if (ROOT/'counts.csv').is_file():
        assert raw==(ROOT/'counts.csv').read_bytes()


def check_window_anchors(ws,ends,data):
    # Differences alone ignore one constant per connected component.
    edges={(a,a+l) for a,l in ws}
    assert len(edges)==225
    # Every incidence row sums to zero over Q. Rank 103 mod 2 certifies
    # a nonzero 103-minor over Q, attaining that upper bound.
    index={t:i for i,t in enumerate(ends)}
    pivots={}
    for a,b in sorted(edges):
        row=(1<<index[a]) ^ (1<<index[b])
        while row:
            pivot=row.bit_length()-1
            if pivot not in pivots:
                pivots[pivot]=row
                break
            row^=pivots[pivot]
    assert len(pivots)==len(ends)-1==103 and len(INPUTS)*len(pivots)==412
    assert [data[n]['F'][1] for n in INPUTS]==[1,1,0,0]
    for n in INPUTS:
        v=data[n]
        adjacency={t:[] for t in ends}
        for a,b in edges:
            delta=sum((v['c']+t)%M in v['marks'] for t in range(a,b))
            adjacency[a].append((b,delta))
            adjacency[b].append((a,-delta))
        known={1:int(v['c']%M in v['marks'])}
        todo=[1]
        while todo:
            a=todo.pop()
            for b,delta in adjacency[a]:
                value=known[a]+delta
                if b in known:
                    assert known[b]==value
                else:
                    known[b]=value
                    todo.append(b)
        assert len(known)==104 and all(v['F'][t]==rank for t,rank in known.items())


def marker_class(ends,data):
    """Number of possible observed profiles for arbitrary T-periodic weight-K bit rows."""
    counts=[]
    for n in INPUTS:
        T,K=data[n]['T'],data[n]['K']
        stops=sorted({0,T}|{t%T for t in ends})
        coeff=[1]+[0]*K
        for a,b in zip(stops,stops[1:]):
            # Each gap contributes an integer number of ones from 0 to b-a.
            coeff=[sum(coeff[max(0,k-(b-a)):k+1]) for k in range(K+1)]
        counts.append(coeff[K])
    assert counts==[50,5456004800095615,11097929,10698]
    assert (prod(counts)-1).bit_length()==95


def check_frontier(rows,name,axes):
    points=[tuple(int(r[k]) for k in axes) for r in rows]
    coordinates=sorted({b for a,b,c in points})
    best=[float('inf')]*(1+len(coordinates))
    front=set()
    # Equal triples are processed once; no equal-cost row can dominate its peer.
    for a,b,c in sorted(set(points)):
        idx=bisect_left(coordinates,b)+1
        pos=idx
        limit=float('inf')
        while pos:
            limit=min(limit,best[pos])
            pos-=pos&-pos
        if c < limit:
            front.add((a,b,c))
        while idx<len(best):
            best[idx]=min(best[idx],c)
            idx+=idx&-idx
    assert all(int(r[name])==int(p in front) for r,p in zip(rows,points)), name


def archive_projection(rows):
    def project(rs):
        return sorted(tuple(r[k] for k in COST_FIELDS) for r in rs)
    old=[r for r in rows if r['generation']!='44']
    canonical=project(old)
    assert len(canonical)==1200
    assert hashlib.sha256(json.dumps(canonical,separators=(',',':')).encode()).hexdigest()==OLD_PROJECTION
    custom=os.environ.get('R43_FACTOR_DIR')
    dirs=[Path(custom)] if custom else [
        ROOT.parents[1]/name/'factor' for name in ('2026-12-05_r43','portfolio-r43')]
    path=next((p/'costs.csv.gz' for p in dirs if (p/'costs.csv.gz').is_file()),None)
    if custom and path is None:
        raise FileNotFoundError(f'No R43 costs.csv.gz at {custom}')
    if path:
        assert hashlib.sha256(path.read_bytes()).hexdigest()==OLD_SHA
        assert project(table(path))==canonical

def check_tables(ends,data):
    labelled=table(ROOT/'ranks.csv.gz')
    assert [int(r['t']) for r in labelled]==list(range(450))
    active=set(ends)
    for row in labelled:
        t=int(row['t'])
        assert int(row['used'])==int(t in active)
        for n in INPUTS:
            label=data[n]
            assert int(row[f'absolute_{n}'])==label['absolute'][label['c']+t]
            assert int(row[f'rank_{n}'])==label['F'][t]

    ledger=table(ROOT/'costs.csv.gz')
    archive_projection(ledger)
    assert len({(r['generation'],r['method'],r['cache']) for r in ledger})==len(ledger)
    old_methods={r['method'] for r in ledger if r['generation']!='44'}
    new=[r for r in ledger if r['generation']=='44']
    assert len(ledger)==2010 and len(old_methods)==20
    assert {r['method'] for r in new}==old_methods|{'public-sweep'}
    policies=('online','known-direct','known-ordinal','known-sorted','domain')
    packs=('banked','row')
    expected={(m,'/'.join((backend,policy,pack))) for m in old_methods
              for backend in ('native','full-key','low225','radix15')
              for policy in policies for pack in packs}
    expected.update(('public-sweep','/'.join(('sweep',policy,pack)))
                    for policy in policies for pack in packs)
    assert {(r['method'],r['cache']) for r in new}==expected
    assert all(int(r['cold_setup'])+int(r['query_stream'])==int(r['cold_total']) for r in ledger)
    for flag,axes in (
        ('pareto_cold',('query_resident_bits','cold_setup','query_stream')),
        ('pareto_warm',('query_resident_bits','warm_setup','query_stream')),
        ('pareto_repeat',('query_resident_bits','cold_total','repeat_stream'))):
        check_frontier(ledger,flag,axes)
    frontier=ROOT/'frontier.csv'
    if frontier.is_file():
        summary=table(frontier)
        fields=list(summary[0])
        flags=('pareto_cold','pareto_warm','pareto_repeat')
        expected=[r for r in ledger if any(int(r[k]) for k in flags)]
        assert sorted(tuple(r[k] for k in fields) for r in expected)==sorted(
            tuple(r[k] for k in fields) for r in summary)
    actual_cost(ledger,data)
    return len(ledger)


def actual_cost(ledger,data):
    def row(method,cache):
        item,=(r for r in ledger if r['method']==method and r['cache']==cache)
        return item

    def scan(n,x,length):
        # Count modular carries from the actual square and the odd difference.
        # Each step pays for QR read, count add, two adds and two guards.
        wraps=sum(((k*k-n)%225)+((2*k+1)%225)>=225 for k in range(x,x+length))
        wraps+=(((2*x+1)%225)+2*length)//225
        return 56*length+9*wraps

    # Public-only sweep, full 450-row cache. One row transfer costs 9 address
    # bits and the four payload widths. Each input starts an absolute producer
    # and a separate frozen-coordinate verifier.
    widths=[v['F'][449].bit_length() for v in data.values()]
    transfer=9+sum(widths)
    cache_cost=48+450*transfer
    scan_start=2*9**2+9+2*9
    for n,c,w in zip(INPUTS,ORIGINS,widths):
        cache_cost+=8+scan_start+scan(n,c,225)+18+2*(10-w)+8
        # Absolute-origin measurement, then 450 producer requests.
        cache_cost+=scan_start+10+4+scan(n,0,c+449)+450*(9+10+4+9)
        # Independent forward comparison against all 450 returned ranks.
        cache_cost+=scan_start+scan(n,c,449)+450*10
    public=8+2*3*9**2+3*9+1+2*9+2*9**2+8+(10+10+2+3+4+9)
    base=sum(public+37*c+10+12 for c in ORIGINS)
    wheel=17+2*225*9+scan(0,0,224)-18*224
    query=19650+48+4*(8+9)+257*(4*24+9+2*transfer+4*9)
    assert (cache_cost,base,wheel,query)==(367098,4745,13587,72451)
    sweep=row('public-sweep','sweep/domain/row')
    expected=dict(cache_setup=cache_cost,base_setup=base,shared_setup=wheel,
                  warm_setup=base+cache_cost,cold_setup=base+cache_cost+wheel,
                  query_stream=query,repeat_stream=query,cold_total=base+cache_cost+wheel+query,
                  query_resident_bits=48+450*sum(widths))
    assert all(int(sweep[k])==v for k,v in expected.items())
    # A domain-native banked load carries four independent addresses and bank
    # tags; one row load carries a single address. Packing alone changes costs.
    extra=4*(2+9)+sum(widths)-transfer
    packed=row('full-P','native/domain/row')
    banked=row('full-P','native/domain/banked')
    assert int(packed['query_stream'])==query
    assert int(banked['query_stream'])-query==514*extra==17990
    assert int(banked['cold_setup'])-int(packed['cold_setup'])==450*extra==15750


def main():
    ws,ends,data=recover_ranks()
    check_counts(ws,data)
    check_window_anchors(ws,ends,data)
    marker_class(ends,data)
    count=check_tables(ends,data)
    print(f'Independent audit passed: 1800 full-domain ranks, 416 used labels, '
          f'1028 answers, incidence rank 103 per input, {count} cost rows and three frontiers.')


if __name__=='__main__':
    main()
