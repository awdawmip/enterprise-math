"""Replay filters and prove the exact symbolic identities on surviving word pairs."""
from collections import Counter
from pathlib import Path
from hashlib import sha256
import json

HERE = Path(__file__).resolve().parent


def labels(s):
    n = k = inv = 0
    for b in s:
        if b == "1":
            k += 1
        else:
            inv += k
        n += 1
    return k, inv


def histogram(n):
    table = {(0, 0): 1}
    for _ in range(n):
        new = Counter()
        for (k, b), mult in table.items():
            new[k+1, b] += mult
            new[k, b+k] += mult
        table = new
    return table


def read(n):
    data = json.loads((HERE/f'scan{n}.json').read_text())
    assert data['n'] == n and data['d'] == (11 if n == 16 else 12)
    counts = histogram(n)
    assert len(counts) == data['bins']
    assert max(counts.values()) == data['largest']
    assert sum(counts.values()) == data['count'] == 1 << n
    assert sum(c*(c-1)//2 for c in counts.values()) == data['within_bin_pairs']
    pairs = {(format(a, f'0{n}b'), format(b, f'0{n}b')) for a, b in data['matches']}
    assert len(pairs) == len(data['matches'])
    assert len({s for pair in pairs for s in pair}) == 2*len(pairs)
    assert all(a < b and labels(a) == labels(b) for a, b in pairs)
    return pairs


def core(a, b):
    while a[0] == b[0]:
        a, b = a[1:], b[1:]
    while a[-1] == b[-1]:
        a, b = a[:-1], b[:-1]
    return a, b


def lifts(cores, length):
    out = set()
    for a, b in cores:
        extra = length-len(a)
        if extra < 0:
            continue
        for k in range(1 << extra):
            context = format(k, f'0{extra}b') if extra else ''
            for j in range(extra+1):
                u, v = context[:j], context[j:]
                out.add((u+a+v, u+b+v))
    return out


def matrix(word, d):
    # Polynomial coefficients in z = A, with B = 1. Every entry (i,j)
    # comes from a homogeneous polynomial of total degree i-j.
    mat = [[[int(i == j)] + [0]*(i-j) for j in range(i+1)] for i in range(d)]
    for bit in word[::-1]:
        shift = int(bit == '0')
        for j in range(d):
            previous = mat[j][j]
            diff = [0]
            for i in range(j+1, d):
                updated = [0]*(i-j+1)
                for k, (x, y) in enumerate(zip(previous, diff)):
                    updated[k+shift] = x-(i-1)*y
                previous = mat[i][j]
                mat[i][j] = [x+y for x, y in zip(previous, updated)]
                diff = updated
    return mat


def evaluate(a, z):
    t = 0
    for v in a[::-1]:
        t = t*z+v
    return t


def no_rational_root(a):
    for p in range(2, 2000):
        if a[-1] % p == 0 or any(p % k == 0 for k in range(2, p)):
            continue
        if all(evaluate(a, i) % p != 0 for i in range(p)):
            return p
    raise ArithmeticError("Need a different certificate")


def certify(pair, m):
    a, b = pair
    x, y = matrix(a, m+1), matrix(b, m+1)
    assert x[:m] == y[:m] and x[m][1:] == y[m][1:]
    delta = [u-v for u, v in zip(x[m][0], y[m][0])]
    assert not delta[0] and not delta[-1] and evaluate(delta, 1) == 0
    assert evaluate(delta, 2)
    # Strip the two obvious factors z and (z-1), with trailing zeros removed.
    reduced = []
    v = 0
    for c in delta[1:]:
        v -= c
        reduced.append(v)
    while not reduced[-1]:
        reduced.pop()
    for j in range(1, len(delta)):
        assert delta[j] == ((reduced[j-2] if 2 <= j <= len(reduced)+1 else 0) -
                             (reduced[j-1] if j <= len(reduced) else 0))
    return dict(pair=pair, length=len(a), first_distinct_diagonal=m, value_at_2=evaluate(delta, 2),
                reduced_coefficients_low_first=reduced, prime_excluding_roots=no_rational_root(reduced))


def run():
    warmup = read(16)
    assert len(warmup) == 2
    control = [certify(pair, 11) for pair in sorted(warmup)]
    all32 = read(32)
    cores = {core(*pair) for pair in all32}
    assert Counter(len(a) for a, b in cores) == {30: 4, 31: 8, 32: 4}
    assert lifts(cores, 32) == all32
    assert lifts(cores, 30) == read(30)
    exact = [certify(pair, 13) for pair in sorted(cores, key=lambda p: (len(p[0]), p))]
    return dict(scan_cpp_sha256=sha256((HERE/'scan.cpp').read_bytes()).hexdigest(),
                control_d11=control, collision_counts={n: len(lifts(cores, n)) for n in range(29, 33)},
                exact_symbolic_cores=exact)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions must be enabled')
    print(json.dumps(run(), sort_keys=True, indent=2))
