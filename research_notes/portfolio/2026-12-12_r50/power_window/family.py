"""Small certificates for a whole family of complete CRT supports.

No enumeration of the large right half is needed for the existence proof.
Every phase is constructed by CRT on the three unused primes.
"""
from collections import Counter
import json
from math import prod
from bisect import bisect_left

from window import Q, RankMask, prepare, support


def cyclic_image(m):
    return support(35, m, Counter())


def unit_cases():
    A = cyclic_image(127)
    assert len(A) == 64
    differences = Counter()
    for scale in range(1, 127):
        a, b = sorted(scale * t % 127 for t in A)[:2]
        differences[b - a] += 1
    assert max(differences) == 6
    minima, periods = {}, {}
    for p in (271, 421):
        assert pow(35, (p - 1) // 2, p) == 1
        counts = []
        for scale in range(1, p):
            signs, consecutive = triples(p, scale)
            for r in range(1, 127):
                displacement = 1 + r * pow(127, -1, p)
                counts.append(sum(signs[(j + displacement) % p] == p - 1 for j in consecutive))
        minima[p] = min(counts)
        assert minima[p] >= 1
        val = 1
        for h in range(1, prod(Q) + 1):
            val = val * p % prod(Q)
            assert all((g * val + 127) % prod(Q) for g in range(1, 7))
            if val == 1:
                periods[p] = h
                break
        assert p in periods
    return {"left_first_gap_census": dict(differences), "min_count_for_alignment": minima,
            "scale_remainder_cases": 126 * (270 + 420), "periods_mod_65231": periods}


def triples(p, scale):
    # Euler's criterion, with zero neither a primitive hit nor a miss.
    legendre = [pow((scale * j) ** 2 - 4 * 35, (p - 1) // 2, p) for j in range(p)]
    return legendre, [j for j in range(p - 2) if legendre[j] == legendre[j + 1] == legendre[j + 2] == 1]


def size(p, e):
    return (p - 3) * p ** (e - 1) // 2 + 2 + (p - 1) * sum(
        p ** (e - 2 * j - 1) for j in range(1, (e - 1) // 2 + 1))


def row_rank(n, p, e, step):
    """Signed rank below n. Compute only the two endpoints needed for alignment.

    Each residue cylinder either terminates, or follows a discriminant root
    to the next digit. There are exactly two such roots per positive depth.
    """
    m = p ** e
    periods, limit = divmod(n, m)
    rank = periods * size(p, e)
    roots = [0]
    place = 1
    for depth in range(e):
        children = []
        for root in roots:
            for digit in range(p):
                a = root + digit * place
                unit_digit = (((step * a) ** 2 - 140) // place) % p
                if not unit_digit:
                    children.append(a)
                    if depth + 1 == e:
                        rank += a < limit
                elif depth % 2 == 0 and pow(unit_digit, (p - 1) // 2, p) == 1:
                    rank += (limit - 1 - a) // (p * place) + 1
        assert len(children) == 2
        roots = children
        place *= p
    return rank


def certificate(e, t, *, materialize=False):
    assert e >= 1 and t >= 1
    a, b = sorted(((271, e), (421, t)), key=lambda pair: size(*pair))
    p, exponent = b
    small, large = a[0] ** a[1], p ** exponent
    assert large >= 421
    R = prod(Q)
    right = small * large
    M = 127 * right
    width = 100 * right
    U = sorted(right * (v * pow(right, -1, 127) % 127) for v in cyclic_image(127))
    gap = U[1] - U[0]
    # 36 is the image of the unit 1. Choose a real row without its full table.
    x = M // small * (36 * pow(M // small, -1, small) % small)
    step = M // large
    D = (width + U[-1] - U[1]) // step
    signs, positions = triples(p, step % p)
    j0 = next(k for k in positions if signs[(k + 1 - D) % p] == p - 1)
    def location(k):
        return row_rank(k, p, exponent, step) - row_rank(k + 1 - D, p, exponent, step)
    before = location(j0)
    assert location(j0 + 1) == before + 1
    j = j0 + (before % 2)
    offset = before + (before % 2)
    assert offset >= 0 and not offset % 2
    v1, v2 = x + j * step, x + (j + 1) * step
    delta = v2 - v1
    assert 0 < delta < right <= gap <= 6 * right
    q3 = next(q for q in Q if (gap + delta) % q)
    shifts = dict(zip([q for q in Q if q != q3] + [q3], (gap, delta, gap + delta)))
    S = {q: cyclic_image(q) for q in Q}
    shift = 0
    for q, h in shifts.items():
        assert h % q
        y = next(r for r in sorted(S[q]) if (r - h) % q not in S[q])
        target = (y - U[1] - v2) * pow(M, -1, q) % q
        shift += target * (R // q) * pow(R // q, -1, q)
    shift %= R
    stop = U[1] + v2 + shift * M
    start = stop - width
    E, c = start - start % M, start % M
    pair = (v1 + shift * M - E, v2 + shift * M - E)
    f = lambda T: all(T % q in S[q] for q in Q)
    assert f(stop) and not any(f(stop - h) for h in shifts.values())
    windows = [(bisect_left(U, c - v), bisect_left(U, c + width - v)) for v in pair]
    assert windows == [(0, 2), (0, 1)]
    assert E + U[1] + pair[1] == stop and pair[0] < pair[1]
    result = dict(e=e, t=t, long_prime=p, gap_units=gap // right, delta_units=1,
                  triple_start=j0, selected_start=j, zero_based_position=offset,
                  end_shift=shift, endpoint_mod_65231=stop % R,
                  input_period_bits=M.bit_length(), spurious_envelope_hits=1)
    if materialize:
        obj = prepare("witness", 35, [[127], [], [small], [large]], start, width)
        assert x in obj.X and U == obj.U
        row = next(b for b in obj.blocks(10**6, Counter()) if pair[0] in b)
        loc = row.index(pair[0])
        assert row[loc:loc+2] == pair and loc == offset
        assert pair in obj.blocks(2, Counter())
        assert all(start <= E + U[r] + v < stop for v, (lo, hi) in zip(pair, windows)
                   for r in range(lo, hi))
        assert any(f(E + u + v) for u in U[:2] for v in pair)
        for reflect in (False, True):
            index = RankMask(obj, reflect)
            assert not any(list(index.matches(v, lo, hi, Counter()))
                           for v, (lo, hi) in zip(pair, windows))
        result.update(L=start, W=width, row_x=x, block=pair,
                      starts_on_original_even_boundary=(loc % 2 == 0),
                      U_first_two=U[:2], endpoint=stop)
    return result


def main():
    result = unit_cases()
    checks = 0
    for p, scale in ((271, 127 * 421), (421, 127 * 271)):
        for exponent in (1, 2):
            m = p ** exponent
            image = sorted((z * pow(scale, -1, m)) % m for z in cyclic_image(m))
            assert len(image) == size(p, exponent)
            for n in (-3 * m - 1, -m, -17, -1, 0, 1, 7, m // 2, m, 2 * m + 13):
                a, b = divmod(n, m)
                assert row_rank(n, p, exponent, scale) == a * len(image) + bisect_left(image, b)
                checks += 1
    result["signed_rank_dense_checks"] = checks
    result["sample_witnesses"] = [
        certificate(e, t, materialize=(e, t) == (1, 1))
        for e, t in ((1, 1), (2, 1), (1, 2), (2, 2), (5, 3), (17, 26), (128, 130))]
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
