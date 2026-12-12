"""Recheck all pinned inputs, then run independent finite tests and actual moves."""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
from hashlib import sha1, sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations_with_replacement, product
import json
from math import lcm, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("assertions must be enabled")


def module(name, path):
    spec = spec_from_file_location(name, path)
    result = module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


c = module("coupling", HERE/"coupling.py")


def sources(root):
    paths = {}
    for record in json.loads((HERE/"inputs.json").read_text())["groups"]["a3_coupling"]:
        p = root/record["path"]
        data = p.read_bytes()
        assert len(data) == record["bytes"]
        assert sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest() == record["blob"]
        assert sha256(data).hexdigest() == record["sha256"]
        paths[p.name] = p
    return module("shell", paths["verify.py"])


def tally(word):
    return tuple(word.count(i) for i in range(4))


def exact(k, shells):
    # Each partial output word can be reordered arbitrarily. Fix one order,
    # then combine it with every possible order of the next local row.
    words = defaultdict(list)
    for w in product(range(4), repeat=k):
        words[tally(w)].append(w)

    @lru_cache(None)
    def add(old, new):
        w = words[old][0]
        return {tally(tuple(x & y for x,y in zip(w,v))) for v in words[new]}

    inputs = accepted = rejected = holes = tested = 0
    for rows in combinations_with_replacement(words, shells):
        inputs += 1
        possible = {rows[0]}
        for row in rows[1:]:
            possible = set().union(*(add(hist,row) for hist in possible))
        ints = c.pointed(rows)
        if ints:
            tested += 1
            (l0,h0),(l1,h1) = ints
            by_bounds = {(z,a,b,w) for z,a,b,w in words
                         if l0 <= a+w <= h0 and l1 <= b+w <= h1}
            assert by_bounds == possible, (rows,ints)
            for u in range(k+1):
                picked = c.pointed_goal(rows,u)
                if picked is None:
                    assert all(k-g[0] != u for g in possible)
                else:
                    assert picked in possible and picked[0] == k-u
        for goal in words:
            witness = c.realize(rows,goal)
            assert (witness is not None) == (goal in possible), (rows,goal)
            if witness is not None:
                accepted += 1
                assert c.histogram(rows,witness) == goal
            else:
                rejected += 1
        successes = {k-z for z,a,b,w in possible}
        lo,hi = c.bounds(rows)
        assert (min(successes),max(successes)) == (lo,hi)
        assert successes == {v for span in c.spectrum(rows) for v in span}, rows
        if len(successes) != hi-lo+1:
            holes += 1
        for func,want in [(c.minimize,lo), (c.maximize,hi)]:
            check = c.histogram(rows,func(rows))
            assert check in possible and k-check[0] == want
    return dict(total=k, shells=shells, inputs=inputs, accepted=accepted,
                rejected=rejected, with_success_gaps=holes, pointed_inputs=tested)


def local_actions(old):
    pointers = sorted({old.pointer(a,1) for a in old.G})
    assert len(pointers) == 12
    profiles = Counter()
    for low,high in product(old.G,repeat=2):
        d = old.mul(low,old.inv[high])
        masks = []
        for p in pointers:
            for red in old.shell(1):
                f = (old.singleton(p),old.singleton(red))
                x,y = old.image(low,f),old.image(high,f)
                m = sum(1 << j for j in old.witnesses(((x,),(y,))))
                masks.append(m)
                if d == old.e:
                    assert m in (1,3)
                elif d == old.h:
                    assert m in (2,3)
                else:
                    assert m in ((0,1) if old.sign[d] < 0 else (0,2))
        row = tally(masks)
        profiles[str(row)] += 1
        assert c.pointed([row]) is not None
    return dict(action_pairs=sum(profiles.values()), states_per_pair=12*18, profiles=profiles)


