"""Verify summary counts and the two integer lower-bound recursions."""
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check(ok):
    if not ok:
        raise ArithmeticError('packing check failed')


def cover(cost, need):
    # May use arbitrarily many colors here. Relaxation preserves a lower bound.
    f = [0]
    for k in range(1, need+1):
        f.append(min(cost[d]+f[max(0, k-d)] for d in range(1, len(cost))))
    return f[-1]


def audit():
    with (ROOT / 'powerful.csv').open() as src:
        rows = list(csv.DictReader(src))
    check([int(r['t']) for r in rows] == list(range(62)))
    for r in rows:
        if int(r['t']) in (0, 24, 61):
            check(r['outcome'] == 'loop' and int(r['nodes']) == 0)
        else:
            check(r['outcome'] == 'excluded' and 0 < int(r['step']) <= 30)
            check(int(r['nodes']) <= int(r['attempts']) and
                  0 < int(r['matching_prunes']) <= int(r['attempts']))
    for key in ('nodes', 'attempts', 'matching_prunes'):
        print(key, sum(int(r[key]) for r in rows))
    print('max_depth', dict(sorted(Counter(int(r['max_depth']) for r in rows
                                          if r['outcome'] == 'excluded').items())))

    pairs = (ROOT / 'pair_costs.txt').read_text().splitlines()
    check(pairs[0] == 'weak 38 triples 7118 certified 42 50')
    check(pairs[1] == 'pairs 870822')
    check(pairs[-1] == '12 24 4323 0')
    pair = dict(tuple(map(int, r.split())) for r in pairs[2:-1])
    check(set(pair) == set(range(1, 26)))

    deficit = 26*61-32*45
    error = [0] + [max(31*d+30*(1+int(d >= 18)), 61*(d-16)) for d in range(1, deficit+1)]
    check(cover(error, deficit) == 4796)
    print('demand', deficit, 'Hamming', cover(error, deficit))

    for per_component in (0, 1):
        price = [0]+[10000]*16
        for b in range(45):
            for n in range(1, 27-int(b > 0)):
                for v in range(n+1):
                    size = min(16, b+11*n+v-45, 8*n)
                    active = (n-v)*max(10, b+2)+v*max(32, b+2)
                    if b >= 2:
                        active = max(active, 2*n+pair[n])
                    if b >= 3 and n in (4, 5):
                        active = max(active, 2*n+{4: 42, 5: 50}[n])
                    for j in range(1, size+1):
                        price[j] = min(price[j], active-n*per_component)
        result = cover(price, deficit)
        check(result == (572, 518)[per_component])
        print('subtract', per_component, 'prices', price[1:])
        print('sum', result, 'with mandatory nonempty components', result+per_component*26*6)


if __name__ == '__main__':
    audit()
