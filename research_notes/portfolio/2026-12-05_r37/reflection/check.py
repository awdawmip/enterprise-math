"""Check cyclic rank folding against direct marks, using public integers only."""
import json
from itertools import product
from math import comb, isqrt


def prefix(bits):
    result = [0]
    for bit in bits:
        result.append(result[-1] + bit)
    return result


def enumerative(half):
    chosen = [i for i, bit in enumerate(half) if bit]
    h, k = len(half), len(chosen)
    word = sum(comb(i, j) for j, i in enumerate(chosen, 1))
    states = comb(h, k)
    assert 0 <= word < states
    remainder, ceiling = word, h - 1
    decoded = [0] * h
    for j in range(k, 0, -1):
        while comb(ceiling, j) > remainder:
            ceiling -= 1
        decoded[ceiling] = 1
        remainder -= comb(ceiling, j)
        ceiling -= 1
    assert remainder == 0 and decoded == list(half)
    return (states - 1).bit_length()


def folded_prefix(t, f0, counts, end):
    assert 0 <= end <= t
    h = t // 2
    if end == 0:
        return 0
    if end <= h + 1:
        return f0 + counts[end - 1]
    return f0 + 2 * counts[h] - counts[t - end]


def verify_generic():
    cases = 0
    for t in range(1, 14, 2):
        h = t // 2
        for half in product((0, 1), repeat=h + 1):
            bits = list(half) + list(reversed(half[1:]))
            direct = prefix(bits)
            counts = prefix(half[1:])
            enumerative(half[1:])
            assert [folded_prefix(t, half[0], counts, r) for r in range(t + 1)] == direct
            assert all(direct[r] + direct[t + 1 - r] == direct[t] + half[0]
                       for r in range(1, t + 1))
            cases += 1
    return cases


def verify_qr(n, m=225):
    squares = {x * x % m for x in range(m)}
    raw = [int((x * x - n) % m in squares) for x in range(m)]
    t = next(d for d in range(1, m + 1) if m % d == 0 and raw == raw[:d] * (m // d))
    f0 = raw[0]
    counts = prefix(raw[1:t // 2 + 1])
    total = f0 + 2 * counts[-1]

    def before(y):
        q, r = divmod(y, t)
        return q * total + folded_prefix(t, f0, counts, r)

    c = isqrt(n - 1) + 1
    for start in range(m):
        direct_count = 0
        frozen_count = 0
        for length in range(1, m + 1):
            direct_count += raw[(start + length - 1) % m]
            frozen_count += raw[(c + start + length - 1) % m]
            assert before(start + length) - before(start) == direct_count
            assert before(c + start + length) - before(c + start) == frozen_count
    payload = enumerative(raw[1:t // 2 + 1])
    return {'public_N': n, 'period': t, 'ones_in_period': total,
            'f0': f0, 'positive_half_ones': counts[-1],
            'fixed_weight_payload_bits': payload,
            'with_f0_and_weight_bits': 1 + (t // 2).bit_length() + payload,
            'generic_reflection_bits': 1 + t // 2, 'windows_per_coordinate': m * m}


if __name__ == '__main__':
    print(json.dumps({'generic_vectors': verify_generic(),
                      'circular_windows': [verify_qr(n) for n in (77, 91, 119, 217)]},
                     indent=2))
