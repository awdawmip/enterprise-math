"""Exact common right word, binary length-three example."""
from itertools import product
import json

ZERO = (0, 0, 0, 0, 0)


def join(p, q):
    """A, B, BA, BAA, BBA before the exponential substitution."""
    a, b, t, u, w = p
    x, y, v, z, h = q
    return a+x, b+y, t+v+b*x, u+z+t*x+b*(x*(x-1)//2), w+h+b*v+(b*(b-1)//2)*x


def read(word):
    a = b = t = u = w = 0
    for c in word:
        if c == "A":
            a += 1
            u += t
            w += b*(b-1)//2
            t += b
        else:
            assert c == "B"
            b += 1
    return a, b, t, u, w


def swap_reverse(s):
    return s[::-1].translate(str.maketrans("AB", "BA"))


PAIRS = (("BA", "AB"), ("ABBAAAAB", "BAAABABA"))
PAIRS += (tuple(map(swap_reverse, PAIRS[1])),)
DEGREES = ((1, 1), (2, 1), (1, 2))


def slots(index, h, k, head):
    x, y = DEGREES[index]
    rows = []
    for j in range(max(h, k)+1):
        a, b = 2**max(0, h-j), 2**max(0, k-j)
        scale = a**x * b**y
        words = tuple(w.replace("A", "A"*a).replace("B", "B"*b) for w in PAIRS[index])
        u, v = map(read, words)
        assert u[:2] == v[:2] and u[index+2]-v[index+2] == scale
        if index:
            assert u[2] == v[2] and u[5-index] == v[5-index]
        count = head if j == 0 else 2**(x+y)-1
        # The positive slot holds V, the negative slot U. A replacement
        # switches the relevant slot to the other word.
        options = {}
        for z in range(-count, count+1):
            options[z] = read(words[0]*max(z, 0) + words[1]*(count-max(z, 0)) +
                              words[1]*max(-z, 0) + words[0]*(count-max(-z, 0)))
        rows.append((scale, options))
    return rows


def selected(rows, n):
    val = ZERO
    sign = 1 if n >= 0 else -1
    n = abs(n)
    for scale, choices in rows:
        digit, n = divmod(n, scale)
        val = join(val, choices[sign*digit])
    assert not n
    return val


def test(h, k):
    a, b = 2**h, 2**k
    r = slots(0, h, k, 1)
    first = selected(r, 0)
    # Find the largest carry over all choices of the quadratic coordinate,
    # then reserve cubic slots uniformly over the whole target box.
    carries = {}
    for t in range(-a*b, a*b+1):
        new = selected(r, t)
        goal = join((0, 0, t, 0, 0), first)
        assert new[:3] == goal[:3]
        carries[t] = (goal[3]-new[3], goal[4]-new[4])
    s1, s2 = a*a*b, a*b*b
    heads = [1 + (max(abs(z[i]) for z in carries.values()) + scale-1)//scale
             for i, scale in enumerate((s1, s2))]
    u, v = slots(1, h, k, heads[0]), slots(2, h, k, heads[1])
    common = join(join(first, selected(u, 0)), selected(v, 0))
    seen = 0
    for t, (du, dw) in carries.items():
        for x, y in product((-s1, -1, 0, 1, s1), (-s2, -1, 0, 1, s2)):
            target = join((0, 0, t, x, y), common)
            got = join(join(selected(r, t), selected(u, x+du)), selected(v, y+dw))
            assert target == got
            seen += 1
    return {"scales": [a, b], "digit_weights": [[n for n, _ in row] for row in (r, u, v)],
            "cubic_head_copies_each_sign": heads, "common_word_counts": common,
            "target_box_halfwidths": [a*b, s1, s2], "tested_targets": seen}


if __name__ == "__main__":
    print(json.dumps({"slot_pairs": PAIRS, "tests": [test(1, 1), test(2, 4), test(5, 3)]},
                     sort_keys=True, indent=2))
