"""Read and verify the public N21/a2/t4/D61 receipts at 86022c1.

Uses actual full-adder columns and complete phase words from the archived
typed program. This is an evidence replay. It does not run Stage87 admission
or regenerate the full-adder/phase primitives.
"""

import base64
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
import gzip
from hashlib import sha256
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run without -O to check the receipts")

ROOT = Path(__file__).resolve().parents[4]
REC = ROOT / "research_notes/directed_recovery"
BASE = REC / "20260927_C6438C/qft_row_queries"
PREV = REC / "20260926_C6438C"
KERNEL = ROOT / "src/enterprise_math/brc_weighted_recurrent.py"
KERNEL_SHA = "7520822074b8f29e1c54f57b9543c043202db8bd7c6e27f3f1d6176028ac4a26"
WALKER_ZIP = "f72432fc27ca89136bb8cb2511344e9729d133f55d1ebe69f32b5f57dd5d6e13"
WALKER_RAW = "0c50447c0697d1d0ec66356ac5225f55494de60d0877a6e5d48bd66cf45f597a"
BANK_RAW = "79491e65feec104f2cdc9de510263efef749d8a1174f9cab4c20146a0171615c"
assert sha256(KERNEL.read_bytes()).hexdigest() == KERNEL_SHA
sys.path.insert(0, str(KERNEL.parent))
import brc_weighted_recurrent as core
assert Path(core.__file__).resolve() == KERNEL


def encoded(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), default=str).encode()


def digest(obj):
    return sha256(encoded(obj)).hexdigest()


def load_inputs():
    path = BASE / "readable_evidence/gram_research"
    parts = sorted(path.glob("SINGLE_WALKER_RESULTS.json.gz.part*.b64.txt"))
    assert len(parts) == 8
    zipped = b"".join(base64.b64decode(p.read_bytes()) for p in parts)
    assert sha256(zipped).hexdigest() == WALKER_ZIP
    raw = gzip.decompress(zipped)
    assert sha256(raw).hexdigest() == WALKER_RAW
    data = json.loads(raw)
    assert data["kernel"]["sha256"] == KERNEL_SHA
    assert data["actual_BRC_core_calls"] == len(data["actual_BRC_core_receipts"]) == 1611
    assert not data["order_or_factors_supplied"] and not data["ideal_reference_run"]
    bank = gzip.decompress((PREV / "direct_word_integration/DIRECT_WORD_INTEGRATION_RESULTS.json.gz").read_bytes())
    assert sha256(bank).hexdigest() == data["source_bank"]["payload_sha256"] == BANK_RAW
    [case] = [c for c in data["cases"] if c["dimension"] == 61]
    assert (case["N"], case["a"], case["t"]) == (21, 2, 4)
    assert case["retained_residual_nonzero"] and case["all_joint_branch_and_work_masses_equal"]
    assert len(case["prefix_evidence"]) == 15 and len(case["checks"]) == 30
    return case, json.loads(bank)["phase_compilation"]


class Endpoints:
    """The positive-path observer of certified_word_compiler, at depth two.

    Edges are the absolute values of a signed monomial, with two separate
    output states. Identical diagrams share the first recorded execution.
    """

    def __init__(self):
        self.counts = Counter()
        self.trace = sha256()

    def evaluate(self, purpose, terms):
        self.counts["requests"] += 1
        terms = tuple(tuple(F(v) for v in term) for term in terms if all(term))
        if not terms:
            return F(0)
        if len(terms) == 1 and len(terms[0]) == 1:
            return terms[0][0]
        return self.run(purpose, terms)

    @lru_cache(None)
    def run(self, purpose, terms):
        n = 3 + len(terms)
        graph = [[F(0)] * n for _ in range(n)]
        edges = []
        for j, term in enumerate(terms, 3):
            assert 1 <= len(term) <= 2
            a, b = term if len(term) == 2 else (term[0], F(1))
            dest = 1 + int((a < 0) != (b < 0))
            graph[0][j], graph[j][dest] = abs(a), abs(b)
            edges.append([j, dest, abs(a), abs(b)])
        row = core.recurrent_mass_power(graph, 2)[0]
        answer = row[1] - row[2]
        assert answer == sum(t[0] * (t[1] if len(t) == 2 else 1) for t in terms)
        self.trace.update(encoded([purpose, terms, edges, row[1], row[2], answer]) + b"\n")
        self.counts["core_calls"] += 1
        self.counts["states"] += n
        self.counts[purpose] += 1
        return answer


