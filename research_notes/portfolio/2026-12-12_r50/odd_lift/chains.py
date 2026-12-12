"""Run four genuine class divisions for each start in the N=9 fixture."""
import json
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from division import Divider


F = (0, 7, 6, 6, 4, 11, 1, 0, 3, 1)


def run():
    c = Divider(F)
    all_chains = []
    for x in range(9):
        D = c.add_branch(c.zero, x, 1)._replace(inf=(-1, 0, 0))
        links = []
        for i in range(4):
            D, link = c.divide(D, x)
            links.append(link)
        assert links[0]['unramified_degree'] > 0
        all_chains.append(dict(x=x, divisions=links))
        print(f'checked {x+1}/9', file=sys.stderr, flush=True)
    return dict(p=c.p, q=c.q, degree=c.degree, radicand=c.radicand, zeta=c.zeta, F=F,
                chains=all_chains, maxima=dict(c.high), counters=dict(c.counters))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print(json.dumps(run(), sort_keys=True, separators=(',', ':')))
