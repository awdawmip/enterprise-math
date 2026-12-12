"""Rebuild the selected LP certificates. All search paths and dual entries are exact."""
from fractions import Fraction as F
import json
import grid as g


def cases():
    inner = g.target(F(1,336))
    mid = g.target(F(1,10))
    biased = tuple((9*x+(i==0))/10 for i,x in enumerate(mid))
    return [
        ("near_face",inner,F(0),F(1),(16,32)),
        ("moderate",mid,F(0),F(1),(4,8,16,32)),
        ("biased",biased,F(3,5),F(2,5),(8,16)),
        ("star",g.STAR,F(0),F(1),(16,)),
    ]


def outer_cases():
    return [
        ("near_face",g.target(F(1,336)),F(0),F(1),32),
        ("moderate",g.target(F(1,10)),F(0),F(1),32),
        ("uniform",(F(1,6),)*6,F(0),F(1),16),
        ("infeasible",(F(0),F(1),F(0),F(0),F(0),F(0)),F(0),F(1),4),
    ]


def rebuild():
    out = []
    for tag,mu,a,b,steps in cases():
        warm = None
        for n in steps:
            scores,den,_ = g.objective(n,a,b)
            result = g.solve(n,mu,scores,warm)
            bounds = g.certify(n,mu,a,b,result)
            if bounds is not None:
                result["interval_unit_1e-12"] = [
                    (bounds[0]*10**12)//1,-((-bounds[1]*10**12)//1)]
                warm = g.refine(result["basis"],2)
            out.append({"case":tag,"n":n,"table":mu,"direction":(a,b),"score_scale":den,
                        "result":result})
    for tag,mu,a,b,n in outer_cases():
        scores,den,_ = g.outer_scores(n,a,b)
        result = g.solve(n,mu,scores,outer=True)
        upper = g.certify(n,mu,a,b,result,outer=True)
        if upper is not None:
            result["upper_unit_1e-12"] = -((-upper*10**12)//1)
        out.append({"case":tag,"n":n,"table":mu,"direction":(a,b),"score_scale":den,
                    "result":result,"outer":True})
    return out


if __name__ == "__main__":
    print(json.dumps(rebuild(),default=str,sort_keys=True,indent=2))
