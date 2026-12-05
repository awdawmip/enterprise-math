"""Independent check of R42 endpoints, decomposition, frozen answers and Pareto labels."""
import csv
import hashlib
import io
import json
import os
from collections import Counter, defaultdict
from math import isqrt
from pathlib import Path


ROOT = Path(__file__).resolve().parent
M = 225
INPUTS = (77, 91, 119, 217)
MODULI = (15, 45, 75, 225)
PERIODS = (15, 225, 75, 45)
C = tuple(1 + isqrt(n - 1) for n in INPUTS)
FORMATS = ('P', '2', '4', '8', '16', 'range', 'tight', 'byte')
METHODS = tuple(f'{layout}-{fmt}' for layout in ('full', 'fold') for fmt in FORMATS) + (
    'flat', 'group', 'paired', 'mixed')
R41_COUNTS_SHA = 'a4996ad0d82cf5e7eeaf4d906040502a0dd1b459de34738be7ee773e2e206545'


def corpus():
    """Find maximal congruence classes by exhaustive inclusion, independently of CRT."""
    ds = [d for d in range(1, M+1) if M % d == 0]
    classes = {(a, d): frozenset(range(a, M, d)) for d in ds for a in range(d)}
    rules = []
    marks = []
    for n, t in zip(INPUTS, PERIODS):
        hit = {x for x in range(M) if any((x*x-y*y-n) % M == 0 for y in range(M))}
        marks.append(hit)
        assert next(d for d in ds if all((x in hit) == ((x+d) % M in hit)
                                         for x in range(M))) == t
        contained = {k:v for k,v in classes.items() if v <= hit}
        maximal = [k for k,v in contained.items() if not any(v < w for w in contained.values())]
        assert sum(len(classes[k]) for k in maximal) == len(hit)
        assert set().union(*(classes[k] for k in maximal)) == hit
        rules.append(sorted(d for _,d in maximal))
    return rules, marks


def windows():
    return [((43*j*j+19*j+7) % M, 1+(71*j+11) % M) for j in range(257)]


def trace(method, rules):
    """A key is the actual endpoint after any method-specific shift, plus the divisor."""
    out = []
    for start, length in windows():
        batch = []
        for i in range(4):
            shifted = method.startswith('fold-') or method == 'paired' or (method == 'mixed' and i >= 2)
            ds = [PERIODS[i]] if '-' in method else rules[i]
            if method != 'flat':
                ds = sorted(set(ds))
            shift = C[i] if shifted else 0
            for end in (start + shift, start + length + shift):
                batch.extend((end, d) for d in ds)
        out.append(batch)
    return out


