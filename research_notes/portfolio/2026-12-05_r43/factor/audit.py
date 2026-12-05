"""Independent base-15 audit for four public inputs and all frozen R43 layouts."""
from bisect import bisect_left
from collections import Counter, defaultdict
import csv
import hashlib
import gzip
import json
import io
from math import isqrt
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
M = 225
N = (77, 91, 119, 217)
C = tuple(isqrt(n-1)+1 for n in N)
D = (15, 45, 75, 225)
LAYOUTS = tuple(f'{kind}-{fmt}' for kind in ('full','fold') for fmt in
                ('P','2','4','8','16','range','tight','byte')) + ('flat','group','paired','mixed')
KEY_FAMILIES = ('full-P','fold-P','flat','group','paired','mixed')
SOURCE_COST_SHA = 'b12bcb2b3291eb3b75dea4fa1d0118d5750cf7a616b549c4245177285efb5add'
COUNT_SHA = 'a4996ad0d82cf5e7eeaf4d906040502a0dd1b459de34738be7ee773e2e206545'


def rows(path):
    opener = gzip.open if path.suffix=='.gz' else open
    with opener(path,'rt',encoding='utf-8',newline='') as stream:
        return list(csv.DictReader(stream))


def mathematical_inputs():
    """Determine markers, periods and rule multiplicities from raw congruences."""
    squares = {y*y % M for y in range(M)}
    divisors = [d for d in range(1,M+1) if M%d == 0]
    periods, rules, markers = [], [], []
    for n in N:
        mark = {(x % M) for x in range(M) if (x*x-n) % M in squares}
        markers.append(mark)
        periods.append(next(d for d in divisors if all((x+d)%M in mark for x in mark)))
        good = [(d,set(range(a,M,d))) for d in divisors for a in range(d)
                if all(x in mark for x in range(a,M,d))]
        maximal = [(d,pts) for d,pts in good if not any(pts < other for _,other in good)]
        assert sum(len(pts) for _,pts in maximal)==len(mark)
        assert set().union(*(pts for _,pts in maximal))==mark
        rules.append(sorted(d for d,_ in maximal))
    return periods, rules, markers


def workload():
    return [((43*j*j+19*j+7)%M, (71*j+11)%M+1) for j in range(257)]


