"""Matched analytic observer costs. All four paths use identical signed ports."""
import argparse
from fractions import Fraction as F
import gc
import json
from math import lcm
import os
from pathlib import Path
import platform
from statistics import median
from time import perf_counter_ns, process_time_ns
from types import FunctionType

from bind import history
from check_kernel import moments, solve, dot
from check_t5 import bits
import t5_jacobi as t5

CASES = [(2, 8, 4), (2, 16, 8), (4, 8, 2), (8, 8, 8),
         (16, 16, 4), (64, 16, 8), (2**20, 3, 3), (2**60, 2, 2)]


def dense(q, k, d, z, poly_bits):
    """Exact minimizer for the same squared residual criterion."""
    target = [(1/z)**i for i in range(d+1)]
    v = solve(moments(k, 2*d), target)
    norm = dot(v, target)
    p = [x/norm for x in v]
    den = lcm(*(a.denominator for a in p))
    return [int(a*den) for a in p], den, None


def swapped(fn, **changes):
    new = FunctionType(fn.__code__, dict(fn.__globals__, **changes), fn.__name__, fn.__defaults__)
    new.__kwdefaults__ = fn.__kwdefaults__
    return new


def methods():
    # An order-zero certificate moved to the last known moment is the
    # original geometric majorant. Keep the same root and output grid.
    def mono(c, q, k, d, Y, poly_bits):
        return t5.phase_bounds(c, q, k+2*d, 0, Y)
    full = t5.jacobi_certificate
    return {'jacobi': full, 'compact': full,
            'dense': swapped(full, phase_bounds=swapped(t5.phase_bounds, compressed=dense)),
            'monomial': swapped(full, phase_bounds=mono)}


def measure():
    counter = history()
    impl = methods()
    checks, times = [], []
    for q, k, d in CASES:
        before = None
        trials = []
        for step in range(4):
            order = list(impl)
            order = order[step:] + order[:step]
            run = {}
            for name in order:
                gc.collect()
                t0 = perf_counter_ns()
                p0 = process_time_ns()
                ans = impl[name](q, k, d, carrier=counter, guards=8, compact=name == 'compact')
                cpu = process_time_ns()-p0
                wall = perf_counter_ns()-t0
                run[name] = ans
                trials.append(dict(method=name, repeat=step, cpu_ns=cpu, wall_ns=wall))
            if before is not None:
                assert before == run
            before = run
        assert len({v.working_bits for v in run.values()}) == 1
        assert len({v.mode_square for v in run.values()}) == 1
        assert len({v.monomial_width for v in run.values()}) == 1
        assert max(v.interval[0] for v in run.values()) < min(v.interval[1] for v in run.values())
        assert run['dense'].polynomial_width == min(v.polynomial_width for v in run.values())
        assert run['monomial'].polynomial_width == run['monomial'].monomial_width
        summary = {}
        metrics = {}
        for name, out in run.items():
            summary[name] = dict(calls=out.calls,
                                 square_bits=bits(out.polynomial_width),
                                 output_bits=bits(out.interval[1]-out.interval[0]))
            metrics[name] = {clock: median(v[clock] for v in trials if v['method'] == name)
                             for clock in ('cpu_ns', 'wall_ns')}
        checks.append(dict(q=q, k=k, d=d, B=out.working_bits, methods=summary))
        times.append(dict(q=q, k=k, d=d, medians=metrics, trials=trials))
    cpu = next((l.split(':')[1].strip() for l in Path('/proc/cpuinfo').read_text().splitlines()
                if l.startswith('model name')), 'unknown')
    return checks, dict(cpu=cpu, affinity=sorted(os.sched_getaffinity(0)),
                        python=platform.python_version(), measurements=times)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--timing', type=Path)
    args = p.parse_args()
    if args.timing and args.timing.exists():
        p.error('choose a new timing file')
    checked, cost = measure()
    if args.timing:
        with args.timing.open('x') as out:
            json.dump(cost, out, indent=2, sort_keys=True)
            out.write('\n')
    print(json.dumps(checked, indent=2, sort_keys=True))
