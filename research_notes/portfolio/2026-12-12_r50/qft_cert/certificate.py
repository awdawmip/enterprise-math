"""Prefix cylinders, preparation automata, exact budgets and two-arm reads.

All values use the full 61-dimensional archive. The finite example has
public deterministic prescriptions, with no order, factors or latent path
passed to the row function.
"""

from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from receipts import (KERNEL_SHA, BANK_RAW, WALKER_RAW, Endpoints, TypedColumns,
                      checked_bank, digest, load_inputs)

D = 61
ZERO = (F(0),) * D
BASIS = (F(1),) + ZERO[1:]
PROFILES = ("quarter", "shift", "stacked", "sparse")
CUTS = (("",), ("0", "1"), ("0", "1"), ("0", "10", "11"))
ANGLE = F(1, 8)


def root_upper(x, bits=48):
    assert x >= 0 and bits >= 1
    a, b = x.numerator << (2*bits), x.denominator
    n = isqrt(a // b)
    n += int(n*n*b < a)
    assert n*n*b >= a and (n == 0 or (n-1)**2*b < a)
    return F(n, 1 << bits)


def counts(word_length, machine):
    """State 0 is initial. Each position has one successor per state and bit."""
    assert len(machine) == word_length
    width = len(machine[0]) if machine else 1
    vec = [1] + [0] * (width - 1)
    for layer in machine:
        assert len(layer) == width
        after = [0] * width
        for j, row in enumerate(layer):
            assert len(row) == 2
            for z in row:
                assert type(z) is int and 0 <= z < width
                after[z] += vec[j]
        vec = after
    assert sum(vec) == (1 << word_length)
    return vec


def check_partition(i, leaves):
    assert len(leaves) == len(set(leaves))
    for g in leaves:
        assert len(g) <= i and set(g) <= {"0", "1"}
        assert not any(g.startswith(f) and g != f for f in leaves)
    assert sum(1 << (i - len(g)) for g in leaves) == (1 << i)


def scaled(field, scale):
    # Dyadic scalar wiring. The declared finite recipes only use a signed
    # power of two or an explicit signed addition through combine().
    assert scale and abs(scale.numerator) == 1 and not scale.denominator & (scale.denominator - 1)
    return {w: tuple(scale*x for x in row) for w, row in field.items()}


def table_hash(field):
    for w, row in field.items():
        assert type(w) is int and 0 <= w < 32 and len(row) == D and any(row)
        assert all(v.denominator & (v.denominator-1) == 0 for v in row)
    return digest([[w, field[w]] for w in sorted(field)])


class Replay:
    def __init__(self):
        self.case, compilation = load_inputs()
        record = self.case["prefix_evidence"][-1]["oracle"]
        self.typed = TypedColumns(record["typed_modular_certificates"])
        self.bank = checked_bank(record["phase_bindings"], record["native_two_H4_binding"],
                                 compilation)
        self.binding = record["phase_bindings"]
        self.endpoints = Endpoints()
        self.paths = []
        self.front = {"": {1: BASIS}}
        for i, leaves in enumerate(CUTS):
            check_partition(i, leaves)
            for leaf in leaves:
                g = ""
                for bit in leaf:
                    if g + bit not in self.front:
                        for b in "01":
                            self.front[g + b] = self.step(self.front[g], g, b)
                        assert sum(self.inner(self.front[g+b], self.front[g+b])
                                   for b in "01") == self.inner(self.front[g], self.front[g])
                    g += bit

    def stats(self):
        return dict(typed_schedule=self.typed.schedule,
                    distinct_typed_columns=len(self.typed.values),
                    typed_modular_replays=self.typed.calls,
                    adder_digits=self.typed.digits,
                    adder_sha256=self.typed.provenance.hexdigest(),
                    gate_applications=len(self.paths),
                    gate_path_sha256=digest(self.paths),
                    endpoint_counts=dict(self.endpoints.counts),
                    positive_endpoints_sha256=self.endpoints.trace.hexdigest())

    def gate(self, m, v):
        """Same full-column action as CompleteNativeWord.apply_numer."""
        if not any(v):
            return ZERO
        den, columns = self.bank[m]
        base = max(x.denominator for x in v)
        u = [0] * D
        for j, a in enumerate(v):
            if a:
                source = a.numerator * (base // a.denominator)
                for k, val in enumerate(columns[j]):
                    if val:
                        u[k] += source * val
        result = tuple(F(x, den * base) for x in u)
        self.paths.append((m, digest(v), digest(result)))
        return result

    def feedback(self, h, v):
        for j, bit in enumerate(h):
            if bit == "1":
                v = self.gate(len(h) - j + 1, v)
        return v

    def combine(self, x, y, sign=1):
        assert len(x) == len(y) == D and sign in (-1, 1)
        if not any(y):
            return x
        if not any(x):
            return tuple(sign*b for b in y)
        # Same denominator wiring as PointRowOracle.combine.
        den = max(v.denominator for v in x + y)
        result = []
        for a, b in zip(x, y):
            value = self.endpoints.evaluate("aligned_sum", ((a * den,), (sign * b * den,)))
            assert value.denominator == 1
            result.append(value / den)
        return tuple(result)

    def dot(self, x, y):
        assert len(x) == len(y) == D
        return self.endpoints.evaluate("complete_row_dot", zip(x, y))

    def add(self, x, y, sign=1):
        result = {}
        for w in sorted(x.keys() | y.keys()):
            z = self.combine(x.get(w, ZERO), y.get(w, ZERO), sign)
            if any(z):
                result[w] = z
        return result

    def inner(self, x, y):
        return self.endpoints.evaluate("table_dot",
            ((self.dot(x[w], y[w]),) for w in sorted(x.keys() & y.keys())))

    def right(self, field, h):
        result = {self.typed.lookup(len(h), w): self.feedback(h, row)
                  for w, row in sorted(field.items())}
        assert len(result) == len(field)
        return result

    def step(self, field, h, bit):
        return scaled(self.add(field, self.right(field, h), (-1)**int(bit)), F(1, 2))

    @lru_cache(None)
    def recipe(self, mode, i, g):
        """A public preparation transducer. No report suffix is an input."""
        assert mode in PROFILES and g in CUTS[i]
        source = self.front[g]
        if i == 3 and g == "11":
            return None
        length = i - len(g)
        if i < 2 or (i == 2 and mode != "stacked"):
            return [((0, 0),)] * length, [source]
        machine = [((0, 1), (1, 0))] * length  # parity of preparation suffix
        if i == 2:
            alter = self.add(source, scaled(source, ANGLE), 1 if g == "0" else -1)
        elif mode == "sparse":
            alter = {}
        else:
            if mode == "quarter":
                extra = {w: self.gate(2, row) for w, row in source.items()}
            else:
                extra = {self.typed.lookup(3, w): row for w, row in source.items()}
            assert self.inner(source, extra) == 0
            assert self.inner(source, source) == self.inner(extra, extra)
            alter = self.add(source, scaled(extra, ANGLE))
        return machine, [source, alter]

    def certificate(self, mode):
        """Only prefix tables and counts. No report-suffix enumeration."""
        layers = []
        for i, leaves in enumerate(CUTS):
            beta = eps = total = F(0)
            records = []
            for g in leaves:
                v = self.front[g]
                length = i - len(g)
                mass = self.inner(v, v)
                total += mass
                info = dict(prefix=g, exact_hash=table_hash(v), mass=mass)
                recipe = self.recipe(mode, i, g)
                if recipe is None:
                    beta += mass
                    info["bad"] = True
                else:
                    machine, tables = recipe
                    sizes = counts(length, machine)
                    assert len(tables) == len(sizes)
                    delta = energy = cross = F(0)
                    for count, table in zip(sizes, tables):
                        prob = F(count, 1 << length)
                        diff = self.add(v, table, -1)
                        delta += prob * self.inner(diff, diff)
                        energy += prob * self.inner(table, table)
                        cross += prob * self.inner(v, table)
                    assert delta == mass + energy - 2 * cross
                    info.update(bad=False, machine=machine, preparation_counts=sizes,
                                terminal_tables=[table_hash(field) for field in tables],
                                epsilon=delta, approx_energy=energy, inner_product=cross)
                    eps += delta
                records.append(info)
            assert total == 1
            layers.append(dict(depth=i, beta=beta, epsilon=eps, upper=beta + root_upper(eps),
                               leaves=records))
        return dict(profile=mode, layers=layers,
                    tv_upper=min(F(1), sum(layer["upper"] for layer in layers)))

    def issue(self):
        proofs = [self.certificate(mode) for mode in PROFILES]
        return dict(kernel=KERNEL_SHA, bank=BANK_RAW, walker=WALKER_RAW, dimension=D,
                    inputs=[21, 2, 4], scale=ANGLE, precision=48,
                    phase_sha256={k: v["actual_complete_columns_sha256"]
                                  for k, v in self.binding.items()},
                    prefix_rows={g: table_hash(v) for g, v in sorted(self.front.items())},
                    certificates=proofs, construction_stats=self.stats())

    def field(self, mode, h):
        """The full point-query function is given by field(mode,h).get(w,ZERO)."""
        i = len(h)
        [g] = [g for g in CUTS[i] if h.startswith(g)]
        recipe = self.recipe(mode, i, g)
        if recipe is None:
            return {}
        machine, tables = recipe
        result = {}
        for target, base in enumerate(tables):
            work = {0: base}
            for r, layer in enumerate(machine):
                prefix, bit = h[:len(g)+r], h[len(g)+r]
                following = {}
                for state, field in sorted(work.items()):
                    for a, z in enumerate(layer[state]):
                        arm = self.right(field, prefix) if a else field
                        sign = -1 if a and bit == "1" else 1
                        following[z] = self.add(following.get(z, {}), scaled(arm, F(sign, 2)))
                work = following
            result = self.add(result, work.get(target, {}))
        return result

    def score(self, field, h, z):
        w = self.typed.lookup(len(h), z, inverse=True)
        x = field.get(z, ZERO)
        y = self.feedback(h, field.get(w, ZERO))
        sq = self.endpoints.evaluate("proposal_norm", ((self.dot(x, x),), (self.dot(y, y),)))
        plus = self.combine(x, y)
        minus = self.combine(x, y, -1)
        pos, neg = self.dot(plus, plus), self.dot(minus, minus)
        assert pos + neg == 2 * sq
        return (F(1, 2) if sq == 0 else pos / (2 * sq)), x, y, sq, pos, neg, w