def stats(method, rules):
    ws = trace(method, rules)
    full = Counter(key for w in ws for key in w)
    banks = defaultdict(set)
    for y,d in full:
        assert 0 <= y < 2*M and M % d == 0
        high, u = divmod(y, M)
        q0, r0 = divmod(u, d)
        q, r = divmod(y, d)
        assert q == q0 + high * (M//d) and r == r0
        banks[u,d].add(q)
    high_calls = sum(n for (y,d),n in full.items() if y >= M)
    low_keys = set(banks)
    ambiguous = sum(len(qs) == 2 for qs in banks.values())
    assert len(full) == len(low_keys)+ambiguous
    return {
        'calls': sum(full.values()), 'within_y': sum(len(set(w)) for w in ws),
        'within_u': sum(len({(y%M,d) for y,d in w}) for w in ws),
        'y_keys': set(full), 'u_keys': low_keys, 'ambiguous': ambiguous,
        'high_calls': high_calls, 'remainders': {(d,y%d) for y,d in full},
        'quotients': {(d,y//d) for y,d in full},
        'low_quotients': {(d,u//d) for u,d in low_keys},
        'high_exact': sum(y>=M for y,d in full),
    }


def read_csv(path):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def previous_dir():
    if os.environ.get('R41_FACTOR_DIR'):
        d = Path(os.environ['R41_FACTOR_DIR'])
        if not (d/'counts.csv').is_file():
            raise ValueError(f'R41_FACTOR_DIR has no counts.csv: {d}')
        return d
    for name in ('portfolio-r41','2026-12-05_r41'):
        d = ROOT.parents[1] / name / 'factor'
        if (d/'counts.csv').is_file():
            return d
    return None


def answers(marks):
    out = io.StringIO()
    writer = csv.writer(out, lineterminator='\n')
    writer.writerow(['j','start','length',*(f'N{n}' for n in INPUTS)])
    for j,(s,l) in enumerate(windows()):
        row = [sum((c+x)%M in hit for x in range(s, s+l)) for hit,c in zip(marks,C)]
        if j == 3:
            assert (s,s+l) == (1,226) and row == [30,14,21,20]
            assert divmod(1,225) == (0,1) and divmod(226,225) == (1,1)
        writer.writerow([j,s,l,*row])
    data = out.getvalue().encode('utf-8')
    assert hashlib.sha256(data).hexdigest() == R41_COUNTS_SHA
    # Match both an unpacked sibling round and the canonical archived folder layout.
    previous = previous_dir()
    if previous:
        assert (previous/'counts.csv').read_bytes() == data
    current = ROOT/'counts.csv'
    if current.is_file():
        assert current.read_bytes() == data


def check_rows(rows, columns, label):
    points = [tuple(int(r[k]) for k in columns) for r in rows]
    for index,(row,p) in enumerate(zip(rows,points)):
        dominated = any(all(a<=b for a,b in zip(q,p)) and q!=p for q in points)
        assert int(row[label]) == int(not dominated), (index, row['method'], label, p)


def cost_witness(cost, rules):
    # Endpoints are generated by the semantics of the frozen group, independent
    # of the measured table. The 225 bank reduces by comparison/subtraction.
    plans = {}
    requests = Counter(key for w in trace('group',rules) for key in w)
    for size, layout in ((450,'raw450'),(225,'low225')):
        row, = [r for r in cost if r['method']=='group' and
                r['cache']==f'{layout}/wire225/inline/domain']
        setup = bits = 0
        for d in (15,45,75):
            last_q = (size-1)//d
            qw = last_q.bit_length()
            word = qw + (d-1).bit_length()
            check = 8*2 + d.bit_count()*9 + 9 + 9 + 10   # reconstruct qd+r and test
            write = 2 + (size-1).bit_length() + word
            advance = (size-1)*(2*d.bit_length()+1) + last_q*qw
            setup += size*(check+write) + advance
            bits += size*word
        if size==225:
            # For 225/d, five restoring trials plus the subtraction of each
            # successful quotient bit; verify, test zero remainder, write slot.
            setup += sum(5*(10+1)+9*(225//d).bit_count()+80+9+6 for d in MODULI)
            bits += 16
        assert int(row['cache_setup']) == setup
        assert int(row['cache_bits']) == bits
        assert int(row['coeff_build_divisions']) == (4 if size==225 else 0)
        assert int(row['recurrence_entries']) == 3*size
        assert int(row['cold_setup']) == int(row['base_setup'])+int(row['shared_setup'])+setup
        plans[size] = row

    # For each unwired low request, split and test h, save one address bit
    # and one quotient field bit, and pay for a coefficient fetch/add if h=1.
    extra_use = 0
    for (y,d), multiplicity in requests.items():
        if d != M:
            qbits = (449//d).bit_length()
            extra_use += multiplicity*(10 + (15+qbits)*(y>=M))
    raw, low = plans[450], plans[225]
    saved_setup = int(raw['cache_setup'])-int(low['cache_setup'])
    assert (saved_setup,extra_use) == (77068,38276)
    for field in ('query_stream','repeat_stream'):
        assert int(low[field])-int(raw[field]) == extra_use
    first_loss = saved_setup//extra_use+1
    assert first_loss==3 and saved_setup-2*extra_use==516 and 3*extra_use-saved_setup==37760


def verify_csv(results, rules):
    key_rows = read_csv(ROOT/'keys.csv')
    assert len(key_rows) == len(METHODS) and {r['method'] for r in key_rows} == set(METHODS)
    for row in key_rows:
        name = row['method']
        g = results[name]
        ys = [y for y,d in g['y_keys']]
        expected = (g['calls'], len(g['y_keys']), len(g['u_keys']), g['ambiguous'],
                    len(g['remainders']), len(g['quotients']), g['high_calls'], min(ys), max(ys))
        columns = ('calls','y_keys','u_keys','double_keys','remainder_values',
                   'quotient_values','high_calls','min_y','max_y')
        assert tuple(int(row[c]) for c in columns) == expected, name

    labels = ('full-P','fold-P','flat','group','paired','mixed')
    physical = set().union(*(results[n]['y_keys'] for n in labels))
    detail = read_csv(ROOT/'keysets.csv')
    observed = set()
    for row in detail:
        y,d = (int(row[k]) for k in ('endpoint','modulus'))
        h,u = divmod(y,M)
        q,r = divmod(y,d)
        assert tuple(int(row[k]) for k in ('h','u','base_q','quotient','remainder')) == (
            h,u,u//d,q,r)
        for name in labels:
            assert int(row[name]) == ((y,d) in results[name]['y_keys']), (y,d,name)
        assert (y,d) not in observed
        observed.add((y,d))
    assert observed == physical and len(physical) == 774

    cost = read_csv(ROOT/'costs.csv')
    assert all(r['generation'] in ('41','42') for r in cost)
    assert len({(r['method'],r['cache'],r['generation']) for r in cost}) == len(cost)
    p41 = [r for r in cost if r['generation']=='41']
    p42 = [r for r in cost if r['generation']=='42']
    assert {r['method'] for r in p42} == set(METHODS)
    assert len(p41)==120
    fields = ('method','cache','query_resident_bits','cold_setup','warm_setup',
              'query_stream','repeat_stream','cold_total')
    canonical = lambda rs: sorted(tuple(row[k] for k in fields) for row in rs)
    old = canonical(p41)
    signature = hashlib.sha256(json.dumps(old,separators=(',',':')).encode()).hexdigest()
    assert signature == 'd5a0fb56aaf3c0b487f31a3069490ab24a10b19363aa53b4d1e2700d9ae8a8f2'
    d = previous_dir()
    if d:
        assert old == canonical(read_csv(d/'costs.csv'))
    cost_witness(cost,rules)
    for r in cost:
        assert int(r['cold_total']) == int(r['cold_setup'])+int(r['query_stream'])
    for flag, axes in (
        ('pareto_cold',('query_resident_bits','cold_setup','query_stream')),
        ('pareto_warm',('query_resident_bits','warm_setup','query_stream')),
        ('pareto_repeat',('query_resident_bits','cold_total','repeat_stream'))):
        check_rows(cost,axes,flag)


def main():
    rules, marks = corpus()
    answers(marks)
    results = {name: stats(name,rules) for name in METHODS}
    assert [(len(results[n]['y_keys']),len(results[n]['u_keys']),results[n]['ambiguous'])
            for n in ('group','paired','mixed')] == [(416,308,108),(565,402,163),(537,377,160)]
    y = results['group']['y_keys']
    assert (1,225) in y and (226,225) in y
    # Different coordinate layouts sometimes supply the very same physical endpoint.
    assert len(y & results['paired']['y_keys']) == 207
    assert len(results['group']['u_keys'] & results['paired']['u_keys']) == 205
    verify_csv(results,rules)
    print('Independent audit passed for the 20 method traces, 1,028 frozen counts and cost frontiers.')


if __name__ == '__main__':
    main()
