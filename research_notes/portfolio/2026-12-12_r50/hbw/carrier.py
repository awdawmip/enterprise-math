"""Read-only adapters to WL (preserved) and WM (native module) on typed packets."""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
import sys

from sources import ROOT, WL, REL, verify, check
verify()
sys.path.insert(0, str(ROOT / 'src'))
from enterprise_math import heartbeat_weighted_germ_lift as wm
from enterprise_math.brc_control_port import ControlPacket
from enterprise_math.brc_transport import Affine, matrix, mm, eye, inv, sm
from enterprise_math.heartbeat_congruence_lift import (
    GermLiftProblem, GermLiftCertificate, LinearLiftSpace, lift_germ_seed,
    solve_modular_linear, _mod, _normalize_frame)
from enterprise_math.heartbeat_peak_orbits import threshold_action_equivalent

spec = spec_from_file_location('enterprise_math._r50_wl', ROOT / WL / 'snapshot' / REL)
wl = module_from_spec(spec)
sys.modules[spec.name] = wl
spec.loader.exec_module(wl)
check(wm.ControlPacket is wl.ControlPacket is ControlPacket, 'foreign BRC carrier')
check(wm.GermLiftProblem is wl.GermLiftProblem is GermLiftProblem, 'foreign lift API')

I = ((1, 0), (0, 1))
J = ((0, 1), (1, 0))
U = ((2, 0), (0, 1))
V = ((1, 0), (0, 2))
S = ((1, 1), (0, -1))
Z = (0,) * 6


def block(pair, n=6):
    return matrix([[pair[i % 2][j % 2] if i // 2 == j // 2 else 0
                    for j in range(n)] for i in range(n)])


def packet(terms, *, offset=Z, stop=False, duration=1):
    """One raw X6 histogram term per (2 by 2 matrix, weight, count)."""
    edges = [(0, 0, w, Affine(block(a), offset), count) for a, w, count in terms]
    if stop:
        edges += [(0, 1, F(1, 2), Affine.identity(6), 1),
                  (1, 1, 1, Affine.identity(6), 1)]
    return ControlPacket.from_edges(1 + int(stop), 0, duration, edges)


def swap(bias=False):
    w = F(1, 3) if bias else F(1, 2)
    return packet([(((1, 0), (0, 3)), w, 1), (((1, -2), (0, 3)), 1-w, 1)])


def odd(p=3, bias=False):
    masses = [F(1, p)] * p
    if bias:
        masses[:2] = [F(1, 2*p), F(3, 2*p)]
    return packet([(((1, p*t), (0, 2)), w, 1) for t, w in enumerate(masses)])


def split_wl(k=2):
    return packet([(U, F(1, 4), 1), (mm(matrix(U), matrix(((1, 2**k), (0, 1)))),
                                      F(1, 4), 1), (V, F(1, 2), 1)])


def split_wm(k=2):
    return packet([(U, F(1, 4), 1), (V, F(1, 8), 1),
                   (((1, 2**k), (0, 2)), F(1, 8), 1)], stop=True)


def toggle(p=2, bias=False):
    weights = [F(1, 2*p)] * p if not bias else [F(1, 8), F(3, 8)]
    return packet([(((p, p*p*t), (0, 1)), w, 1) for t, w in enumerate(weights)], stop=True)


def dup(w=F(1, 3)):
    return packet([(I, w, 1), (I, 1-w, 1)])


@dataclass(frozen=True)
class Case:
    left: ControlPacket
    right: ControlPacket
    prime: int
    m: int
    n: int
    frame: tuple

    @classmethod
    def paired(cls, packet, p, pair=I, m=1, n=6, right=None):
        return cls(packet, packet if right is None else right, p, m, n, block(pair, n))

    def bind(self):
        if type(self.n) is not int or self.n not in (1, 2, 3, 6):
            raise ValueError('explicit X6 block size required')
        problem = wl.WeightedLiftProblem.from_control_packets(
            self.left, self.right, self.prime, block_size=self.n)
        frame, pivot = problem.normalize_seed(self.frame, self.m)
        check(problem.row_certificate(frame, self.m), 'invalid low seed')
        return problem, frame, pivot

    def forests(self, cap=20000):
        return wl.lift_weighted_kernel(self.bind()[0], self.frame, self.m, max_support_checks=cap)

    def matchings(self, cap=4096):
        check(self.left == self.right and self.n == 6, 'outside the common chart')
        problem, frame, pivot = self.bind()
        seed = wm.weighted_lift_seed(self.left, self.frame, self.prime, self.m)
        check((seed.frame, seed.pivot, seed.guard) == (frame, pivot, problem.guard), 'seed drift')
        return wm.lift_weighted_seed(self.left, seed, max_matchings=cap)


def dot(a, b, p):
    check(len(a) == len(b), 'shape')
    return sum(x*y for x, y in zip(a, b)) % p


def translated(x, y, p):
    return tuple((a+b) % p for a, b in zip(x, y, strict=True))


def contains(space, x):
    return space is not None and space.count and all(
        dot(row, x, space.prime) == rhs for row, rhs in zip(space.coefficients, space.rhs))


def generators(space):
    if space is not None and space.count:
        yield space.particular
        for y in space.basis:
            yield translated(space.particular, y, space.prime)


def subset(a, b):
    return all(contains(b, x) for x in generators(a))


def same(a, b):
    return subset(a, b) and subset(b, a)


def count(space):
    return 0 if space is None else space.count


def reconstruct(problem, seed, m, x):
    n, step = problem.block_size, problem.prime**(m + problem.guard)
    return tuple(tuple(seed[i][j] + step*x[n*i+j] for j in range(n)) for i in range(n))


def points(problem, seed, m, space, limit=4096):
    check(count(space) <= limit, 'FRAME_LIMIT')
    if count(space):
        for a in product(range(problem.prime), repeat=len(space.basis)):
            yield reconstruct(problem, seed, m, space.point(a))


def row_oracle(problem, seed, m):
    """Only for the identical 2 by 2 block chart. All judgments use full X6 BRC."""
    check(problem.block_size == 2, 'small chart required')
    frame, pivot = problem.normalize_seed(seed, m)
    out = set()
    for vals in product(range(problem.prime), repeat=3):
        x = vals[:pivot] + (0,) + vals[pivot:]
        f = reconstruct(problem, frame, m, x)
        if problem.row_certificate(f, m+1):
            out.add(f)
    return out
