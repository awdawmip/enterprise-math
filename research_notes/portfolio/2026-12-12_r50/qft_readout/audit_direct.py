"""Exact finite verification of the direct sampler and the three-margin obstruction."""
from collections import Counter, defaultdict
from fractions import Fraction as F
import json

from direct import MODES, Exhausted, Program, Query, bernoulli, sample
from certificate import Replay, ZERO
from check import verify_receipts
from receipts import digest


def mean_bits(p):
    if p in (0, 1):
        return 0
    d = p.denominator
    return F(2) if d & (d - 1) else 2 - F(2, d)


def compact(c):
    return {k:v for k,v in sorted(c.items()) if v}


def expand(program, mode):
    """Read only the frozen input bank, typed columns and generated states."""
    cases, visits = {}, {}
    joint = {("", 1): F(1)}
    report, total = [], Counter()
    frontier = []
    nonzero_counts = []
    for i in range(4):
        weights = Counter()
        for (h, w), mass in sorted(joint.items()):
            assert len(h) == i and mass > 0
            for z in [w, program.typed.lookup(i, w)]:
                weights[h, z] += mass/2
        assert sum(weights.values()) == 1
        terms = defaultdict(list)
        layer = Counter()
        nodes = scalar_bits = draw_bits = max_draws = 0
        for (h, z), pi in sorted(weights.items()):
            q = Query(program, h, z)
            visits[h,z] = pi
            law, local = [], Counter()
            left = F(1)
            for j, w, r, p in q.segments(mode, trusted=True):
                assert 0 < w <= r and 0 <= p <= 1
                mass = left * w/r
                draw_bits = max(draw_bits, (w/r).denominator.bit_length(),
                                p.denominator.bit_length())
                law.append((j, mass, p))
                local["readout_bits"] += left*mean_bits(w/r) + mass*mean_bits(p)
                for key, val in q.calls.items():
                    local[key] += mass * val
                nodes = max(nodes, len(q.memo))
                scalar_bits = max(scalar_bits, q.max_bits)
                left -= mass
            assert left == 0
            max_draws = max(max_draws, len(law))
            p = program.endpoints.evaluate("sum_conditional", ((m, b) for _,m,b in law))
            assert 0 <= p <= 1
            for b, pb in [("0", p), ("1", 1-p)]:
                if pb:
                    terms[h+b, z].append((pi, pb))
            cases[h, z] = (p, law)
            if h in ("10", "11"):
                frontier.append(dict(h=h, z=z, mass=pi, terms=local["phase_3_terms"],
                                     outputs=local["phase_3_outputs"], p=p))
            for key, cost in local.items():
                layer[key] += pi * cost
        joint = {key:program.endpoints.evaluate("step", items) for key,items in sorted(terms.items())}
        assert sum(joint.values()) == 1
        nonzero_counts.append(len(joint))
        report.append(dict(layer=i, cells=len(weights), max_keys=nodes,
                           max_memo_fraction_bits=scalar_bits, max_draw_denominator_bits=draw_bits,
                           max_segments=max_draws, means=compact(layer)))
        total.update(layer)
    return dict(layers=report, H3_cells=frontier, means=compact(total), cells=len(cases),
                positive_children=nonzero_counts, terminal_sha256=digest(sorted(joint.items()))), \
           cases, visits, joint


