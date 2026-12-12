"""Read the finite support witnesses and eliminate every competitor in a second DP."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from math import lcm
from pathlib import Path
import json

import grid as g
from compute import cases, outer_cases


def other_price(n,y,scores):
    """Append X or Y individually; keep the best cost for each area prefix."""
    d = lcm(*(v.denominator for v in y))
    z = [int(v*d) for v in y]
    layer = [{0:0} for _ in range(n+1)]
    for i in range(1,n+1):
        nxt = [None]*(n+1)
        for j in range(n,-1,-1):
            # j Y still to place. Either append X with these j still present,
            # or append Y from state j+1.
            row = {} if j==n else nxt[j+1].copy()
            h = z[3]*(2*i-1)*j+z[4]*j*j+z[5]*(2*i-1)*j*j
            for k,c in layer[j].items():
                old = row.get(k+j)
                if old is None or old>c+h:
                    row[k+j] = c+h
            nxt[j] = row
        layer = nxt
    assert len(layer[0]) == n*n+1
    return max(F(scores[k]*d-z[0]-z[1]*k-z[2]*k*k-cost,d) for k,cost in layer[0].items())


def read_result(src,outer=False):
    if not src["feasible"]:
        return {"feasible":False, "separator":tuple(map(F,src["separator"]))}
    paths = tuple((tuple(path[0]),path[1]) if outer else tuple(path) for path in src["basis"])
    return {"feasible":True, "basis":paths,
            "weights":tuple(map(F,src["weights"])), "dual":tuple(map(F,src["dual"])),
            "value": F(src["value"])}


def check_certificates():
    src = Path(__file__).with_name("certificates.json").read_bytes()
    runs = json.loads(src)
    info, extra = [], []
    regular = [(tag,mu,a,b,n) for tag,mu,a,b,seq in cases() for n in seq]
    for (tag,mu,a,b,n),case in zip(regular,runs[:len(regular)],strict=True):
        assert not case.get("outer",False)
        assert (case["case"],case["n"]) == (tag,n)
        assert tuple(map(F,case["table"])) == mu and tuple(map(F,case["direction"])) == (a,b)
        raw = case["result"]
        result = read_result(raw)
        interval = g.certify(n,mu,a,b,result)
        count = g.base.brc.shortest_path_multiplicity((n,n,0,0,0,0))
        assert case["score_scale"] == g.objective(n,a,b)[1]
        if interval:
            assert other_price(n,result["dual"],g.objective(n,a,b)[0]) == 0
            bounds = [(interval[0]*10**12)//1,-((-interval[1]*10**12)//1)]
            assert bounds==raw["interval_unit_1e-12"]
            if tag=="moderate" and n==32 or tag=="near_face":
                assert bounds[1] < 10864338876
            if tag=="star":
                assert interval[0] < F(10864338876251717841370,10**24) < interval[1]
        else:
            assert (tag,n)==("near_face",16)
            assert other_price(n,result["separator"],(0,)*(n*n+1)) <= 0
            bounds = "no grid realization at this n"
        info.append({"case":tag, "n":n, "original_words": count, "interval_unit_1e-12":bounds})
    for (tag,mu,a,b,n),case in zip(outer_cases(),runs[len(regular):],strict=True):
        assert case["outer"] and (case["case"],case["n"]) == (tag,n)
        assert tuple(map(F,case["table"])) == mu and tuple(map(F,case["direction"])) == (a,b)
        result = read_result(case["result"],True)
        upper = g.certify(n,mu,a,b,result,outer=True)
        scores,den,_ = g.outer_scores(n,a,b)
        assert den == case["score_scale"]
        y = result["dual"] if upper is not None else result["separator"]
        correction = sum(max(F(0),x*t) for x,t in zip(y,g.shift(n,15)))
        price = other_price(n,y,scores if upper is not None else (0,)*(n*n+1))+correction
        assert price <= 0
        if upper is not None:
            assert price == 0 and tag != "infeasible"
            if tag=="uniform":
                assert upper>=0
            bound = -((-upper*10**12)//1)
            assert bound == case["result"]["upper_unit_1e-12"]
        else:
            assert tag=="infeasible"
            bound = "incompatible even in the outer box"
        extra.append({"case":tag,"n":n,"upper_unit_1e-12":bound})
    return {"cases":info,"outer":extra,"sha256":sha256(src).hexdigest()}


def moment(path):
    return tuple(F(x,y) for x,y in zip(g.column(path),g.scales(len(path))))


def check_shifts():
    """For empirical sources, all offsets are constant on rational subcells."""
    count = cases_checked = variants = 0
    for m in range(2,7):
        source_words = g.base.words(m,m)
        assert len(source_words)==g.base.brc.shortest_path_multiplicity((m,m,0,0,0,0))
        for w in source_words:
            path = tuple(w[i:].count("Y") for i,c in enumerate(w) if c=="X")
            state = moment(path)
            count += 1
            for n in (2,3,4):
                # x offsets and y offsets in intervals of length 1/m suffice.
                total = [0]*6
                for a,b in product(range(m),repeat=2):
                    def row(i):
                        j = (2*m*i+2*a+1)//(2*n)
                        limit = n*path[j]
                        return max(0,(limit-b+m-1)//m)
                    p = tuple(row(i) for i in range(n))
                    assert all(0<=j<=n for j in p)
                    for i,z in enumerate(g.column(p)):
                        total[i] += z
                    variants += 1
                mean = tuple(F(z,m*m*x) for z,x in zip(total,g.scales(n)))
                for i,cap in enumerate((0,0,2,1,1,2)):
                    assert 0 <= mean[i]-state[i] <= F(cap,4*n*n)
                cases_checked += 1
    return {"source_words":count,"grid_pairs":cases_checked,"offset_pairs":variants}


def all_templates(n):
    for xs in combinations(range(2*n),n):
        yield tuple(n+i-pos for i,pos in enumerate(xs))


def check_rank_and_order():
    total = 0
    for n in range(2,10):
        # Cell means of the affine target theta+1/2-t at this path mean.
        p = tuple(range(n,0,-1))
        _,theta,H,U,A,B = moment(p)
        assert A-H-theta+U+F(1,12) == F(1,12*n*n)
        if n<=6:
            # A deterministic rational direction checks both dynamic programs
            # against explicit word enumeration.
            scores = tuple((k*k+5*k+4)%37 for k in range(n*n+1))
            y = tuple(F((-1)**i*(i+1),i+3) for i in range(6))
            best = max(scores[sum(p)]-g.dot(y,g.column(p)) for p in all_templates(n))
            assert best == g.price(n,y,scores)[0] == other_price(n,y,scores)
            total += g.base.brc.shortest_path_multiplicity((n,n,0,0,0,0))
        # Refine the six two-layer words by positive block multiplicities.
        representatives = []
        for w in g.base.WORDS:
            u = "".join(c*(n//2 if w[:i].count(c)==0 else n-n//2) for i,c in enumerate(w))
            representatives.append(tuple(u[i:].count("Y") for i,c in enumerate(u) if c=="X"))
        inv = g.inverse(representatives)
        assert tuple(tuple(g.dot(row,g.column(p)) for p in representatives) for row in inv) == g.ONE
    # Test the high-precision branch against the frozen root enclosures.
    for n in (2,3,5):
        for a,b in ((F(0),F(1)),(F(-3,5),F(-2,5))):
            coarse,d,_ = g.objective(n,a,b)
            fine,r,_ = g.objective(n,a,b,128)
            for c,h in zip(coarse,fine):
                assert c*r <= (h+2)*d and h*d <= (c+2)*r
    return {"enumerated_words":total,"rank_checks":8,"sharp_order_checks":8,
            "finer_score_table_checks":6}


if __name__ == "__main__":
    print(json.dumps({"prior_verifier_blob":g.base_sha, "lp":check_certificates(),
                      "shift":check_shifts(), "controls":check_rank_and_order()},
                     indent=2,sort_keys=True))
