"""Exact exclusion of surviving relaxed root sign assignments."""


def lift(p):
    a, b, c = p
    return a*a, b*b, c*c, a*b, a*c, b*c



def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def polar(p, q):
    return tuple(a-b-c for a, b, c in
                 zip(lift(tuple(x+y for x,y in zip(p,q))),lift(p),lift(q)))


def det(rows):
    """Fraction-free Gaussian elimination."""
    matrix = [list(a) for a in rows]
    sign = 1
    den = 1
    for j in range(len(matrix)):
        pivot = next((i for i in range(j, len(matrix)) if matrix[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            matrix[j], matrix[pivot] = matrix[pivot], matrix[j]
            sign = -sign
        q = matrix[j][j]
        for u in range(j+1, len(matrix)):
            for v in range(j+1, len(matrix)):
                t = matrix[u][v]*q - matrix[u][j]*matrix[j][v]
                assert t % den == 0
                matrix[u][v] = t//den
        den = q
    return sign*den


def outgoing(f, mask):
    rows = []
    for a,b,k in f.E:
        rows.extend([(a,b,1),(b,a,1)])
    for a,b,k in f.DATA["extra"]:
        rows.append((a,b,1))
    a,b,k = f.DATA["reverse"]
    rows.append((a,b,-1))
    assert len(rows)==126
    groups = [[] for _ in f.P]
    for i, (a,b,d) in enumerate(rows):
        groups[a].append((b,d,1 if (mask>>i)&1 else -1))
    return groups


def common_relation(f):
    p = f.P
    zeros = tuple(lift(p[i]) for i in (18,27,30))
    tests = (polar(p[18],p[19]), polar(p[18],p[27]), lift(p[7]), lift(p[29]))
    left = (131485680, 1775074500, 21806915, 82423224)
    right = (111781678320, 28673411, 2291640)
    assert tuple(dot(left, t) for t in zip(*tests)) == tuple(dot(right,t) for t in zip(*zeros))
    assert min(left) > 0 and det(zeros + tests[:3]) == -6429011472
    return dict(left=left, right=right, determinant=det(zeros+tests[:3]))


def relation_applies(groups):
    mixed = {i for i, g in enumerate(groups) if {s for _,_,s in g} == {-1,1}}
    if not {18,27,30} <= mixed:
        return False
    # Any one outgoing sign supplies a weak inequality at that endpoint.
    for s in (-1,1):
        if ((19,1,s) in groups[18] and (27,1,s) in groups[18]
                and all(any(v == s for _,_,v in groups[i]) for i in (7,29))):
            return True
    return False


def forced_line(f, groups):
    # Q(P5)=Q(P21)=0, and Q(P5-P21)=25 Q(P18).
    # The two signs then force the polar between P5 and P21 to vanish.
    p = f.P
    assert tuple(x-y for x,y in zip(p[5],p[21])) == tuple(5*x for x in p[18])
    assert any(f.cross(p[5],p[21]))
    assert f.N[13] == [74,0,-1]
    assert f.dot(f.N[13],p[5]) == f.dot(f.N[13],p[21]) == 0
    if not all({s for _,_,s in groups[i]} == {-1,1} for i in (5,21)):
        return False
    return any((21,1,s) in groups[5] and any(t==s for _,_,t in groups[18])
               for s in (-1,1))


def verify(f, results):
    data = results["all"]["result"]
    relation = common_relation(f)
    assert len(data["smooth_masks"]) == 4
    assert data["root_orientations"][0][1] == 1
    assert data["root_orientations"][1][1] == 0
    assert data["levels"][-1]["complete_fills"] == 11
    assert f.N[26] == [40,0,-3] and f.N[20] == [235,0,-3]
    rejected = []
    unresolved = []
    for hi, lo in data["smooth_masks"]:
        mask = (hi<<64)+lo
        assert mask < (1<<126)
        groups = outgoing(f,mask)
        if relation_applies(groups):
            rejected.append("positive relation")
        elif forced_line(f,groups):
            rejected.append("line through 5 and 21")
        else:
            unresolved.append((hi,lo))
    return dict(positive_relation=relation, rejected=rejected, unresolved=unresolved)


if __name__ == "__main__":
    import argparse
    import json
    from pathlib import Path
    from importlib.util import module_from_spec, spec_from_file_location
    HERE = Path(__file__).resolve().parent
    spec = spec_from_file_location("local_check", HERE/"check.py")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=HERE.parents[3])
    parser.add_argument("report", type=Path, nargs="?", default=HERE/"counts.json")
    args = parser.parse_args()
    _, f = module.sources(args.root)
    answer = verify(f, json.loads(args.report.read_text()))
    print(json.dumps(answer, indent=2, sort_keys=True))
    assert not answer["unresolved"]
