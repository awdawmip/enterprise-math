"""Cross-check aggregate files. Optional path selects a fresh timing run."""
from collections import Counter
import json
from pathlib import Path
from statistics import median
import sys

ROOT = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError('checks require assertions')


def load(name):
    return json.loads((ROOT / name).read_bytes())


def cells(rows, names):
    out = {}
    for clock in ('cpu_ns', 'wall_ns'):
        times = {}
        for n in names:
            by_repeat = [[v[clock] for v in rows if v['method'] == n and v['repeat'] == i]
                         for i in range(5)]
            assert len(set(map(len, by_repeat))) == 1 and all(by_repeat)
            times[n] = list(map(sum, by_repeat))
        out[clock] = {
            'median': {n: median(v) for n, v in times.items()},
            'guard_faster_repeats':
                {n: sum(x > y for x, y in zip(v, times['guard']))
                 for n, v in times.items() if n != 'guard'}}
    return out


def main(timing):
    counts = load('counts.json')
    checks = load('audit.json')
    methods = ['host', 'prefix', 'guard']
    assert len(timing['micro']) == 20 and len(timing['solves']) == 90
    micro = counts['micro']
    recheck = checks['micro']
    assert micro['fields'] == recheck['fields'] == 98
    assert micro['attempts'] == recheck['candidates'] == 385
    for obj in [micro] + [v['methods'] for v in counts['solves'].values()]:
        rows = obj['host']['events']['candidate_row_visits']
        for k in methods:
            ev = Counter(obj[k]['events'])
            assert ev['candidate_row_visits'] + ev['skipped_rows'] == rows
    totals = Counter()
    sums = {n: Counter() for n in methods}
    groups = {}
    for tag, run in counts['solves'].items():
        N, group = tag.split('_')
        parts = [v for v in timing['solves'] if str(v['N']) == N and v['group'] == group]
        assert len(parts) == 15 and all(v['solves'] == run['solves'] for v in parts)
        groups[tag] = cells(parts, methods)
        for key in ('solves', 'successes', 'outputs', 'rng_requests'):
            assert run[key] == checks['solves'][tag][key]
        for name in methods:
            sums[name].update(run['methods'][name]['events'])
        for key in ('fields', 'candidates', 'guard_pair', 'guard_prefix',
                    'complete_failures', 'audited_candidate_rows', 'returned_rows',
                    'solves', 'successes', 'rng_requests', 'outputs'):
            totals[key] += checks['solves'][tag][key]
    assert totals['solves'] == totals['successes'] == 27
    assert totals['outputs'] == 92
    for group in [micro, *[v['methods'] for v in counts['solves'].values()]]:
        # rp11_closed.engine.sample stores its last trial inside both
        # attempts and result. Recursive comparison sees two references.
        copies = 1 if group is micro else 2
        assert group['guard']['witnesses']['guard_pair'] == copies * group['guard']['events']['pair_rejections']
        assert group['guard']['witnesses']['guard_prefix'] == copies * group['guard']['events']['prefix_rejections']
        assert group['prefix']['witnesses']['early_prefix'] == copies * group['prefix']['events']['early_candidates']
    for key in ('guard_pair', 'guard_prefix'):
        assert micro['guard']['witnesses'][key] == recheck[key]
        assert 2*totals[key] == sum(v['methods']['guard']['witnesses'][key] for v in counts['solves'].values())
    for N in (21, 77):
        law = checks['law_' + str(N)]
        assert law['original']['candidate_row_visits'] == (
            law['production']['candidate_row_visits'] + law['production']['skipped_rows'])
    return dict(micro=cells(timing['micro'], methods + ['lazy']),
                guard_instrumented_cpu_ns={k: median(v[k] for v in timing['guard_profile'])
                                           for k in timing['guard_profile'][0]},
                solves=groups, pooled=cells(timing['solves'], methods),
                single_repeat_events=sums, audited_solves=totals)


if __name__ == '__main__':
    data = json.loads(Path(sys.argv[1]).read_bytes()) if len(sys.argv) == 2 else load('timing.json')
    print(json.dumps(main(data), indent=2, sort_keys=True))
