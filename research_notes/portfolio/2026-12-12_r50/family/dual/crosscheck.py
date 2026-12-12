"""Enumerate H occupancies first, then fill A row by row and compare orbit sets."""
from hashlib import sha256
from itertools import product
import json
from orbits import cases


def sizes(n, k):
    def visit(m, need, left):
        if need < 0 or need > m or left < 2 * need or left > 3 * need + m:
            return
        if m == 0:
            yield ()
            return
        for size in range(5):
            for more in visit(m - 1, need - int(size >= 2), left - size):
                yield (size,) + more

    for tail in visit(11, k - 1, 2 * n - 2):
        yield (2,) + tail


def occupancies(n, k, mode):
    # a[g], h[g] count all active stays and inward moves in g (0..11).
    for size in sizes(n, k):
        direct = (1, 2, 4, 5, 6, 8, 9, 10)
        choices = [(0, 1) if size[g] >= 2 else (0,) for g in direct]
        for subset in product(*choices):
            a = [0, *subset[:2], 0, *subset[2:5], 0, *subset[5:], 0]
            h = [s - count for s, count in zip(size, a)]
            h[0], a[0] = 0, 1
            if h[1] + h[4] + h[5] > a[2] + a[8] + a[10]:
                continue
            low = a[4] + a[6] - h[8] - h[9]
            if not 0 <= low <= int(mode == "C"):
                continue
            high = int(mode == "C") - low
            for count11 in range(size[11] + 1):
                h[11] = count11
                a[11] = size[11] - h[11]
                a[7] = h[10] + h[11] + high - a[5]
                if not 0 <= a[7] <= size[7]:
                    continue
                h[7] = size[7] - a[7]
                h[3] = n - 1 - sum(h[1:3]) - sum(h[4:])
                if not int(mode != "Q") <= h[3] <= size[3]:
                    continue
                a[3] = size[3] - h[3]
                yield h, a


def alternate(n, k, mode):
    targets = {
        1: (2, 8, 10), 4: (2, 8, 10), 5: (2, 8, 10),
        2: (1, 3, 9, 11), 6: (1, 3, 9, 11), 7: (1, 3, 9, 11),
        3: (1, 2, 3, 8, 9, 10, 11), 8: (4, 6), 9: (4, 6),
        10: (5, 7), 11: (5, 7),
        12: (4, 5, 6, 7) if mode == "C" else (1, 2, 3, 8, 9, 10, 11),
    }

    def fill(i):
        if i == n:
            yield bytes(H + A)
            return
        for g in targets[H[i]]:
            if not a[g] or (H[i] == H[i - 1] and A[i - 1] > g):
                continue
            A[i] = g
            a[g] -= 1
            yield from fill(i + 1)
            a[g] += 1

    for h, a in occupancies(n, k, mode):
        h, a = h[:], a[:]
        H = [12] if mode == "Q" else [3, 12]
        if mode != "Q":
            h[3] -= 1
        H += [g for g, count in enumerate(h) for _ in range(count)]
        A = [0] * n
        a[0] -= 1
        if len(H) != n or sum(a) != n - 1:
            raise ValueError("bad totals")
        yield from fill(1)


def main():
    report = {}
    for n, k in ((13, 12), (12, 12), (12, 11)):
        for mode in "QCR":
            wanted = {bytes(h + a) for h, a in cases(n, k, mode)}
            actual = set()
            for row in alternate(n, k, mode):
                if row in actual:
                    raise ValueError("duplicate assignment")
                actual.add(row)
            if wanted != actual:
                raise ValueError((n, k, mode, len(wanted - actual), len(actual - wanted)))
            digest = sha256(b"".join(sorted(actual))).hexdigest()
            report[f"{n}-{k}-{mode}"] = dict(count=len(actual), sha256=digest)
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
