"""Bind only the specified standalone package and the historical prefix code."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import importlib.util
import json
import sys

from guard_budget import PIN, guard_class

if not __debug__:
    raise RuntimeError('checks require assertions')

HERE = Path(__file__).resolve().parent
PRIOR = (HERE.parents[2] / 'portable_direct' / '20261118_fair_queue_6b0fba' /
         'seventh' / 'ridge_check.py')
FIXED = {
    'rp15_fused/PARENT_RUNTIME_PINS.json':
        '4ee3bdd5611b2fa4586724cf00589165f4f5051f6e2ed23cf60691b66d9ea26a',
    'rp15_fused/MANIFEST.json':
        '4f241bc3ca5c762ce88dff846562f4a10b60af14208c23dcffb09117093626df',
    'rp15_fused/PLAN.json':
        'b0fce9471c53b01c28094e865cc1dadfc1578321c44cfb4622c4c1e8d1f252a7',
    'rp15_fused/engine.py': PIN,
    'rp15_fused/restore_verify.py':
        '66325dc71ab15d65d4abbd3aad1b29c8d81b15507f70e4a6d709c6c7b5292a4e'
}
FRESH = [202612123501, 202612123502, 202612123503]
CASES = [(143, 2, 16), (323, 2, 18), (391, 2, 18)]


def pins(root):
    digest = lambda path: sha256(path.read_bytes()).hexdigest()
    assert digest(PRIOR) == '0697352e6476974c9fde691445c5c350e638ffe9e193a4d21d639bd016240668'
    for name, expected in FIXED.items():
        assert digest(root / name) == expected, name
    counts = []
    for name in list(FIXED)[:2]:
        pairs = json.loads((root / name).read_bytes())
        for rel, expected in pairs.items():
            path = (root / rel).resolve()
            assert path.is_relative_to(root) and digest(path) == expected, rel
        counts.append(len(pairs))
    assert counts == [1010, 150]
    return counts


class Host:
    def __init__(self, path):
        root = Path(path).resolve()
        self.pins = pins(root)
        self.evidence = root / 'rp15_fused' / 'evidence'
        sys.path.insert(0, str(root))
        from rp15_fused import engine, run
        from rp15_fused.restore_verify import hashes
        assert list(hashes().values()) == self.pins
        assert run.PLAN['benchmark_cases'] == list(map(list, CASES))
        spec = importlib.util.spec_from_file_location('previous_prefix', PRIOR)
        prior = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(prior)
        self.run = run
        self.engine = engine
        self.path = root / 'rp15_fused' / 'engine.py'
        self.classes = {'host': engine.FusedBudget,
                        'prefix': prior.early_class(engine, self.path),
                        'guard': guard_class(engine, self.path)}

    def build(self):
        self.bank, self.rep, setup = self.run.build()
        assert setup['rank'] == 13
        assert self.rep.indices == tuple(i for i in range(21) if i not in (3, 15, 17))
        assert self.rep.weights == tuple(2 if i == 2 else 6 if i == 13 else 1
                                         for i in range(18))
        self.calls_at_build = len(self.run.CALLS)

    def make(self, case, cls, **kw):
        return cls(self.run.make_program(case, self.bank), self.bank, self.rep, **kw)

    def load(self, name):
        return self.run.load(self.evidence / name)

    def solve(self, case, seed, cls):
        original = self.run.FusedBudget
        try:
            self.run.FusedBudget = cls
            return self.run.solve(case, 'fused', self.bank, self.rep, seed)
        finally:
            self.run.FusedBudget = original

    def seeds(self, i):
        base = self.run.PLAN['seed_base'] + i * 10000
        assert self.run.PLAN['seeds_per_case'] == 8
        return list(range(base, base + 8)) + [FRESH[i]]

    def packets(self):
        """Recreate insertion order from six tapes, then compare archived maps."""
        from rp15_fused.micro import Capture
        post = self.run.DemandDriver(self.run.DemandFactory(16)).classical_postprocess
        out = []
        for i, case in enumerate(CASES):
            for seed in self.seeds(i)[:2]:
                obj = self.make(case, Capture)
                obj.sample(self.run.Tape(seed), post, 1)
                out.extend((case, seed, *p) for p in obj.packets)
        archived = self.load('MICRO_REAL_FIELDS.json.gz')
        assert len(archived) == len(out) == 98
        for row, (case, seed, h, raw, left, mass, ref) in zip(archived, out):
            assert row['case'] == list(case) and row['seed'] == seed
            assert row['h'] == list(h) and row['remaining'] == left
            assert F(row['A']) == mass
            assert row['raw'] == {str(w): [list(v.n), v.e] for w, v in raw.items()}
            assert row['certificate'] == self.run.encode(ref[2])
        return out


def equal(ref, got, audit, allow=None):
    """All values other than explicit failure witnesses are compared exactly."""
    if isinstance(got, dict):
        if any(k in got for k in ('early_prefix', 'guard_pair', 'guard_prefix')):
            tag, = set(got).difference(('cap', 'passed'))
            assert set(got) == {'cap', 'passed', tag}
            assert set(ref) == {'cap', 'passed', 'gamma2'}
            assert got['cap'] == ref['cap'] and got['passed'] is ref['passed'] is False
            assert ref['gamma2'] > allow**2
            if tag != 'guard_pair':
                m, count, a, c, j, total = got[tag]
                assert 0 < m < count and 0 < a <= total and c > 0 and j > 0
                assert allow**2 < F(a*c - j*j, c*total) <= ref['gamma2']
            audit[tag] += 1
            return
        assert ref.keys() == got.keys()
        allow = ref.get('allowance', allow)
        for key, v in got.items():
            equal(ref[key], v, audit, allow)
    elif isinstance(got, (tuple, list)):
        assert type(got) == type(ref) and len(ref) == len(got)
        for x, y in zip(ref, got):
            equal(x, y, audit, allow)
    else:
        assert ref == got
