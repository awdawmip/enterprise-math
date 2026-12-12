"""Exact integer verifier. No private data, scientific packages, or external calls."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb
import json

if not __debug__:
    raise RuntimeError("The assertions must run. Do not use -O.")


def valuation(n):
    return (n & -n).bit_length()-1


def correction(n, t):
    return min(t, 1+(valuation(n)+2)//3)


def index_bits(n, t):
    return 3*n if t == 0 else 3*n-3-min(3*(t-1), valuation(n))


def history_bits(n, T):
    a = valuation(n)
    m = min(max(T-2, 0), a//3)
    return 3*n*T-3*(T-1)-3*m*(m+1)//2-a*max(0, T-2-m)


def step(q, rho):
    pairs = [divmod(x+r, 8) for x, r in zip(q, rho)]
    f = [p[0] for p in pairs]
    return ([x-f[i]+f[i-1] for i, x in enumerate(q)], [p[1] for p in pairs])


def exhaustive():
    reports = []
    for n, T in ((2, 3), (3, 2), (4, 1)):
        counts = Counter()
        for q0 in product(range(8**T), repeat=n):
            q, rho, history = q0, [0]*n, []
            for _ in range(T):
                q, rho = step(q, rho)
                history.extend(rho)
            counts[bytes(history)] += 1
        assert len(counts) == 1 << history_bits(n, T)
        fiber = 1 << (3*n*T-history_bits(n, T))
        assert set(counts.values()) == {fiber}
        prefixes = set(counts)
        for t in reversed(range(T)):
            frequencies = Counter(x[:-n] for x in prefixes)
            assert set(frequencies.values()) == {1 << index_bits(n, t)}
            prefixes = set(frequencies)
        if n % 2:
            for x in counts:
                for j in range(1, T+1):
                    assert (sum(x[(j-1)*n:j*n])-j*sum(x[:n])) % 8 == 0
        reports.append(dict(cells=n, steps=T, initial=(8**T)**n,
                            histories=len(counts), fiber=fiber))
    return reports


def bernstein(j):
    return [comb(j, k)*7**(j-k) for k in range(j+1)]


def second_difference(b):
    a = [0, 0]+b+[0, 0]
    return [a[i]-2*a[i-1]+a[i-2] for i in range(2, len(a))]


def kernel_test():
    count = 0
    for j in range(161):
        b = bernstein(j)
        m = j+2
        bm = bernstein(m)
        units = [0]+b+[0]
        first = [units[k]-units[k+1] for k in range(m)]
        bn = bernstein(m-1)
        assert all(x*(m-1)*7 == (8*k-(m-1))*bn[k] for k, x in enumerate(first))
        second = second_difference(b)
        for k, x in enumerate(second):
            y = 8*k-m
            assert x*m*(m-1)*49 == (y*y-6*y-7*m)*bm[k]
            count += 1
        assert sum(map(abs, second)) == 2*(max(first)-min(first))
    return count


def coefficients(n, T):
    """Row t (one-based) is the coefficient of rho^t in 8^T * error[0]."""
    rows = []
    for t in range(1, T):
        row = [0]*n
        for k, z in enumerate(second_difference(bernstein(T-1-t))):
            row[-k % n] -= 8**(t-1)*z
        rows.append(row)
    rows.append([8**(T-1)]+[0]*(n-2)+[-8**(T-1)])
    assert all(sum(row) == 0 for row in rows)
    return rows


def verify_run(q0, rows, expected=None):
    """Run the full original update, checking the independent binomial reference."""
    n, T = len(q0), len(rows)
    q, rho = list(q0), [0]*n
    mass, top = sum(q), max(q)
    value = 0
    requested = [0]*n
    paid = [0]*n
    assert min(q) >= 8
    for t, row in enumerate(rows):
        for i, x in enumerate(q):
            requested[i] += x
            paid[i] += (x+rho[i])//8
        q, rho = step(q, rho)
        assert sum(q) == mass and min(q) >= 8 and max(q) <= top+t+1
        assert max(q)+7 <= 8**T+T+14 < 1 << (3*T+2)
        assert all(0 <= r < 8 and requested[i]-8*paid[i] == r
                   for i, r in enumerate(rho))
        if expected is not None:
            assert rho == expected[t]
        value += sum(v*r for v, r in zip(row, rho))
    ideal = sum(z*q0[-k % n] for k, z in enumerate(bernstein(T)))
    assert value == 8**T*q[0]-ideal
    upper = 7*sum(sum(max(v, 0) for v in row) for row in rows)
    assert value <= upper
    assert n*value >= (n-2*correction(n, T-1))*upper
    if T < n:
        assert value == upper
    return dict(error=str(Fraction(value, 8**T)), envelope=str(Fraction(upper, 8**T)),
                attained=value == upper, initial_mass=mass, terminal_cell=q[0])


def triangular(n, T):
    assert n >= T+1
    rows = coefficients(n, T)
    q0 = [0]*n
    for t, row in enumerate(rows):
        q, rho = q0[:], [0]*n
        for _ in range(t+1):
            q, rho = step(q, rho)
        w = [0]*n
        for i in range(-T+t, 1):
            v = (7 if row[i] > 0 else 0)-rho[i]
            v -= sum(comb(t, k)*(-1)**(t-k)*w[i-k] for k in range(1, t+1))
            w[i] = (v*(-1)**t) % 8
        q0 = [x+y*8**t for x, y in zip(q0, w)]
    q0 = [x+8 for x in q0]
    report = verify_run(q0, rows)
    if n >= 512 and T == 10:
        assert max(q0)+T+7 < 2**31
        assert sum(q0) < 2**64
    report.update(cells=n, steps=T, initial_minus_T_to_zero=q0[-T:]+q0[:1])
    return report


def independent_lift(n, T):
    """Maintain generators of all possible changes of (q0,q^t) preserving the prefix.

    At layer t the two columns of a generator are reduced modulo 8^T and
    8^(T-t), respectively. Eliminate one residue site at a time by elementary
    operations. This computes the available congruences without using the
    predicted d_t, b_j or R_j to obtain the pivot valuations.
    """
    M = 8**T
    q0, q, rho = [0]*n, [0]*n, [0]*n
    B = [[int(i == j) for i in range(n)] for j in range(n)]
    C = [v[:] for v in B]
    rows = coefficients(n, T)
    observed = []
    bits = 0
    count = 0
    for t, row in enumerate(rows):
        m = 8**(T-t)
        d = correction(n, t)
        # Compare all current generators against the predicted annihilator.
        for j in range(d):
            b = min(3, valuation(n)+3-3*j)
            # R_j(Y)=(R_{j-1}(Y)-binom(n,j))/(Y-1).
            coeff = [comb(n-1-i, j) for i in range(n-j)]
            assert coeff[-1] == 1
            assert all(sum(u*v[-i] for i, u in enumerate(coeff)) % (1 << b) == 0
                       for v in C)
            count += n
        # Pick a least costly block by actual row coefficients.
        start = min(range(n), key=lambda i: sum(abs(row[(i+k) % n]) for k in range(d)))
        positions = [(start+k) % n for k in range(d, d+n)]
        layer_bits = 0
        for pos, i in enumerate(positions):
            pivot = min(range(n), key=lambda j: valuation(C[j][i] | 8))
            loss = valuation(C[pivot][i] | 8)
            if pos < n-d:
                assert loss == 0
            if loss == 3:
                continue
            g, factor = 1 << loss, 1 << (3-loss)
            R, U = C[pivot], B[pivot]
            iv = pow(R[i]//g, -1, factor)
            # Best digit allowed at i, given previous fixed positions.
            old = (q[i]+rho[i]) % 8
            desired = (7 if row[i] > 0 else 0)
            if pos < n-d:
                target = desired
            else:
                target = min(range(old % g, 8, g), key=lambda x: abs(desired-x))
            a = (target-old)//g*iv % factor
            if a:
                q0 = [(x+a*y) % M for x, y in zip(q0, U)]
                q = [(x+a*y) % m for x, y in zip(q, R)]
            assert (q[i]+rho[i]) % 8 == target
            # The kernel of this one congruence is generated by eliminating
            # other entries with the pivot, then scaling it by the index.
            for j, v in enumerate(C):
                if j == pivot or v[i] % 8 == 0:
                    continue
                a = v[i]//g*iv % factor
                B[j] = [(x-a*y) % M for x, y in zip(B[j], U)]
                C[j] = [(x-a*y) % m for x, y in zip(C[j], R)]
            B[pivot] = [(x*factor) % M for x in U]
            C[pivot] = [(x*factor) % m for x in R]
            layer_bits += 3-loss
        assert layer_bits == index_bits(n, t)
        bits += layer_bits
        q, rho = step(q, rho)
        q = [v % (m//8) for v in q]
        observed.append(rho)
        assert all(rho[i] == (7 if row[i] > 0 else 0) for i in positions[:n-d])
        for j, v in enumerate(C):
            assert all(x % 8 == 0 for x in v)
            C[j] = [((7*x+v[i-1])//8) % (m//8) for i, x in enumerate(v)]
    assert bits == history_bits(n, T)
    q0 = [x+8 for x in q0]
    report = verify_run(q0, rows, observed)
    if n <= 10:
        report["initial"] = q0
    report.update(cells=n, steps=T, history_bits=bits, moment_checks=count)
    return report


def lifts():
    cases = [(n, T) for n in range(2, 18) for T in range(1, 19)]
    cases += [(n, T) for n in (24, 32, 48, 64, 128, 256) for T in (4, 10, 21)]
    cases += [(2, 64), (3, 64), (4, 128), (8, 128), (10, 128), (16, 256)]
    totals = Counter()
    samples = []
    for n, T in cases:
        entry = independent_lift(n, T)
        totals.update(cases=1, layers=T, triangular_moment_checks=entry["moment_checks"],
                      exact_envelope=int(entry["attained"]),
                      nonwrapping=int(T < n))
        if (n, T) in ((2, 3), (3, 5), (4, 128), (10, 128), (128, 10), (256, 21)):
            samples.append(entry)
    return dict(totals=totals, samples=samples)


def portable(obj):
    # Keep integers outside the exact binary64 JSON range in decimal text.
    if isinstance(obj, dict):
        return {k: portable(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [portable(v) for v in obj]
    return str(obj) if isinstance(obj, int) and abs(obj) >= 2**53 else obj


def main():
    pilot_sizes = []
    for n, T in ((512, 4096), (8192, 4096), (8192, 65536), (512, 8192)):
        b = history_bits(n, T)
        assert sum(index_bits(n, t) for t in range(T)) == b
        pilot_sizes.append(dict(cells=n, steps=T, history_bits=b, freely_fixed_faces=n-correction(n, T-1),
                                input_bits_per_cell_at_least=(b+n-1)//n))
    checked = [triangular(T+1, T) for T in range(1, 33)]
    out = dict(exhaustive=exhaustive(), second_difference_checks=kernel_test(),
               linear_lifts=lifts(), nonwrapping_direct=len(checked),
               width_examples=[triangular(n, 10) for n in (512, 8192)],
               size_formulas_only=pilot_sizes)
    print(json.dumps(portable(out), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