def verify_reference(program, cases, visits, joint):
    """Only here materialize full rows for a separate retrospective comparison."""
    replay = Replay()
    fields, receipts = verify_receipts(replay)
    endpoint = replay.endpoints.evaluate
    assert joint == {(h,w):replay.dot(v,v) for h,field in fields.items()
                     if len(h)==4 for w,v in field.items()}
    failures, positive_both, total_mark_tv = [], 0, Counter()
    origin_dependent = 0
    coords, zero_arm, both_signs = Counter(), 0, set()
    denominator_pairs = set()
    for (h,z), pi in sorted(visits.items()):
        p,x,y,s,_,_,pred = replay.score(fields[h], h, z)
        assert s > 0 and s == 2 * pi
        X,Y = replay.dot(x,x), replay.dot(y,y)
        assert X + Y == s
        positive_both += bool(X*Y)
        zero_arm += not bool(X*Y)
        target = {}
        lows, highs, independent, table = [], [], [], {}
        for j, (a,b) in enumerate(zip(x,y)):
            aa = endpoint("x_square", [(a,a)])
            bb = endpoint("y_square", [(b,b)])
            w = endpoint("coord_weight", [(aa,), (bb,)])
            if not w:
                continue
            plus = endpoint("coord_plus", [(w/2,), (a,b)])
            assert 0 <= plus <= w
            if a and b:
                both_signs.add(int((a<0)==(b<0)))
                denominator_pairs.add((a.denominator,b.denominator))
            target[j] = (w/s, plus/w)
            table[j] = aa,bb,plus
            lows.append((max(F(0),plus-bb),))
            highs.append((min(aa,plus),))
            independent.append((aa,plus/w))
        for mode in MODES:
            got, segments = cases[mode][h,z]
            assert got == p
            if mode == "coordinate":
                assert len(segments) == len(target)
                assert {j:(mass,t) for j,mass,t in segments} == target
            if mode == "coarse":
                for j, mass, t in segments:
                    if j is not None:
                        assert target[j] == (mass,t)
                    else:
                        assert t == F(1,2)
        coords[len(target)] += 1
        L = endpoint("capacity_lower", lows)
        H = endpoint("capacity_upper", highs)
        naive = endpoint("origin_plus", independent)
        star = endpoint("target_plus", [(X,p)])
        assert L <= naive <= H
        gap = max(F(0), L-star, star-H)
        closest = min(H,max(L,star))
        leftover = closest-L
        realized = {}
        for j,(a,b,c) in sorted(table.items()):
            lo, hi = max(F(0),c-b), min(a,c)
            t = lo + min(hi-lo,leftover)
            leftover -= t-lo
            realized[j] = (t,a-t,c-t,b-c+t)
            assert min(realized[j]) >= 0
        assert not leftover
        actual = [sum(v[i] for v in realized.values()) for i in range(4)]
        wanted = [star,X-star,Y*p,Y*(1-p)]
        assert sum(abs(u-v) for u,v in zip(actual,wanted)) == 4*gap
        if gap:
            sign = "plus" if star > H else "minus"
            # Collapse J to the subset C for the violated binary triangle.
            target_bit = p if sign=="plus" else 1-p
            column = {j:(a,c if sign=="plus" else a+b-c)
                      for j,(a,b,c) in table.items()}
            cut = sorted(j for j,(a,c) in column.items() if a >= c)
            capacity = sum((c if j in cut else a) for j,(a,c) in column.items())
            assert X*target_bit-capacity == gap
            ab = X*target_bit + Y*(1-target_bit)
            ac = sum((b if j in cut else a) for j,(a,b,c) in table.items())
            cb = sum((c if j in cut else sum(table[j][:2])-c)
                     for j,(a,c) in column.items())
            assert ab-ac-cb == 2*gap
            failures.append(dict(h=h,z=z,predecessor=pred,mass=pi,p=p,X=X,Y=Y,low=L,high=H,
                                 wished=star,closest_gap=gap,conditional_min_TV=2*gap/s,
                                 transported=naive, nearest_joint=realized, bit=sign,
                                 triangle_cut=cut, triangle_distances=[ab/s,ac/s,cb/s],
                                 x=[[j,v] for j,v in enumerate(x) if v],
                                 y=[[j,v] for j,v in enumerate(y) if v]))
        origin_dependent += naive != star
        total_mark_tv[len(h)] += abs(naive-star)
    assert both_signs == {0,1}
    assert any(a!=b for a,b in denominator_pairs)
    assert [(r["h"],r["z"]) for r in failures] == [("10",16),("11",16)]
    assert sum(c["mass"] for c in failures)==F(1,8)
    assert origin_dependent == 6
    return dict(reference=receipts, validation=replay.stats(), distinct_coordinate_counts=dict(coords),
                one_arm=zero_arm, both_arms=positive_both,
                different_denominators=sorted(denominator_pairs), relative_signs=sorted(both_signs),
                three_margins=dict(impossible=failures, proposal_mass=sum(c["mass"] for c in failures),
                                   min_TV_at_layer_2=sum(c["closest_gap"] for c in failures),
                                   naive_dependent_cells=origin_dependent,
                                   naive_TV_by_layer=dict(total_mark_tv)))


