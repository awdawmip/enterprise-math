"""Paired-window certificates for the integer CRT trace observer.

A clipped right row is streamed in ascending order. Each supported left rank
is a different bit, not a residue class. No list of base candidates is used by
the packed methods. The direct, point, envelope and packed scans are separate.
"""
from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
from itertools import islice
from math import gcd, isqrt, prod


if not __debug__:
    raise RuntimeError("Run with assertions enabled")

Q = (37, 41, 43)
WORD = 64
ALL = (1 << WORD) - 1


def support(N, q, stats):
    """Complete Boolean unit trace, including all duplicate-image work."""
    stats["unit_trials"] += q
    seen = set()
    for x in range(q):
        if gcd(x, q) == 1:
            stats["unit_inverse_multiply_add_mod"] += 1
            seen.add((x + N * pow(x, -1, q)) % q)
    stats["unit_image_entries"] += len(seen)
    return seen


def ordered(values, stats, field):
    class Key(int):
        def __lt__(self, other):
            stats[field] += 1
            return int.__lt__(self, other)
    return sorted(values, key=Key)


def lower_bound(values, target, stats, field):
    i, j = 0, len(values)
    while i < j:
        k = (i + j) // 2
        stats[field] += 1
        if values[k] < target:
            i = k + 1
        else:
            j = k
    return i


