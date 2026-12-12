"""Timed author comparison on one frozen input. No raw packet is exported."""
import argparse
from collections import Counter
import gc
import json
import os
from pathlib import Path
import platform
from resource import getrusage, RUSAGE_SELF
import sys
from time import perf_counter_ns, process_time_ns
import tracemalloc

from guard_budget import guard_class
from host import CASES, Host, equal


def timed(fn):
    wall = perf_counter_ns()
    cpu = process_time_ns()
    result = fn()
    return result, dict(cpu_ns=process_time_ns() - cpu, wall_ns=perf_counter_ns() - wall)


def schedule(names, i):
    offset = i % len(names)
    order = names[offset:] + names[:offset]
    return order[::-1] if i % 2 else order


def micro(h, runs, counts):
    packets = h.packets()
    classes = dict(h.classes, lazy=guard_class(h.engine, h.path, pairs=False))
    profile = guard_class(h.engine, h.path, instrument=True)
    raw = []
    memory = {}
    breakdown = []

    def make_batch(cls):
        engines = {c: h.make(c, cls) for c in CASES}

        def evaluate():
            return [engines[c].finish_budget(t, a, r, m) for c, _, t, a, r, m, _ in packets]

        def check(produced):
            tally = Counter()
            for packet, out in zip(packets, produced, strict=True):
                equal(packet[-1], out, tally)
                assert list(packet[-1][0]) == list(out[0])
            p = sum((e.performance for e in engines.values()), Counter())
            assert p['skipped_rows'] + p['candidate_row_visits'] == 4758
            return dict(events=dict(p), witnesses=dict(tally))

        return evaluate, check

    for i in range(5):
        for name in schedule(list(classes), i):
            evaluate, check = make_batch(classes[name])
            gc.collect()
            out, ns = timed(evaluate)
            data = check(out)
            assert counts.setdefault(name, data) == data
            raw.append(dict(repeat=i, method=name, **ns))
            del out
    for name, cls in classes.items():
        evaluate, check = make_batch(cls)
        gc.collect()
        tracemalloc.start()
        out = evaluate()
        memory[name] = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        assert check(out) == counts[name]
        del out
    for _ in range(5):
        evaluate, check = make_batch(profile)
        gc.collect()
        out = evaluate()
        data = check(out)
        extra = {key: data['events'].pop(key) for key in
                 ('setup_cpu_ns', 'pair_cpu_ns', 'prefix_cpu_ns')}
        assert data == counts['guard']
        breakdown.append(extra)
        del out
    runs.update(micro=raw, traced_current_peak_bytes=memory, guard_profile=breakdown)
    counts['fields'] = len(packets)
    counts['attempts'] = sum(len(x[-1][2].get('candidates', [])) for x in packets)


def solve_all(h, runs, counts):
    raw = []
    names = list(h.classes)
    assert h.run.PLAN['repetitions'] == 5
    for i, case in enumerate(CASES):
        frozen = h.load(f'SOLVES_{case[0]}_r0_fused.json.gz')
        assert len(frozen) == 8
        for group, seeds in (('inherited', h.seeds(i)[:8]), ('new', h.seeds(i)[8:])):
            tag = str(case[0]) + '_' + group
            metrics = {}
            draws = None
            for repeat in range(5):
                order = schedule(names, repeat)
                paired = {}
                for name in order:
                    cls = h.classes[name]
                    gc.collect()
                    rows, ns = timed(lambda: [h.solve(case, seed, cls) for seed in seeds])
                    paired[name] = rows
                    raw.append(dict(N=case[0], group=group, repeat=repeat, method=name,
                                    solves=len(seeds), **ns))
                baseline = paired['host']
                if draws is None:
                    draws = [v for v, _ in baseline]
                    if group == 'inherited':
                        assert all(h.run.encode(v) == f['result'] for v, f in
                                   zip(draws, frozen, strict=True))
                assert all(r == v for r, (v, _) in zip(draws, baseline, strict=True))
                for name, batch in paired.items():
                    tally = Counter()
                    perf = Counter()
                    for ref, (v, counters) in zip(draws, batch, strict=True):
                        equal(ref, v, tally)
                        perf.update(counters)
                    visits = sum(x[1]['candidate_row_visits'] for x in baseline)
                    assert perf['candidate_row_visits'] + perf['skipped_rows'] == visits
                    record = dict(events=dict(perf), witnesses=dict(tally))
                    assert metrics.setdefault(name, record) == record
                print(tag, repeat, 'rss', getrusage(RUSAGE_SELF).ru_maxrss,
                      file=sys.stderr, flush=True)
                del paired
            counts[tag] = dict(solves=len(seeds), successes=sum(v['success'] for v in draws),
                               outputs=sum(len(v['outputs']) for v in draws),
                               rng_requests=sum(len(v['rng_requests']) for v in draws),
                               methods=metrics)
    runs['solves'] = raw


def main(source):
    runs = dict(python=platform.python_version(), machine=platform.machine(),
                cpu=next((l.split(':')[1].strip() for l in Path('/proc/cpuinfo').read_text().splitlines()
                          if l.startswith('model name')), 'unknown'),
                affinity=sorted(os.sched_getaffinity(0)))
    counts = {'micro': {}, 'solves': {}}
    h, runs['bind'] = timed(lambda: Host(source))
    _, runs['build'] = timed(h.build)
    counts['checked_files'] = h.pins
    counts['build_calls'] = h.calls_at_build
    micro(h, runs, counts['micro'])
    print('micro checked', json.dumps(counts['micro']), file=sys.stderr, flush=True)
    solve_all(h, runs, counts['solves'])
    counts['core_calls'] = len(h.run.CALLS)
    runs['max_rss_KiB'] = getrusage(RUSAGE_SELF).ru_maxrss
    return counts, runs


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('source', help='external verified RP14_Run directory')
    parser.add_argument('--timing', type=Path, help='new file for hardware-dependent figures')
    args = parser.parse_args()
    if args.timing is not None and args.timing.exists():
        parser.error('timing already exists')
    checked, timings = main(args.source)
    if args.timing:
        with args.timing.open('x') as out:
            json.dump(timings, out, indent=2, sort_keys=True)
            out.write('\n')
    print(json.dumps(checked, indent=2, sort_keys=True))
