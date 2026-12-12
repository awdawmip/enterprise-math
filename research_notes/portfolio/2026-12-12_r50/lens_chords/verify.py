"""Borsuk R6 portable author check. Standard Python 3.10+, integer / rational only."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import isqrt
import json

PREC = 10**16
ROWS = range(5)
TARGET = F("1.056")


def check(value):
    if not value:
        raise ValueError("certificate failed")


def lower(x):
    y = F(x) * PREC**2
    return F(isqrt(y.numerator // y.denominator), PREC)


def upper(x):
    return lower(x) + F(1, PREC)


def floor_text(x, digits=10):
    scale = 10**digits
    n = int(x * scale // 1)
    check(n > 0)
    return f"{n // scale}.{n % scale:0{digits}d}"


def lens():
    R2 = F(12, 7)
    r, R = lower(R2), upper(R2)
    q, m, t, b, lam = map(F, ["1.138", ".813", ".161", ".37", ".3089"])
    s = q / 2
    slack = {
        "full_1_first": R2 - q*q - s*s - t*t - 2*t*s*b,
        "full_1_second": 4 - q*q - s*s - (R-t)**2 - 2*(R-t)*s*m,
        "full_2": t - (R+t)*(m-b)/lower(6) + (2-R2)/R,
        "full_3": R2 - F(6, 5)*q*q - t*t - 2*t*q*m/lower(5),
        "full_4_first": R2 - lam*lam - q*q,
        "full_4_second": 4 - lam*lam - q*q - R2 + 2*r*lam*m - 2*R*q/lower(5),
        "full_5_first": R2 - lam*lam - F(5, 4)*q*q,
        "full_5_second": 4 - lam*lam - F(5, 4)*q*q - R2 + 2*r*lam*m
                         - R*q*upper(2*(1-m*m))
    }
    q, t = F("1.064"), F(".173")
    S = q / lower(3)
    slack.update({
        "strips_two_equalities": 2 - q*q - S*S,
        "strips_opposite": 1 - 2*S*S,
        "strips_adjacent": 2 - S*(2 + upper(F(3, 2))),
        "strips_edge_same_index": 1 - q*q/2,
        "strips_monotone_at_quarter": 5*q*q/4 - q*q,
    })
    for k, u0, u1, V in [("positive", t, t, R2), ("negative", r-t, R-t, F(4))]:
        d0, d1 = V - q*q - u1*u1, V - q*q - u0*u0
        L = lower(V-q*q) - u1
        x0, x1 = ((q/upper(3), S) if k == "positive" else
                  (L, upper(V-q*q)-u0))
        check(L < S and d0 > S*S and L > q/2 and u0 > 0)
        slack[k + "_P_second_derivative"] = 10 + (3*L*L-d1)/(u0*u0 if 3*L*L<d1 else u1*u1)
        if k == "positive":
            slack[k + "_minus_derivative"] = (2*lower(6) - 10*x1
                                               + x0*(d0-x1*x1)/(u1*u1))
        else:
            slack[k + "_derivative"] = (-2*upper(6) + 10*x0
                                          - x1*(d1-x0*x0)/(u0*u0))
        slack[k + "_P"] = (2 - q*q - 2*upper(6)*x1 + 5*x0*x0
                             + (d0-x1*x1)**2/(4*u1*u1))
        check(slack[k + "_P"] > F(".00079"))
    z = 2*lower(3)/TARGET
    slack["support_size"] = z - 1 - upper(2) - upper(F(3,4))
    slack["multiplicity_2"] = z - upper(F(3,2)) - upper(F(5,4)) - upper(F(7,8))
    slack["multiplicity_4"] = z - upper(F(5,4)) - upper(F(11,8)) - F(".989")
    slack["distinct_support"] = (F(3,4) - (F(3,4)*F(".989") +
                                  upper(F(7,16)*(1-F(".989")**2)))**2)
    return {k: floor_text(x) for k, x in slack.items()}


# An ordered form (P,N) on five active row indices denotes a quadrangle's
# positive and negative pairs. In FORM the order is essential, in CLASS it is
# forgotten by ordering the two pairs lexicographically.
PAIR = list(combinations(ROWS, 2))
FORM = [(p,n) for p in PAIR for n in PAIR if set(p).isdisjoint(n)]
CLASS = [(p,n) for p,n in FORM if p<n]
MISS = [next(iter(set(ROWS)-set(p+n))) for p,n in CLASS]
EDGES = [tuple(PAIR.index(tuple(sorted((i,j)))) for i in p for j in n)
         for p,n in CLASS]
BITS = [sum(1 << (5*i+j) for i in p for j in n) for p,n in FORM]
OPTIONS = {1<<a: [i for i,mask in enumerate(BITS) if mask>>a & 1] for a in range(25)}
D2 = [tuple(int(j in p)-int(j in n) for j in ROWS) for p,n in CLASS]


def permuted(pair, perm):
    return tuple(sorted(perm[j] for j in pair))


def action(perm):
    return tuple(FORM.index((permuted(p, perm), permuted(n, perm))) for p,n in FORM)


ACTIONS = [action(perm) for perm in permutations(ROWS)]
UNSIGNED = [tuple(CLASS.index(tuple(sorted(FORM[op[FORM.index(x)]]))) for x in CLASS)
            for op in ACTIONS]


def local_lists(ids=(0,), seen=BITS[0], once=BITS[0]):
    # Finish one as yet unpaired directed edge. Every local occurrence is
    # connected to the starting quadrangle through such shared edges.
    if not once:
        yield tuple(sorted(ids))
    elif len(ids)<8:
        for i in OPTIONS[once & -once]:
            if BITS[i] & (seen ^ once):
                continue
            yield from local_lists(ids+(i,), seen | BITS[i], once ^ BITS[i])


def local_catalog():
    catalog = defaultdict(set)
    seen = set()
    for ids in local_lists():
        if ids in seen:
            continue
        active = {(s,j) for i in ids for s,pair in enumerate(FORM[i]) for j in pair}
        if len(active) != len(ids)+2 or any(FORM.index(FORM[i][::-1]) in ids for i in ids):
            continue
        for op in ACTIONS:
            ordered = tuple(sorted(op[i] for i in ids))
            seen.add(ordered)
            data = tuple(sorted((CLASS.index(tuple(sorted(FORM[i]))),
                                 1 if FORM[i] in CLASS else -1) for i in ordered))
            if data[0][1]<0:
                data = tuple((i,-sign) for i,sign in data)
            catalog[tuple(i for i,_ in data)].add(data)
    return catalog


def support_lists():
    # Sorted lexicographic orbit representatives have canonical prefixes.
    last = {()}
    for _ in range(10):
        new = set()
        for prefix in sorted(last):
            repeated = {MISS[i] for i in prefix if prefix.count(i)>=2}
            for i in range(prefix[-1] if prefix else 0, len(CLASS)):
                if prefix.count(i)>=3 or (i in prefix and repeated and MISS[i] not in repeated):
                    continue
                y = prefix + (i,)
                if any(tuple(sorted(op[j] for j in y)) < y for op in UNSIGNED):
                    continue
                new.add(y)
                graph = Counter(edge for j in y for edge in EDGES[j])
                b = len(y)+5-len(graph)
                if (2<=b<=5 and min(graph.values())>=3
                        and len({MISS[j] for j in y})>=2):
                    yield y,b
        last = new


def ledgers(y, b, catalog):
    options = [row for row in sorted(catalog)
               if len(row)<=2*b-2 and all(row.count(i)<=y.count(i) for i in row)]
    remaining = Counter(y+y)

    def visit(count, start, path):
        if not count:
            if sum(remaining.values())==0:
                yield from product(*(sorted(catalog[row]) for row in path))
            return
        if not 2*count<=sum(remaining.values())<=(2*b-2)*count:
            return
        for idx in range(start, len(options)):
            row = options[idx]
            if any(remaining[i]<row.count(i) for i in row):
                continue
            remaining.subtract(row)
            yield from visit(count-1, idx, path+(row,))
            remaining.update(row)

    yield from visit(b,0,())


def sum_columns(ledger, values):
    return [tuple(sum(sign*values[i][j] for i,sign in row) for j in ROWS) for row in ledger]


def weight_vectors(ledger, y):
    old = sum_columns(ledger,D2)
    chosen = {}
    for i in set(y):
        z = [sum(sign*column[j] for row,column in zip(ledger,old)
                 for k,sign in row if k==i) for j in ROWS]
        p,n = CLASS[i]
        chosen[i] = tuple((2 if z[j]<z[sum(p)-j] else 1 if z[j]==z[sum(p)-j] else 0)
                          if j in p else
                          (-2 if z[j]>z[sum(n)-j] else -1 if z[j]==z[sum(n)-j] else 0)
                          if j in n else 0 for j in ROWS)
    for step in (0,1):
        # Values are eight times the actual signed coefficients.
        rows = {i: tuple((4-step)*a+step*b for a,b in zip(D2[i],chosen[i]))
                for i in chosen}
        for i,vec in rows.items():
            p,n = CLASS[i]
            check(sum(vec[j] for j in p)==8 and sum(vec[j] for j in n)==-8)
            check(sum(map(abs,vec))==16)
        yield step,rows


def singular_sum(columns, g):
    # Integer Gram matrix. The desired squared singular values have
    # denominator 2*(8*g)^2. The five-dimensional image has row sum zero.
    check(all(sum(col)==0 for col in columns))
    den = 2*(8*g)**2
    gram = [[sum(a*b for a,b in zip(x,y)) for y in columns] for x in columns]
    power, traces, coeff = gram, [0], [1]
    for k in range(1,5):
        traces.append(sum(row[j] for j,row in enumerate(power)))
        term = sum((-1)**(j+1)*coeff[k-j]*traces[j] for j in range(1,k+1))
        check(term>=0 and term%k==0)
        coeff.append(term//k)
        power = [[sum(a*b for a,b in zip(x,y)) for y in gram] for x in power]
    p1,p2,p3,p4 = [F(coeff[k],den**k) for k in range(1,5)]
    x = 2*upper(p1)
    y = x*x/2
    w0,w1 = lower(p4),upper(p4)
    for _ in range(20):
        z = upper(p3+2*y*w1)
        y = upper(p2+2*x*z-2*w0)
        x = upper(p1+2*y)
    return x


def bound(ledger,y):
    g = len(y)
    for step,weights in weight_vectors(ledger,y):
        A = singular_sum(sum_columns(ledger,weights),g)
        B = upper(F(sum(sum(abs(weights[i][j]) for i in y)**2 for j in ROWS), (8*g)**2))
        if A>1:
            continue
        gap = 2*lower(3)/TARGET - upper(2)*A - upper(2-A*A) - B
        if gap>0:
            return step,gap
    raise ValueError(("uncovered incidence",ledger,y))


def enumerate_five():
    catalog = local_catalog()
    total = active = 0
    gaps = []
    weights = Counter()
    for y,b in support_lists():
        total += 1
        used = False
        for ledger in ledgers(y,b,catalog):
            used = True
            step,gap = bound(ledger,y)
            weights[step] += 1
            gaps.append(gap)
        active += int(used)
    return {
        "local_unsigned_types":len(catalog), "local_signed_types":sum(map(len,catalog.values())),
        "global_multisets":total, "with_local_assignments":active,
        "all_signed_assignments":len(gaps),
        "quarter_steps_first_passing":dict(sorted(weights.items())),
        "minimum_gap_lower":floor_text(min(gaps))
    }


def main():
    results = {"strict_slack_lower":lens(), "five_rows":enumerate_five()}
    print(json.dumps(results, sort_keys=True, indent=2))


if __name__=="__main__":
    main()