def prepare(name, N, groups, L, width):
    """Build complete projections. Pay for materializing and sorting U."""
    stats = Counter()
    moduli = sum((list(g) for g in groups), [])
    assert len(groups) == 4 and all(q >= 2 for q in moduli)
    M = prod(moduli)
    assert N > 0 and gcd(M, N) == gcd(prod(Q), M * N) == 1
    assert all(gcd(q, M // q) == 1 for q in moduli)
    assert 0 < width <= M
    S = {q: support(N, q, stats) for q in Q}
    c = L % M
    xy = []
    for group in groups:
        z = [0]
        for q in group:
            D = M // q
            basis = D * pow(D, -1, q)
            stats["crt_basis_inverses"] += 1
            local = ordered(support(N, q, stats), stats, "local_sort_comparisons")
            xs = [(a * basis) % M for a in local]
            stats["projection_multiply_mod"] += len(xs)
            z = [(old + x) % M for old in z for x in xs]
            stats["projection_add_mod"] += len(z)
        xy.append(ordered(z, stats, "projection_sort_comparisons"))
    left = [(x + y) % M for x in xy[0] for y in xy[1]]
    stats["left_pair_add_mod"] += len(left)
    U = ordered(left, stats, "U_sort_comparisons")
    # The first two lists are no longer needed after forming U.
    X, Y = sorted(xy[2:], key=len)
    stats["four_sizes"] = list(map(len, xy))
    stats["projection_slots"] = sum(map(len, xy))
    stats["sort_U_elements"] = len(left)
    stats["persistent_projected_integers"] = len(U) + len(X) + len(Y) + sum(map(len, S.values()))
    return Instance(name, N, M, L - c, c, width, U, X, Y, S, stats)


@dataclass
class Instance:
    name: str
    N: int
    M: int
    E: int
    c: int
    width: int
    U: list
    X: list
    Y: list
    S: dict
    setup: Counter

    def blocks(self, size, flow):
        """Ascending x+Y+kM, with a separate final short block for every x."""
        assert size >= 1
        start = self.c - self.U[-1]
        stop = self.c + self.width - self.U[0]
        for x in self.X:
            def rank(edge):
                flow["row_endpoint_divmod"] += 1
                j, rem = divmod(edge - x, self.M)
                return j * len(self.Y) + lower_bound(self.Y, rem, flow, "row_endpoint_comparisons")

            def stream():
                for r in range(rank(start), rank(stop)):
                    j, idx = divmod(r, len(self.Y))
                    flow["row_value_divmod_multiply_two_adds"] += 1
                    yield x + self.Y[idx] + j * self.M

            source = stream()
            while block := tuple(islice(source, size)):
                yield block


class RankMask:
    """Three banks indexed by a channel phase and a 64-position rank word."""
    def __init__(self, obj, reflect):
        self.obj = obj
        self.idx = {}
        U = obj.U
        a = len(U)
        self.pivot = a + int(U[0] == 0)
        self.cut = (self.pivot + 1) // 2 if reflect else a
        used = (self.cut + WORD - 1) // WORD
        if reflect:
            # Fail closed on a general, non-sign-symmetric abstract input.
            assert all(U[i] + U[self.pivot - 1 - i] == obj.M for i in range(self.cut, a))
            assert all(all((-x) % q in obj.S[q] for x in obj.S[q]) for q in Q)
        wraps = 0
        for q in Q:
            bank = [[0] * used for _ in range(q)]
            for i in range(self.cut):
                w, bit = i >> 6, 1 << (i & 63)
                r = U[i] % q
                for allowed in obj.S[q]:
                    shift = allowed - r
                    if shift < 0:
                        shift += q
                        wraps += 1
                    bank[shift][w] |= bit
            self.idx[q] = bank
        self.setup = {
            "indexed_ranks": self.cut,
            "symmetry_equalities": (a - self.cut + sum(map(len, obj.S.values()))) if reflect else 0,
            "symmetry_mods": sum(map(len, obj.S.values())) if reflect else 0,
            "zeroed_u64_slots": sum(Q) * used,
            "rank_mods_and_bit_positions": self.cut * len(Q),
            "subtract_compare_lookup_or_store": self.cut * sum(map(len, obj.S.values())),
            "negative_shift_additions": wraps,
        }

    def pieces(self, lo, hi):
        if lo < self.cut:
            yield lo, min(hi, self.cut), False
        if hi > self.cut:
            yield self.pivot - hi, self.pivot - max(lo, self.cut), True

    def matches(self, v, lo, hi, stats):
        if lo == hi:
            return
        for i, j, mirror in self.pieces(lo, hi):
            assert 0 <= i < j <= self.cut
            phase = self.obj.E + v
            if mirror:
                phase = -phase - self.obj.M
                stats["mirrored_pieces"] += 1
            h, k, m = (self.idx[q][phase % q] for q in Q)
            stats["phase_mods"] += len(Q)
            stats["pieces"] += 1
            for word in range(i >> 6, ((j - 1) >> 6) + 1):
                base = word << 6
                low = max(i - base, 0)
                high = min(j - base, WORD)
                numeric = (ALL >> (WORD - high)) & ((ALL << low) & ALL)
                # All three channels refer to exactly the same rank and v.
                hit = numeric & h[word] & k[word] & m[word]
                stats["tested_words"] += 1
                if hit:
                    stats["kept_words"] += 1
                    yield v, base, mirror, hit

    def emit(self, kept, stats):
        # This is the first visit to a surviving pair. Empty blocks bypass it.
        for v, base, mirror, hits in kept:
            while hits:
                bit = hits & -hits
                hits ^= bit
                rank = base + bit.bit_length() - 1
                if mirror:
                    rank = self.pivot - 1 - rank
                    stats["mirrored_outputs"] += 1
                stats["emitted_set_bits"] += 1
                yield self.obj.E + v + self.obj.U[rank]


def scan(obj, size, method):
    """Return observations for an external comparison, never as an input."""
    assert method in ("direct", "point", "envelope", "rank", "mirror")
    packed = method in ("rank", "mirror")
    index = RankMask(obj, method == "mirror") if packed else None
    if index is not None:
        setup = index.setup
    else:
        setup = {}
    flow = Counter()
    all_out = []
    raw = [] if method == "direct" else None
    records = []
    for block in obj.blocks(size, flow):
        stats = Counter()
        keep = []
        n_before = len(all_out)
        detected_points = 0
        marked = False

        def clip(start, stop):
            stats["clip_calls"] += 1
            return (lower_bound(obj.U, obj.c - stop, stats, "clip_comparisons"),
                    lower_bound(obj.U, obj.c + obj.width - start, stats, "clip_comparisons"))

        def test(i, v, stage):
            # Count each modular predicate even on the failed prefix.
            stats[stage + "_pairs"] += 1
            T = obj.E + obj.U[i] + v
            for q in Q:
                stats[stage + "_mods"] += 1
                if T % q not in obj.S[q]:
                    return None
            return T

        if method == "envelope":
            # Left-major, channels 37,41,43 in order, including short blocks.
            l, r = clip(block[0], block[-1])
            marked = not any(test(i, v, "diag") is not None
                             for i in range(l, r) for v in block)
        if not marked:
            for v in block:
                l, r = clip(v, v)
                if packed:
                    count = len(keep)
                    keep.extend(index.matches(v, l, r, stats))
                    detected_points += len(keep) == count
                    continue
                if method == "point":
                    if not any(test(i, v, "diag") is not None for i in range(l, r)):
                        detected_points += 1
                        continue
                if raw is not None:
                    raw.extend(obj.E + v + obj.U[i] for i in range(l, r))
                start = len(all_out)
                for i in range(l, r):
                    T = test(i, v, "scan")
                    if T is not None:
                        all_out.append(T)
                if method == "direct" and len(all_out) == start:
                    detected_points += 1
            if packed:
                marked = not keep
                stats["records_in_block"] = len(keep)
                all_out.extend(index.emit(keep, stats))
            elif method == "point":
                marked = detected_points == len(block)
        else:
            detected_points = len(block)
        # External evidence only. All words and verdicts above were obtained
        # without this record or a direct scan of the candidate list.
        records.append((block, marked, detected_points, len(all_out) - n_before, stats))
    return setup, flow, records, all_out, raw


def checksums(values, stats, field):
    values = ordered(values, stats, field)
    assert all(x < y for x, y in zip(values, values[1:]))
    dig = sha256()
    for value in values:
        dig.update((str(value) + "\n").encode())
    return {"count": len(values), "minimum": min(values, default=None),
            "sha256": dig.hexdigest(), "maximum": max(values, default=None)}


def reconstruct_factors(values, N, stats):
    out = []
    for T in values:
        stats["discriminants"] += 1
        if T < 0:
            continue
        d = T * T - 4 * N
        if d < 0:
            continue
        stats["integer_square_roots"] += 1
        r = isqrt(d)
        if r * r == d and (T - r) % 2 == 0:
            x, y = (T - r) // 2, (T + r) // 2
            stats["product_checks"] += 1
            if 1 < x <= y and x * y == N:
                out.append((T, x, y))
    return sorted(out)
