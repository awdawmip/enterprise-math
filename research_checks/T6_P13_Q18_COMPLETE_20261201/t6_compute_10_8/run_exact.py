"""Run one exact T6 interval and retain stdout plus actual resource evidence."""
import argparse
import datetime as dt
import json
from pathlib import Path
import resource
import subprocess
import time

p = argparse.ArgumentParser()
p.add_argument('lo', type=int)
p.add_argument('hi', type=int)
p.add_argument('prefix')
p.add_argument('--threads', type=int, default=4, choices=[4])
a = p.parse_args()
root = Path(__file__).resolve().parent
prefix = Path(a.prefix).resolve()
prefix.parent.mkdir(parents=True, exist_ok=True)
command = [str(root/'q18_10_8_packed_right'), str(a.lo), str(a.hi)]
started = dt.datetime.now(dt.timezone.utc).isoformat()
t0 = time.monotonic()
with Path(str(prefix)+'.stdout').open('w') as stdout, Path(str(prefix)+'.stderr').open('w') as stderr:
    result = subprocess.run(command, stdout=stdout, stderr=stderr, check=False)
usage = resource.getrusage(resource.RUSAGE_CHILDREN)
evidence = {
    'command': command, 'started_at': started,
    'finished_at': dt.datetime.now(dt.timezone.utc).isoformat(),
    'exit_code': result.returncode, 'elapsed_seconds': time.monotonic()-t0,
    'user_seconds': usage.ru_utime, 'system_seconds': usage.ru_stime,
    'max_rss_kib': usage.ru_maxrss,
    'range': [a.lo, a.hi], 'threads': a.threads,
}
Path(str(prefix)+'.resources.json').write_text(json.dumps(evidence, indent=2)+'\n')
print(json.dumps(evidence))
raise SystemExit(result.returncode)
