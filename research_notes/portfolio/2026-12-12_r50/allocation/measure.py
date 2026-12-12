"""Linux diagnostic of synthetic preflight and actual metadata evaluator only."""
from pathlib import Path
from time import perf_counter_ns, process_time_ns
import json
import platform
import resource
import sys
import tracemalloc

sys.path.insert(0, str(Path(__file__).resolve().parent))
import strict
import symmetry
from stage import Plan


def run():
    start = perf_counter_ns(), process_time_ns()
    tracemalloc.start()
    plan = Plan(8, 4)
    sy, scans = symmetry.identify()
    after = perf_counter_ns()
    proof, visits, terminals = strict.evaluate(plan, sy)
    assert sum(row[0] for row in terminals.values()) == 10439
    cost, witness = min((c + sum(e), w) for _, c, e, w in terminals.values())
    assert cost == 898 and len(terminals) == 1909
    traced, peak = tracemalloc.get_traced_memory()
    finish = perf_counter_ns(), process_time_ns()
    tracemalloc.stop()
    return dict(scope="synthetic_management_only_no_external_oracle",
                python=platform.python_version(), system=platform.system(),
                preflight_symmetry_ns=after - start[0],
                wall_ns=finish[0] - start[0], cpu_ns=finish[1] - start[1],
                python_live_bytes=traced, python_peak_bytes=peak,
                process_high_water_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                bound=proof["total"], scans=scans, visits=visits, optimum=[cost, witness])


if __name__ == "__main__":
    if platform.system() != "Linux" or not __debug__:
        raise SystemExit("Use Linux with assertions enabled.")
    print(json.dumps(run(), indent=2, sort_keys=True))
