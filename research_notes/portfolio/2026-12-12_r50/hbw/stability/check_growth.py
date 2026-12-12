"""Exact reductions and certified witnesses for the stabilization theorem."""
from hashlib import sha1
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
PINS = {
    "carrier.py": "7190155ec9c152812b546bbb27ab3a74fcc2cb65",
    "modules.py": "35d99328886ad9263eb072f2d346c710541ffa47",
    "tower.py": "a1486cc6298226a21e2e2fd31be0eb9593e1ae90",
    "image.py": "9aff01b59aa64dae75f6e8d6817e8f5d858b8350",
    "sources.py": "2f000b94fdacdf7c62205d72332cfda8c07b430f"
}
for name, expected in PINS.items():
    data = (HERE.parent / name).read_bytes()
    if sha1(b'blob ' + str(len(data)).encode() + b'\x00' + data).hexdigest() != expected:
        raise ValueError('parent module drift: ' + name)

from growth import Case, F, check, continue_family, profile
from carrier import (block, eye, I, J, S, Z, Affine, ControlPacket, odd, packet,
                     reconstruct, row_oracle, swap, toggle)


def anti(k):
    return ((0, 1), (2**k, 0))


def single(a):
    return packet([(a, 1, 1)])


def summarize(info):
    c = info.query
    return dict(problem=c.bind()[0].digest, p=c.prime, b=c.n, guard=info.guard,
                separated=info.sep, classes=info.classes, height=info.height,
                minor_bound=info.minor_bound, universal=info.universal, first=info.first,
                d=info.free, exponents=info.exps, delta=info.delta, lookahead=info.lookahead)


def check_images(info, roots, full_oracle=False):
    c = info.query
    problem, seed, _ = c.bind()
    m = info.first
    tower = continue_family(c, m + info.maximum + 1)
    check(tower.verify(), 'finite tower')
    stages = []
    last = {seed}
    brc = 0
    for layer in tower.layers:
        if layer.depth < m and not full_oracle:
            continue
        frames = {reconstruct(problem, seed, c.m, x)
                  for part in layer.pieces for x in part.module.points(limit=8192)}
        check(len(frames) == layer.count, 'overlap')
        if full_oracle and layer.depth > c.m:
            brc += len(last)*c.prime**3
            all_success = set().union(*(row_oracle(problem, s, layer.depth-1) for s in last))
            check(all_success == frames, 'exhaustive X6 BRC mismatch')
        last = frames
        if layer.depth >= m:
            check(len(frames) == info.size(roots, layer.depth), 'finite count')
            reduced = {problem.normalize_seed(f, m)[0] for f in frames}
            check(len(reduced) == info.size(roots, m, layer.depth-m), 'image mismatch')
            stages.append([layer.depth, len(frames), len(reduced)])
    return dict(reductions=stages, exhaustive_brc=brc)


def with_witnesses(query, seeds, *, finite=False, oracle=False):
    info = profile(query)
    depth, roots = info.certify(info.first, seeds)
    check(depth == info.first and roots == len(seeds), 'exact branch count')
    row = summarize(info)
    row.update(certified_at=depth, exact_keys=roots, counts=[info.size(roots, depth, k)
               for k in range(info.maximum+2)], infinite=roots*query.prime**(info.free*(depth-query.m)))
    check(row['counts'][-1] == row['infinite'], 'infinite image')
    if finite:
        row.update(check_images(info, roots, oracle))
    return row


def main():
    out = {}
    for n in (2, 6):
        for k in ((0, 1, 2, 3) if n == 2 else (0, 3)):
            c = Case.paired(single(anti(k)), 2, n=n)
            exact = [eye(n)]
            if not k:
                exact.append(block(((1, 0), (0, -1)), n))
            row = with_witnesses(c, exact, finite=n == 2, oracle=n == 2 and k == 1)
            q2 = (n//2)**2
            check(row['d'] == 2*q2-1 and row['exponents'] == (0,)*q2+(k,)*q2 and
                  row['lookahead'] == k+1, 'anti-diagonal formula')
            out[f'anti_{k}_{n}'] = row
        both = packet([(anti(1), F(1, 3), 1), (anti(2), F(2, 3), 1)])
        if n == 2:
            row = with_witnesses(Case.paired(both, 2, n=n), [eye(n)], finite=True)
            check(row['delta'] == (1, 1, 1, 0), 'shared scalar obstruction')
            out['joint'] = row
        for key, model, p, seed, correction in (
            ('odd', odd(), 3, I, 1), ('swap', swap(), 2, S, 1), ('toggle', toggle(), 2, I, 2)):
            row = with_witnesses(Case.paired(model, p, seed, n=n), [block(seed, n)], finite=n == 2)
            check(row['lookahead'] == correction, key)
            out[f'{key}_{n}'] = row
    # A large horizon even with guard zero.
    c = Case.paired(single(((1, 0), (0, 1+3**4))), 3, n=2)
    row = with_witnesses(c, [eye(2)])
    check(row['guard'] == 0 and row['exponents'] == (4, 4) and row['lookahead'] == 4,
          'unguarded long horizon')
    out['unguarded'] = row

    # A ternary scalar defect on two disjoint 3-cycles in the full X6 frame.
    a = [[int(i//3 == j//3 and (i-j) % 3 == 1) for j in range(6)] for i in range(6)]
    model = ControlPacket.from_edges(1, 0, 1, [(0, 0, 1, Affine(a, Z), 1)])
    row = with_witnesses(Case.paired(model, 3), [eye(6)])
    check(row['d'] == 11 and row['exponents'] == (0,)*24 and row['delta'] == (1, 0),
          'ternary projective defect')
    out['ternary_cycles'] = row
    # A non-rational root. The bound, not a rational frame certificate, decides it.
    left = single(((0, 2), (1, 0)))
    right = single(J)
    info = profile(Case.paired(left, 7, ((1, 0), (0, 3)), n=2, right=right))
    m, roots = info.certify()
    check(m == info.universal and roots == 1 and info.free == 1, 'seven-adic square root')
    out['sqrt2'] = dict(summarize(info), certified_at=m, exact_keys=roots, count=info.size(roots, m))
    # The determinant permits a local root. The joint equations eventually fail.
    right = single(((1, 0), (0, 2+3**5)))
    info = profile(Case.paired(single(((1, 0), (0, 2))), 3, n=2, right=right))
    m, roots = info.certify()
    check(m == 6 and roots == 0, 'delayed obstruction')
    out['obstruction'] = dict(summarize(info), certified_at=m, exact_keys=roots)
    # Two exact keys are necessary in the unguarded binary swap action.
    info = profile(Case.paired(single(J), 2, n=2))
    try:
        info.certify(info.first, [eye(2)])
    except ValueError as exc:
        check(str(exc) == 'uncovered finite descendants', 'unexpected error')
        out['incomplete_claim_rejected'] = True
    else:
        raise ValueError('forgotten negative unit')
    return out


if __name__ == '__main__':
    print(json.dumps(main(), sort_keys=True, indent=2))