def check_answers(markers):
    text = io.StringIO()
    writer = csv.writer(text,lineterminator='\n')
    writer.writerow(['j','start','length',*(f'N{n}' for n in N)])
    for j,(start,length) in enumerate(workload()):
        counts = [sum((t+c)%M in mark for t in range(start,start+length))
                  for c,mark in zip(C,markers)]
        writer.writerow([j,start,length,*counts])
        if j==38:
            assert (start,start+length,counts[2])==(46,56,2)
            assert divmod(46//15,5)==divmod(56//15,5)==(0,3)
            assert (divmod(46,75),divmod(56,75))==((0,46),(0,56))
    raw = text.getvalue().encode()
    assert hashlib.sha256(raw).hexdigest()==COUNT_SHA
    if (ROOT/'counts.csv').is_file():
        assert (ROOT/'counts.csv').read_bytes()==raw


def family(method):
    return method.split('-',1)[0]+'-P' if '-' in method else method


def call_windows(name,periods,rules):
    windows = []
    for start,length in workload():
        calls = []
        for i,(period,all_ds) in enumerate(zip(periods,rules)):
            ds = (period,) if '-' in name else all_ds if name=='flat' else sorted(set(all_ds))
            offset = C[i] if name in ('fold-P','paired') or (name=='mixed' and i>=2) else 0
            calls.extend((z+offset,d) for z in (start,start+length) for d in ds)
        windows.append(calls)
    return windows


def key_facts(windows):
    cnt = Counter(k for w in windows for k in w)
    ys = {y for y,d in cnt}
    vw = {divmod(y,15) for y in ys}
    assert len(ys) == len(vw)
    suffixes = defaultdict(set)
    for y,d in cnt:
        v,w = divmod(y,15)
        s = d//15
        assert 15*s==d and 0<=v<=29
        q,b = divmod(v,s)
        assert (q,15*b+w)==divmod(y,d)
        suffixes[v,s].add(w)
    return dict(counts=cnt,ys=ys,vw=vw,suffixes=suffixes,
                sites=sum(len(set(w)) for w in windows),
                root_sites=sum(len({y for y,d in w}) for w in windows),
                secondary_sites=sum(len({(y//15,d//15) for y,d in w}) for w in windows),
                bad_keys=sum(len(ws)>1 for ws in suffixes.values()))


def verify_front(rows_,label,axes):
    """Sweep unique triples; equal triples have equal status, never dominating one another."""
    points = [tuple(int(r[k]) for k in axes) for r in rows_]
    second = sorted({b for a,b,c in points})
    tree = [float('inf')]*(len(second)+1)
    optimum = set()
    for a,b,c in sorted(set(points)):
        i = bisect_left(second,b)+1
        j = i
        minimum = float('inf')
        while j:
            minimum = min(minimum,tree[j])
            j -= j & -j
        if c < minimum:
            optimum.add((a,b,c))
        while i < len(tree):
            tree[i]=min(tree[i],c)
            i += i & -i
    for record,p in zip(rows_,points):
        assert bool(int(record[label])) == (p in optimum), (label,record['method'],p)


def archive_source():
    override = os.environ.get('R42_FACTOR_DIR')
    if override:
        p=Path(override)/'costs.csv'
        assert p.is_file(), f'No R42 costs.csv in R42_FACTOR_DIR: {override}'
        return p
    for name in ('2026-12-05_r42', 'portfolio-r42'):
        p=ROOT.parents[1]/name/'factor'/'costs.csv'
        if p.is_file():
            return p
    return None

def audit_archived_costs(records):
    src = archive_source()
    assert len(records)==480
    cols = ('generation','method','cache','query_resident_bits','cold_setup',
            'warm_setup','query_stream','repeat_stream','cold_total')
    def financial_projection(data):
        return sorted(tuple(x[k] for k in cols) for x in data)
    previous = financial_projection(records)
    signature=hashlib.sha256(json.dumps(previous,separators=(',',':')).encode()).hexdigest()
    assert signature=='3b17c5224681652ffcc2142878b79bd8971348ac88b05b117322fb4433d6b2e8'
    if src:
        assert hashlib.sha256(src.read_bytes()).hexdigest()==SOURCE_COST_SHA
        assert previous==financial_projection(rows(src))


def verify_csv(facts):
    summary = rows(ROOT/'keys.csv')
    assert len(summary)==len(LAYOUTS) and {r['method'] for r in summary}==set(LAYOUTS)
    for r in summary:
        f=facts[family(r['method'])]
        expected=(sum(f['counts'].values()),len(f['counts']),len(f['ys']),len(f['suffixes']),
                  f['bad_keys'],f['root_sites'],min(f['ys']),max(f['ys']))
        fields=('calls','y_d_keys','root_y_keys','secondary_keys','multiple_w_keys',
                'window_root_keys','min_y','max_y')
        assert tuple(int(r[k]) for k in fields)==expected, (r['method'],expected)

    details=rows(ROOT/'keysets.csv.gz')
    universe=set().union(*(set(f['counts']) for f in facts.values()))
    seen=set()
    for row in details:
        y,d=int(row['endpoint']),int(row['modulus'])
        s=d//15
        v,w=divmod(y,15)
        q,b=divmod(v,s)
        fields=('v','w','s','q','b','remainder')
        assert tuple(int(row[k]) for k in fields)==(v,w,s,q,b,y%d)
        assert (y,d) not in seen
        seen.add((y,d))
        assert all(int(row[k])==int((y,d) in facts[k]['counts']) for k in KEY_FAMILIES)
    assert seen==universe and len(seen)==774

    ledger=rows(ROOT/'costs.csv.gz')
    assert len(ledger)==1200 and all(r['generation'] in ('41','42','43') for r in ledger)
    assert len({(r['method'],r['cache'],r['generation']) for r in ledger})==len(ledger)
    old=[r for r in ledger if r['generation']!='43']
    audit_archived_costs(old)
    current=[r for r in ledger if r['generation']=='43']
    modes={r['cache'] for r in current}
    assert len(modes)==36
    assert {(r['method'],r['cache']) for r in current}=={(m,c) for m in LAYOUTS for c in modes}
    for r in ledger:
        assert int(r['cold_total'])==int(r['cold_setup'])+int(r['query_stream'])
    for label,axes in [
        ('pareto_cold',('query_resident_bits','cold_setup','query_stream')),
        ('pareto_warm',('query_resident_bits','warm_setup','query_stream')),
        ('pareto_repeat',('query_resident_bits','cold_total','repeat_stream')),
    ]:
        verify_front(ledger,label,axes)
    frontier = rows(ROOT/'frontier.csv')
    axes = ('pareto_cold','pareto_warm','pareto_repeat')
    fields = tuple(frontier[0])
    retained = [r for r in ledger if any(r[k]=='1' for k in axes)]
    assert sorted(tuple(r[k] for k in fields) for r in frontier) == sorted(
        tuple(r[k] for k in fields) for r in retained)
    actual_cost_witness(ledger,facts)


def actual_cost_witness(ledger, facts):
    # Audit the frozen group using no production code. All three adapters
    # below consume the same endpoint trace and retain the same index/scheduler.
    def group(label):
        row, = (r for r in ledger if r['method']=='group' and r['cache']==label)
        return row

    old = group('raw450/wire225/inline/domain')
    raw = group('digits/domain/raw/inline')
    scaled = group('digits/domain/scaled/inline')
    # The four public scalings d/15: 5 restoring trials and 9 per quotient
    # one-bit, 80 for the 9-bit division identity, two width-4 guards and the store.
    header = sum(5*(10+1) + 9*s.bit_count() + 80 + 2*5 + 6 for s in (1,3,5,15))
    banks = []
    payload = 16
    scaled_setup_extra = 0
    for s in (3,5,15):
        qw = (29//s).bit_length()
        bw = (s-1).bit_length()
        wide = (15*s-1).bit_length()
        # Each of the 30 words verifies v=qs+b, tests b<s and the rebuilt v,
        # writes bank+address+payload, then advances unless it was the final word.
        verify = 4*2 + 5*s.bit_count() + 5 + 5 + 6
        bank = 30*(verify + 2 + 5 + qw + bw)
        advance = 29*(2*s.bit_length()+1) + (29//s)*qw
        banks.append(bank + advance)
        payload += 30*(qw+bw)
        scaled_setup_extra += 30*(3*wide+1 + wide-bw)
    assert (header,banks,payload)==(685,[1591,1628,1942],526)
    assert int(raw['cache_setup'])==header+sum(banks)==5846
    assert int(raw['cache_bits'])==payload
    assert int(raw['sec_domain_entries'])==90 and int(raw['root_domain_entries'])==0

    previous_adapter = 0
    raw_adapter = 0
    scaled_use_saving = 0
    for (y,d),calls in facts['group']['counts'].items():
        a,z = divmod(y,16)
        t = a+z
        # Low-digit carry can equal 0, 1, or 2.
        digit_cost = 13 + (11 if t>=30 else 6+(10 if t>=15 else 0))
        s = d//15
        rw = (d-1).bit_length()
        field = (29//s).bit_length()+(s-1).bit_length()
        raw_adapter += calls*(digit_cost + 11 + (7+field+2*rw if s!=1 else 0))
        # Archived full-coordinate control either splits by 225 with one
        # subtraction or reads a 450-entry bank. Its d-tag guard costs three.
        prev = 10+9*(y>=225) if d==225 else 2+9+(449//d).bit_length()+rw
        previous_adapter += calls*(3+prev)
        if s!=1:
            scaled_use_saving += calls*(s-1).bit_length()
    assert (previous_adapter,raw_adapter)==(68513,166380)
    fixed_run = int(old['query_stream'])-previous_adapter
    assert fixed_run+raw_adapter==int(raw['query_stream'])==400148
    assert int(raw['repeat_stream'])==int(raw['query_stream'])
    assert int(scaled['cache_setup'])-int(raw['cache_setup'])==scaled_setup_extra==2340
    assert int(raw['query_stream'])-int(scaled['query_stream'])==scaled_use_saving==5654
    assert int(raw['cold_total'])-int(scaled['cold_total'])==5654-2340==3314
    assert int(scaled['cache_bits'])-payload==360


def main():
    periods,rules,markers=mathematical_inputs()
    check_answers(markers)
    facts={k:key_facts(call_windows(k,periods,rules)) for k in KEY_FAMILIES}
    assert {(46,75),(56,75)} <= facts['group']['counts'].keys()
    assert len({y for f in facts.values() for y in f['ys']})==300
    assert len({(v,s) for f in facts.values() for v,s in f['suffixes']})==120
    verify_csv(facts)
    print('Independent audit passed: 1028 frozen answers, 774 physical keys, '
          '20 layout totals, 480 archived and 720 new cost rows, three Pareto frontiers.')


if __name__=='__main__':
    main()