def guarded_tests(program, cases):
    flags = []
    for mode in MODES:
        for tape in ([0]*90, [1]*90, [1,1,0,0,1,0,1,0]*14):
            h,w,log = sample(program, mode, tape)
            assert len(h)==len(log)==4 and log[-1][2]==w
        try:
            sample(program, mode, [0]*20, cap=0)
        except Exhausted:
            flags.append("cap:" + mode)
        else:
            raise AssertionError("cap not enforced")
    try:
        bernoulli(F(9,10), iter([1,1,1,0]))
    except Exhausted:
        flags.append("no_silent_restart")
    else:
        raise AssertionError("nondyadic tape exhaustion")
    assert not bernoulli(F(1,2), iter([1]))
    assert bernoulli(F(1,2), iter([0]))
    assert not bernoulli(F(),iter(())) and bernoulli(F(1),iter(()))
    # A structurally present but destructively cancelled row pair is invalid.
    invalid = []
    for h in ("00","01","10","11","000","001","010","011"):
        for z in (1,4,16):
            if (h,z) not in cases["contrast"]:
                q = Query(program,h,z)
                if not q.sum_energy(h,z):
                    invalid.append((h,z))
                    for mode in MODES:
                        try:
                            list(Query(program,h,z).segments(mode))
                        except ValueError:
                            pass
                        else:
                            raise AssertionError("invalid proposal accepted")
    assert invalid
    # Reversed query order and a new memo must give identical conditional laws.
    for (h,z),value in reversed(list(cases["coordinate"].items())):
        q = Query(program,h,z)
        s = q.sum_energy(h,z)
        assert [(j,w/s,p) for j,w,r,p in q.segments("coordinate")] == value[1]
    return dict(flags=flags, invalid_addresses=invalid, tape_checks=3*len(MODES),
                reverse_replays=len(cases["coordinate"]))


def main():
    program = Program()
    reports, cases, visits, terminals = {}, {}, {}, {}
    for m in MODES:
        reports[m], cases[m], visits[m], terminals[m] = expand(program,m)
    for mode in MODES:
        assert visits[mode] == visits["contrast"] and terminals[mode] == terminals["contrast"]
    for mode, outputs, terms in [("paired_rows",3,F(33,8)),("contrast",F(11,16),F(7,8))]:
        assert reports[mode]["means"]["phase_3_outputs"]==outputs
        assert reports[mode]["means"]["phase_3_terms"]==terms
    guard = guarded_tests(program, cases)
    reference = verify_reference(program,cases,visits["coordinate"],terminals["coordinate"])
    result = dict(instance=[21,2,4,61], schedule=program.schedule, adder_digits=program.typed.digits,
                  typed_modular_replays=program.typed.calls,
                  adder_sha256=program.typed.provenance.hexdigest(),
                  direct_observer_counts=dict(program.endpoints.counts),
                  direct_observer_sha256=program.endpoints.trace.hexdigest(),
                  mode=reports, tests=guard, comparison=reference)
    print(json.dumps(result, indent=2, sort_keys=True, default=str))


if __name__ == "__main__":
    main()
