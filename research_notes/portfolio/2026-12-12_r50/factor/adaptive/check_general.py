"""Finite stress tests for the induction in general.md. Standard library.
Cases of small depth check the first excluded size for every marked prefix.
The proof for arbitrary depth is in the accompanying note.
"""
from collections import Counter


def check(condition, info):
    if not condition:
        raise ValueError(info)


def square(x, p):
    if not x:
        return True
    odd = False
    while x % p == 0:
        x //= p
        odd = not odd
    return not odd and pow(x, (p-1)//2, p) == 1


def local_tests():
    """At the contact exponent, the first three digits suffice to force
    either stipulated answer. Drop unresolved deeper cancellations."""
    counts = Counter()
    for p in (3, 5):
        for sign in ((1, -1) if p == 3 else (1,)):
            units = [x for x in range(p**3) if x % p]
            roots = [r for r in units if square(-2*sign*r, p)]
            for t in units:
                bits = {square(2*sign*(t-r), p) for r in roots if t != r}
                expect = {False} if p == 3 and square(2*sign*t, p) else {False, True}
                check(bits == expect, (p, sign, t, bits))
                counts["unit_parts"] += 1
            for v in range(sign, sign+p*p, p):
                for k in (2, 4):
                    images = {(-r*(2*v+p**k*r)) % p**3 for r in roots}
                    check(images == {x for x in units if square(x, p)}, ("invert", v, k))
                    counts["root_maps"] += 1
            for t in [x for x in range(p*p) if x % p]:
                # A unit shift can be made to fail on all positive
                # levels of this 3-sign, or on the exceptional 5-shift.
                if p == 3 or t % 5 == 3:
                    check(any(not square(t*(2*v+t), p) and (t+2*v) % (p*p)
                              for v in range(sign, sign+p*p, p)), (p, t))
                    counts["failure_choices"] += 1
    return counts


# Row symbols are bit masks. 1 and 2 are the two possible fixed signs,
# 3 is a paired row and 7 a full row. A 0 is unavailable.
def mass(rows):
    """Maximal 3n-p-epsilon on a retained ordered sublist.
    a,b end in a fixed-sign prefix. t may append only full rows."""
    a = b = t = 0
    for x in rows:
        if x == 7:
            t = max(t, a, b) + 3
        elif x == 3:
            t = max(t, a+2, b+2)
        a += 2 * int(x & 1 != 0)
        b += 2 * int(x & 2 != 0)
    return max(a, b, t)


def row_cases(n, p, eps, sign):
    row = (sign,)*p + (3,)*eps + (7,)*(n-p-eps)
    for m in range(n+1):
        # Odd coefficient valuation, or even without equality.
        yield ("odd", m), row, (0,)*m + row[m:], row[:m] + (0,)*(n-m)
        high_on = tuple(x & 1 for x in row[:m])
        high_off = tuple(x & 2 for x in row[:m])
        yield ("gap", m), row, high_on + row[m:], high_off + (0,)*(n-m)
        if m == n:
            continue
        # At equality the favorable sign fails. The other sign can
        # have either fixed answer if marked, both if full.
        x = row[m]
        for bit in ((0, 1) if x in (2, 3) else (None,)):
            on = high_on + ((x & 2) if bit != 0 else 0,) + row[m+1:]
            off = high_off + ((x & 3) if bit != 1 else x & 1,) + (0,)*(n-m-1)
            yield ("pivot", m, bit), row, on, off


def column_cases(n):
    # 0 negative, 1 positive, 2 split
    for h in range(n+1):
        yield ("cut", h), (1,)*h + (0,)*(n-h)
        if h:
            yield ("contact", h-1), (1,)*(h-1) + (2,) + (0,)*(n-h)
    for k in range(n-1):
        yield ("hole", k), (1,)*k + (2,) + (1,)*(n-k-1)


def obstruction(row, on, off, col, b):
    def large(r):
        return mass(r) > 3*b

    def extra(r):
        # The omitted last column extends the chosen triangle.
        if b == 1:
            return False
        return max(sum(bool(x & 1) for x in r),
                   sum(bool(x & 2) for x in r)) >= 3*b//2

    yes = tuple(x if z == 1 else 0 for x, z in zip(on, col))
    if large(yes):
        return "positive"
    j = max([i for i, z in enumerate(col) if z] + [-1])
    if large(off[:j+1] + row[j+1:]):
        return "negative"
    if extra(off[:-1]):
        return "negative+"
    if extra(yes[:max(0, j)]):
        return "positive+"
    if 2 in col:
        k = col.index(2)
        if large(yes[:k] + on[k:k+1]):
            return "contact1"
        if large(off[:k] + row[k:k+1]):
            return "contact0"
    return ""


def stress(depth):
    b = 2**(depth-2)
    results = Counter()
    for marks in range(3*b + 2):
        n = 2*b + 1 + marks//3
        if marks > n:
            continue
        for eps in range(1 + int(marks > 0)):
            p = marks-eps
            for sign in range(1, 2 + int(p > 0)):
                for r, row, on, off in row_cases(n, p, eps, sign):
                    for name, col in column_cases(n):
                        witness = obstruction(row, on, off, col, b)
                        if not witness:
                            # Exceptional depth-two transition. A positive
                            # subtable contains two diagonal entries and
                            # the cross above them. The dropped column j
                            # either extends both rows, or the last row
                            # is full. See the small-depth argument.
                            j, k = r[1], name[1]
                            check(depth == 2 and n == 3 and r[0] == "pivot"
                                  and name[0] == "hole" and k < j,
                                  (n, p, eps, sign, r, name))
                            other = 3-j-k
                            check(on[k] and on[other] and col[j] == col[other] == 1
                                  and (j == 2 or on[other] == 7),
                                  ("small", row, on, off, col))
                            witness = "small"
                        results[witness] += 1
    return results


if __name__ == "__main__":
    print("local", dict(sorted(local_tests().items())))
    for depth in range(2, 6):
        results = stress(depth)
        print("depth", depth, sum(results.values()), dict(sorted(results.items())))
