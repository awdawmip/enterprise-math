"""Generate only the finite public synthetic cases in plan.md (stdlib)."""
import hashlib
from math import isqrt
from pathlib import Path

SCALES = (512, 1024, 2048, 4096, 8192, 16384)
SIZE = 512
DIGEST = 'eb102772ab3a95125e4ff28eaf3cb376df1ec40228ec78a5330e2ee0a1ea3aa6'


def widths(b):
    return [15 * b // 512 << j for j in range(5)] + [120, 180, 240, 256]


def draw(b, i, label, m):
    for t in range(100):
        text = f'EM-R50-X6FAC/20261212/{b}/{i}/{label}/{t}'
        z = int.from_bytes(hashlib.sha256(text.encode('ascii')).digest(), 'big')
        if z < (1 << 256) // m * m:
            return z % m
    raise RuntimeError('rejection limit')


def cases():
    assert hashlib.sha256(Path(__file__).with_name('plan.md').read_bytes()).hexdigest() == DIGEST
    for b in SCALES:
        primes = [p for p in range(b, 2*b) if all(p % j for j in range(2, isqrt(p)+1))]
        m = len(primes)
        for i in range(SIZE):
            a = draw(b, i, 'first', m)
            c = draw(b, i, 'next', m-1)
            p, q = sorted((primes[a], primes[c+(c >= a)]))
            assert p < q
            cells = list(range(256))
            sel = [cells.pop(draw(b, i, f'cell-{j}', len(cells))) for j in range(16)]
            yield b, i, p, q, sel


if __name__ == '__main__':
    print('static const Case inputs[] = {')
    for b, i, p, q, sel in cases():
        print('{%d,%d,%d,{%s}},' % (b, i, p*q, ','.join(map(str, sel))))
    print('};')
