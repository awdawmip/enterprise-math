"""One-coordinate and overlap-only direct readout on the archived typed N=21 bank.

Run with fresh conditionally uniform bits for exact sampling. No call to a
full row evaluator, preparation trajectory, or previous label in Query.
"""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "qft_cert"))
from receipts import Endpoints, TypedColumns, checked_bank, load_inputs


EMPTY = frozenset()
D = 61
MODES = ("paired_rows", "contrast", "coarse", "coordinate")


class Program:
    def __init__(self):
        case, compilation = load_inputs()
        oracle = case["prefix_evidence"][-1]["oracle"]
        self.typed = TypedColumns(oracle["typed_modular_certificates"])
        self.bank = checked_bank(oracle["phase_bindings"], oracle["native_two_H4_binding"],
                                 compilation)
        self.endpoints = Endpoints()
        self.fan = {}
        for m, (_, cols) in self.bank.items():
            self.fan[m] = tuple(frozenset(j for j, a in enumerate(v) if a) for v in cols)
        self.schedule = self.typed.schedule


class Query:
    """Fresh memo per (h,z). All addresses are generated on demand."""
    def __init__(self, program, h, z):
        if len(h) >= len(program.schedule) or set(h) - {"0", "1"}:
            raise ValueError("invalid prefix")
        self.h, self.z = h, z
        self.program = program
        self.calls = Counter()
        self.memo = {}
        self.max_bits = 0

    def keep(self, key, x):
        assert key not in self.memo
        self.memo[key] = x
        self.calls[key[0]] += 1
        if isinstance(x, F):
            self.max_bits = max(self.max_bits, x.denominator.bit_length(),
                                abs(x.numerator).bit_length())
        return x

    def obs(self, tag, terms):
        self.calls["signed_observer"] += 1
        terms = tuple(term for term in terms if all(term))
        if terms and not (len(terms) == 1 and len(terms[0]) == 1):
            n = len(terms) + 3
            self.calls["nonwire_graphs"] += 1
            self.calls["uncached_kernel_products"] += 3 * n**3
            self.calls["uncached_graph_entries"] += n**2
        return self.program.endpoints.evaluate(tag, terms)

    def pred(self, h, z):
        key = ("inverse", h, z)
        if key in self.memo:
            return self.memo[key]
        return self.keep(key, self.program.typed.lookup(len(h), z, inverse=True))

    def phases(self, h):
        key = ("phase_list", h)
        if key in self.memo:
            return self.memo[key]
        return self.keep(key, tuple(len(h) - j + 1 for j, b in enumerate(h) if b == "1"))

    def support(self, h, z, k=0):
        """Support of v_h(z) after first k ordered phase words, conservative."""
        key = ("support", h, z, k)
        if key in self.memo:
            return self.memo[key]
        if k:
            a = self.support(h, z, k - 1)
            fan = self.program.fan[self.phases(h)[k - 1]]
            out = EMPTY.union(*(fan[u] for u in a))
        elif h:
            x, y, _, _ = self.arms(h[:-1], z)
            out = x | y
        else:
            out = frozenset([0]) if z == 1 else EMPTY
        return self.keep(key, out)

    def arms(self, h, z):
        u, k = self.pred(h, z), len(self.phases(h))
        return self.support(h, z), self.support(h, u, k), u, k

    def scalar(self, h, z, j, k=0):
        if j not in self.support(h, z, k):
            return F()
        key = ("scalar", h, z, j, k)
        if key in self.memo:
            return self.memo[key]
        if k:
            m = self.phases(h)[k-1]
            den, cols = self.program.bank[m]
            self.calls[f"phase_{m}_outputs"] += 1
            src = [(u, cols[u][j]) for u in sorted(self.support(h, z, k-1))
                   if cols[u][j]]
            self.calls[f"phase_{m}_terms"] += len(src)
            out = self.obs("phase_coordinate", ((self.scalar(h, z, u, k-1), a)
                                                  for u, a in src)) / den
        elif h:
            x, y = self.pair(h[:-1], z, j)
            out = self.obs("child_coordinate", ((x,), (y if h[-1] == "0" else -y,))) / 2
        else:
            assert z == 1 and j == 0
            out = F(1)
        return self.keep(key, out)

    def pair(self, h, z, j):
        u, k = self.pred(h, z), len(self.phases(h))
        return self.scalar(h, z, j), self.scalar(h, u, j, k)

    def norm(self, h, z):
        key = ("energy", h, z)
        if key in self.memo:
            return self.memo[key]
        if not h:
            out = F(int(z == 1))
        else:
            parent = h[:-1]
            s = self.sum_energy(parent, z)
            d = self.dot(parent, z)
            out = self.obs("child_energy", ((s,), (2 if h[-1] == "0" else -2, d))) / 4
        assert out >= 0
        return self.keep(key, out)

    def dot(self, h, z):
        x, y, _, _ = self.arms(h, z)
        return self.obs("overlap", (self.pair(h, z, j) for j in sorted(x & y)))

    def sum_energy(self, h, z):
        return self.obs("two_energies",
                        ((self.norm(h, z),), (self.norm(h, self.pred(h, z)),)))

    def segments(self, mode, *, trusted=False):
        """Yield (label, mass, remaining before trial, P[bit=0 | chosen]).

        Consume only until the first successful trial. trusted is reserved
        for a positive endogenous proposal, checked by induction.
        """
        assert mode in MODES
        h, z = self.h, self.z
        a, b, _, _ = self.arms(h, z)
        overlap = sorted(a & b)
        if not a and not b:
            raise ValueError("inconsistent empty proposal")
        if not overlap and mode != "coordinate" and trusted:
            yield None, F(1), F(1), F(1, 2)
            return
        if mode == "paired_rows" and overlap:
            pairs = [self.pair(h, z, j) for j in sorted(a | b)]
            s = self.obs("full_energy", ((u, u) for pair in pairs for u in pair))
            d = self.obs("full_dot", pairs)
        else:
            s = self.sum_energy(h, z)
        if s <= 0:
            raise ValueError("inconsistent zero-energy proposal")
        if not overlap and mode != "coordinate":
            yield None, F(1), F(1), F(1, 2)
            return
        if mode in ("contrast", "paired_rows"):
            if mode == "contrast":
                d = self.dot(h, z)
            p = self.obs("contrast_mass", ((s/2,), (d,))) / s
            assert 0 <= p <= 1
            yield None, F(1), F(1), p
            return
        # Only coordinates in overlap may change the bit from a fair draw.
        r = s
        for j in overlap:
            x, y = self.pair(h, z, j)
            w = self.obs("pair_energy", ((x, x), (y, y)))
            assert 0 <= w <= r
            if w:
                p = self.obs("plus_mass", ((w/2,), (x, y))) / w
                assert 0 <= p <= 1
                yield j, w, r, p
                r -= w
                if not r:
                    return
        tail = sorted(a ^ b)
        if r and not tail:
            raise ValueError("unaccounted energy")
        if mode == "coarse":
            yield None, r, r, F(1, 2)
            return
        for j in tail:
            if j == tail[-1]:
                w = r
            else:
                x, y = self.pair(h, z, j)
                assert not x*y
                w = self.obs("single_energy", ((x, x), (y, y)))
            assert 0 <= w <= r
            if w:
                yield j, w, r, F(1, 2)
                r -= w
                if not r:
                    return
        raise ValueError("missing coordinate")