def family(old, m):
    # Use a legal target pointer plus one red position in each retained shell.
    n = 2*m
    M = old.mask(n,n)
    P = old.mask(n+1,n+1-m)
    assert old.h in old.legal(old.target(n)) and old.h in old.legal(old.target(n+1))
    K = lcm(*(len(old.shell(i)) for i in range(1,n+1)))
    rows, data, rare = [], [], []
    for i in range(1,n+1):
        groups = defaultdict(list)
        for red in old.shell(i):
            state = (old.singleton(old.target(i)),old.singleton(red))
            low = old.image(old.h,state)
            high = state if i <= m else old.image(old.h,state)
            w = sum(1 << j for j in old.witnesses(((low,),(high,))))
            groups[w].append(red)
        length = len(old.shell(i))
        assert length == 16*i*i+2 and len(groups[3]) == 2
        assert len(groups[2 if i <= m else 1]) == length-2
        repeat = K//length
        rows.append(tuple(repeat*len(groups[t]) for t in range(4)))
        data.append(groups)
        rare.append(2*repeat)
    records = dict(m=m, total=K, rows=rows)
    lo,hi = c.bounds(rows)
    assert lo == (rare[0] if m == 1 else 0) and hi == rare[m-1]+rare[-1]
    records["minimum"] = c.histogram(rows,c.minimize(rows))
    records["maximum"] = c.histogram(rows,c.maximize(rows))
    assert K-records["minimum"][0] == lo and K-records["maximum"][0] == hi
    if m > 1:
        goal = (K-rare[-1],0,0,rare[-1])
        records["only_both"] = c.histogram(rows,c.realize(rows,goal))
        assert records["only_both"] == goal
    else:
        def direct(reds):
            f = tuple((old.singleton(old.target(i)),old.singleton(x))
                      for i,x in enumerate(reds,1)) + ((old.singleton(old.target(n+1)),),)
            low,high = old.routes(f,n,n+1,old.h,old.h,M,P)
            return sum(1 << j for j in old.witnesses((low,high)))

        independent = tally([direct(t) for t in product(old.shell(1),old.shell(2))])
        assert independent == (1024,128,32,4)
        records["independent"] = independent
        records["realized"] = []
        for overlap in range(rare[1]+1):
            goal = (K-sum(rare)+overlap,rare[0]-overlap,rare[1]-overlap,overlap)
            witness = c.realize(rows,goal)
            assert c.histogram(rows,witness) == goal
            labels = []
            for i, pieces in enumerate(witness):
                used = [0]*4
                assigned = []
                for start,end,t in pieces:
                    assert len(assigned) == start
                    pts = data[i][t]
                    for _ in range(start,end):
                        assigned.append(pts[used[t] % len(pts)])
                        used[t] += 1
                assert Counter(assigned) == {x: K//len(old.shell(i+1)) for x in old.shell(i+1)}
                labels.append(assigned)
            assert tally([direct(t) for t in zip(*labels)]) == goal
            records["realized"].append(goal)
    left = prod(8*i*i+1 for i in range(1,m+1))
    right = prod(8*i*i+1 for i in range(m+1,n+1))
    records["product_success_fraction"] = [left+right-1, left*right]
    return records


def large():
    K = 10**80+727
    rows = []
    for i in range(1000):
        z = K//(i+4000)
        a = K//(i+3)
        b = K//(1007-i)
        rows.append((z,a,b,K-z-a-b))
    out = dict(rows=len(rows), total=K)
    for name,func in [("min",c.minimize), ("max",c.maximize)]:
        w = func(rows)
        goal = c.histogram(rows,w)
        assert K-goal[0] == c.bounds(rows)[name == "max"]
        w2 = c.realize(rows,goal)
        assert c.histogram(rows,w2) == goal
        out[name] = dict(histogram=goal, intervals=sum(map(len,w2)), max_per_row=max(map(len,w2)))
    return out


def main():
    arg = argparse.ArgumentParser()
    arg.add_argument("--root", type=Path, default=HERE.parents[3])
    old = sources(arg.parse_args().root)
    reg = old.regression()
    cases = [family(old,m) for m in (1,2,3,4,6,10)]
    big = large()
    local = local_actions(old)
    tests = [exact(k,n) for k,n in [(0,1),(1,5),(2,6),(3,4),(4,3),(5,2),(6,1),(6,2)]]
    print(json.dumps(dict(regression=reg,family=cases,large=big,local=local,exact=tests),
                     indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
