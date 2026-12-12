"""Test a separate harmonic prediction. No JT2 coefficient code in this path."""
from functools import lru_cache
from hashlib import sha256
import json
from math import comb
from pathlib import Path


@lru_cache(maxsize=4)
def sums(n, d):
    out = []
    for k in range(d):
        a = n**(k+1) - sum(comb(k+1, i)*s for i, s in enumerate(out))
        assert a % (k+1) == 0
        out.append(a // (k+1))
    return out


def harmonic(p, d):
    m = p**d
    t = m//3
    total = 0
    for b in range(1, p):
        powers = sums((t-b)//p+1, d)
        u = pow(b, -1, m)
        factor = u*u % m
        for k, s in enumerate(powers):
            total += (k+1) * factor * (s % m)
            factor = -p*u*factor % m
    return total % m


def run():
    source = Path(__file__).with_name("results.json").read_bytes()
    answers = json.loads(source)["answers"]
    rows = {}
    count = exact_count = 0
    for key, a in answers.items():
        p = int(key)
        d = a["precision"]
        exact = []
        for j in range(1, d+1):
            m = p**j
            h = harmonic(p, j)
            if m <= 1000000:
                assert h == sum(pow(x, -2, m) for x in range(1, m//3+1) if x % p) % m
                exact_count += 1
                exact.append(j)
            pred = (-5 * (1 if m % 3 == 1 else -1) * h * pow(6, -1, m)) % m
            if j > 1:
                assert pred % (m//p) == prev
            prev = pred
            if a["c"] % m != pred:
                raise AssertionError((p, j, a["c"] % m, pred))
            count += 1
        rows[p] = dict(d=d, H=h, predicted_c=pred, direct_inverse_sum=exact)
    return dict(hypothesis_only=True, source_sha256=sha256(source).hexdigest(),
                direct_checks=exact_count, comparisons=count, rows=rows)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    print(json.dumps(run(), sort_keys=True, indent=2))