class Exhausted(Exception):
    pass


def bernoulli(p, bits, cap=None):
    """True with probability p. Use a fresh conditional fair-bit iterator."""
    if not 0 <= p <= 1:
        raise ValueError("invalid probability")
    if p in (0, 1):
        return bool(p)
    rem, den = p.numerator, p.denominator
    used = 0
    while cap is None or used < cap:
        digit, rem = divmod(2 * rem, den)
        try:
            bit = next(bits)
        except StopIteration as exc:
            raise Exhausted("source exhausted") from exc
        if bit not in (0, 1):
            raise ValueError("nonbinary draw")
        used += 1
        if bit != digit:
            return bit < digit
        if not rem:
            return False
    raise Exhausted("draw cap reached")


def sample(program, mode, bits, cap=None):
    """A fresh four-round run. Never restart a failed path implicitly."""
    bits = iter(bits)
    history, w, log = "", 1, []
    for i in range(len(program.schedule)):
        arm = int(bernoulli(F(1, 2), bits, cap))
        z = program.typed.lookup(i, w) if arm else w
        query = Query(program, history, z)
        for j, weight, remaining, p in query.segments(mode, trusted=True):
            if bernoulli(weight/remaining, bits, cap):
                b = "0" if bernoulli(p, bits, cap) else "1"
                log.append((w, arm, z, j, b, dict(query.calls)))
                history, w = history + b, z
                break
        else:
            raise ValueError("inconsistent segment stream")
    return history, w, log
