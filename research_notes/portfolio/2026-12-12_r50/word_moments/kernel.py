"""Build a positive C7 witness by lifting an explicit Lie relation through dimension 25."""
from fractions import Fraction
from functools import lru_cache
from math import gcd, lcm
from pathlib import Path
import json
import subprocess
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from basis import basis, vector
from capacity import interpolate
from construct import solve
from layers import KERNEL

nodes = ['A', 'B']
lengths = [1, 1]


def term(terms):
    if len(terms) == 1 and terms[0][1] == 1:
        return terms[0][0]
    size = sum(lengths[i]*t for i, t in terms)
    nodes.append([[i, format(t, 'x')] for i, t in terms])
    lengths.append(size)
    return len(nodes)-1


@lru_cache(None)
def bracket(w):
    if not w:
        return term([(0, 1), (1, 1)]), term([(1, 1), (0, 1)])
    a, b = bracket(w[:-1])
    z = int(w[-1] == 'B')
    return tuple(term([(p, 1), (z, 1), (q, 1), (q, 1), (p, 1)]) for p, q in ((a, b), (b, a)))


def combine(pairs, weights):
    L = lcm(*(x.denominator for x in weights))
    W = [int(L*x) for x in weights]
    G = gcd(*W)
    assert G
    return tuple(term([(pq[i ^ (z < 0)], abs(z)//G) for pq, z in zip(pairs, W) if z])
                 for i in range(2))


def layer(executable, data, k):
    lines = [' '.join(map(str, [len(data['nodes']), *data['outputs'], data['length_hex']]))]
    assert data['nodes'][:2] == ['A', 'B']
    for terms in data['nodes'][2:]:
        lines.append(' '.join(map(str, [len(terms), *(v for u in terms for v in u)])))
    result = subprocess.run([executable, '--check-layer', str(k)],
                            input='\n'.join(lines)+'\n', text=True,
                            stdout=subprocess.PIPE, check=True)
    values = [int(x) for x in result.stdout.split()]
    assert len(values) == k+1
    return interpolate(values)


def build(executable):
    pair = combine([bracket(w) for w in KERNEL], list(KERNEL.values()))
    stages = []
    for k in range(15, 26, 2):
        assert lengths[pair[0]] == lengths[pair[1]]
        data = dict(nodes=nodes, outputs=pair, length_hex=format(lengths[pair[0]], 'x'))
        row = layer(executable, data, k)
        assert not row[0] and not row[-1] and sum(row) == 0
        stages.append(dict(k=k, outputs=pair, nodes=len(nodes), length_hex=data['length_hex'],
                           layer_hex=[format(z, 'x') for z in row]))
        print('layer', k, 'length bits', lengths[pair[0]].bit_length(),
              'nodes', len(nodes), 'row bits', max(map(int.bit_length, row)),
              file=sys.stderr, flush=True)
        if k == 25:
            assert any(row)
            return dict(**data, stages=stages)
        if any(row):
            # Divide by AB(B-A), whose dehomogenization at B=1 is X(1-X).
            target = [-sum(row[:i+1]) for i in range(1, k-1)]
            words = basis(k)
            coeffs = solve([vector(s) for s in words], target)
            pair = combine([pair]+[bracket(w) for w in words], [Fraction(1)]+coeffs)


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit('Usage: python3 -BI kernel.py /path/to/wmcheck')
    print(json.dumps(build(sys.argv[1]), separators=(',', ':')))