class TypedColumns:
    """Replay frozen signed input codes and long-division digit decisions."""

    def __init__(self, certificates):
        self.digits = 0
        self.values = {}
        self.inverses = {}
        self.calls = 0
        self.columns = certificates[0]["permutation"]["source"]["native_adder"]["columns"]
        self.provenance = sha256()
        assert len(self.columns) == 8
        for item in certificates:
            perm = item["permutation"]
            b = perm["b"]
            assert perm["N"] == 21 and perm["carrier_size"] == 32
            assert perm["source"]["native_adder"]["columns"] == self.columns
            assert digest(perm) == item["permutation_sha256"]
            inv = perm["inverse_certificate"]
            assert inv["gcd"] == 1
            b_inv = inv["inverse_multiplier"]
            self.inverses[b] = b_inv
            assert self.modular(b, b_inv) == 1
            for rec in item["queried_columns"]:
                assert rec["permutation_certificate_sha256"] == item["permutation_sha256"]
                assert rec["N"] == 21 and rec["b"] == b and not rec["identity_tail"]
                before = self.digits
                value = self.modular(b, rec["source"], rec["arithmetic_operations"])
                assert value == rec["target"]
                assert self.digits - before == rec["arithmetic_cost"]["adder_digit_replays"]
                assert self.values.setdefault((b, rec["source"]), value) == value
        # Descending powers by typed squaring, with no order or factor input.
        self.schedule = [2]
        for _ in range(3):
            self.schedule.append(self.modular(self.schedule[-1], self.schedule[-1]))
        self.schedule.reverse()
        assert self.schedule == [4, 16, 4, 2]

    def add(self, x, y, width, old=None):
        value = carry = 0
        cells = []
        for bit in range(width):
            code = ((x >> bit) & 1) << 2 | ((y >> bit) & 1) << 1 | carry
            digit, carry = self.columns[code]
            cells.append([bit, code, digit, carry])
            value |= digit << bit
            self.digits += 1
        made = dict(left=x, right=y, width=width, cells=cells, low=value, carry=carry)
        if old is not None:
            assert old == made
        self.provenance.update(encoded(made) + b"\n")
        return value, carry

    def modular(self, b, w, old=None):
        self.calls += 1
        width = max(1, b.bit_length() + w.bit_length())
        if old is not None:
            assert [o["operation"] for o in old] == ["multiply", "divide"]
            mul, div = [o["trace"] for o in old]
            assert (mul["left"], mul["right"], mul["width"]) == (b, w, width)
        value = 0
        for bit in range(w.bit_length()):
            step = mul["steps"][bit] if old is not None else None
            if step is not None:
                assert step["bit"] == bit and step["input"] == value
                assert step["selected"] == ((w >> bit) & 1)
                assert step["wired_term"] == b << bit
            if (w >> bit) & 1:
                value, carry = self.add(value, b << bit, width, step and step["adder"])
                assert not carry
            if step is not None:
                assert step["output"] == value
        if old is not None:
            assert value == mul["value"] == div["value"] and div["modulus"] == 21
        rem = quo = 0
        for j, bit in enumerate(reversed(range(value.bit_length()))):
            shifted = rem << 1 | ((value >> bit) & 1)
            width = max(shifted.bit_length(), (21).bit_length()) + 1
            comp = (~21) & ((1 << width) - 1)
            step = div["steps"][j] if old is not None else None
            check = step and step["subtract_modulus"]
            a, c = self.add(shifted, comp, width, check and check["first_add"])
            diff, e = self.add(a, 1, width, check and check["second_add"])
            digit = int(bool(c or e))
            if step is not None:
                assert step["input_remainder"] == rem and step["wired_shift"] == shifted
                assert step["quotient_bit"] == digit and check["low_difference"] == diff
            rem = diff if digit else shifted
            quo = (quo << 1) | digit
            if step is not None:
                assert step["output_remainder"] == rem
        if old is not None:
            assert (div["remainder"], div["quotient"]) == (rem, quo)
        return rem

    def lookup(self, depth, w, inverse=False):
        b = self.schedule[depth]
        if inverse:
            b = self.inverses[b]
        # The replay never silently computes a missing edge by a host modulus.
        return self.values[b, w]


def full_word(word, j, quartet):
    data = [F(int(k == j)) for k in range(61)]
    for gate, *p in word:
        assert len(set(p)) == len(p) and all(0 <= i < 61 for i in p)
        if gate == "neg":
            [i] = p
            data[i] = -data[i]
        elif gate == "swap":
            i, k = p
            data[i], data[k] = data[k], data[i]
        else:
            assert gate == "h4" and len(p) == 4
            old = [data[k] for k in p]
            for i, k in enumerate(p):
                data[k] = sum(quartet[a][i] * old[a] for a in range(4)) / 2
    return tuple(data)


def checked_bank(bindings, h4, compilation):
    """Verify complete exact word columns, inverse, normalization and digest."""
    quartet = [dict((dst, sign) for sign, dst in col) for col in h4["actual_native_quartet_columns"]]
    assert h4["spectator_zero_is_algebraic_not_reset"]
    for entry in h4["two_H4_control_spectator_coefficients"]:
        b, s = entry["outcome"], entry["spectator"]
        coeffs = [sum(quartet[arm + 2 * mid][b + 2 * s] * quartet[0][arm + 2 * mid]
                      for mid in range(2)) for arm in range(2)]
        assert entry["arm_numerators_over_4"] == coeffs
        assert coeffs == ([0, 0] if s else [2, 2 * (-1)**b])
    result = {}
    for key in ("2", "3", "4"):
        bound = bindings[key]
        phase = compilation["phases"][key]
        word = phase["word"]
        assert bound["word"] == word
        den = bound["denominator"]
        assert den >= 1 and den & (den - 1) == 0
        complete = phase["certificate"]["actual_columns"]["complete_basis_columns"]
        assert len(complete) == 61
        columns, inverse = [], []
        for j, record in enumerate(complete):
            assert record["source"] == j
            v = full_word(word, j, quartet)
            iv = full_word(reversed(word), j, quartet)
            assert tuple(F(a, record["denominator"]) for a in record["numerators"]) == v
            assert all((a * den).denominator == 1 for a in v + iv)
            columns.append(tuple(int(a * den) for a in v))
            inverse.append(tuple(int(a * den) for a in iv))
        assert inverse == list(zip(*columns))
        for i, a in enumerate(columns):
            for j, b in enumerate(columns):
                assert sum(x*y for x, y in zip(a, b)) == den * den * int(i == j)
        data = dict(dim=61, word=word, denominator=den,
                    forward_columns=columns, inverse_columns=inverse)
        assert digest(data) == bound["actual_complete_columns_sha256"]
        result[int(key)] = (den, columns)
    return result
