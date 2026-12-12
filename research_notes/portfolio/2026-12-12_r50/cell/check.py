"""Two pinned address trace consumers, exact fibres, and independent word count."""
from collections import Counter, defaultdict
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
import json
from math import comb
from pathlib import Path

from summary import (ROOT, PINS, DIRS, CODES, LABEL, Rank,
                     scan, layers, compatible, trajectory, fold, wire, address,
                     encode_raw_slice, decode_raw_slice)


def digest(obj):
    return sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def directions(word):
    return "".join(LABEL[d] for d in word)


def projected_path(labels):
    x = y = 0
    result = [(x, y)]
    raw = dict(zip(CODES, DIRS.values()))
    for step in labels:
        u, v = raw[step]
        x += u
        y += v
        result.append((x, y))
    return result


def multi(labels):
    """Count all different wire words for the given direction word."""
    if not labels:
        return 1
    points = projected_path(labels)
    x, y = zip(*points)
    diff = [a - b for a, b in points]
    mixed = len(set(labels) & set("RL")) and len(set(labels) & set("UD"))
    total = 3 if mixed else 2
    total += sum(max(t) - min(t) for t in (x, y, diff))
    for i in range(min(x), max(x)):
        for j in range(min(y), max(y)):
            seen = 0
            for a, b in points:
                if a > i and b > j:
                    seen |= 4
                elif a <= i and a - b <= i - j:
                    seen |= 1
                else:
                    seen |= 2
            total += seen == 7
    return total


def all_short(tables):
    # Full 16-ary enumeration through length 4. The decoder, not the mask
    # composition algorithm, determines admissibility for each whole word.
    counts = []
    for n in range(5):
        fibers, by_label = Counter(), Counter()
        for word in product(LABEL, repeat=n):
            actual = scan(word)
            assert fold(word) == actual
            if not actual[7]:
                continue
            labels = directions(word)
            by_label[labels] += 1
            fibers[actual] += 1
            m = actual[3:6]
            J = next(j for j in range(1, 8) if actual[7] >> j & 1)
            start = tuple(-x + int(not (J >> k & 1)) for k, x in enumerate(m))
            assert trajectory(decode_raw_slice(address(start)), labels) == word
        assert fibers == tables[n]
        for labels in map("".join, product(CODES, repeat=n)):
            assert by_label[labels] == multi(labels)
        counts.append(sum(fibers.values()))
    totals = []
    for n in range(9):
        direct = sum(multi(labels) for labels in product(CODES, repeat=n))
        assert direct == sum(tables[n].values())
        totals.append(direct)
    return dict(full_16ary_counts=counts, direction_sum_totals=totals)


def geodesic_sizes(a, b, c, d):
    k, l, rights = a + b, c + d, a + c
    answer = []
    all_three = 0
    for j in range(max(0, rights - l), min(k, rights) + 1):
        n = comb(k, j) * comb(l, rights - j)
        if j > a:
            all_three += n
        elif j == 0 and d > a:
            answer.extend([comb(l - 1, rights - 1), comb(l - 1, rights)])
        else:
            answer.append(n)
    assert all_three and sum(answer) + all_three == comb(k + l, rights)
    return sorted(answer + [all_three])


def geodesics():
    paths = cases = 0
    for a, b, c, d in product(range(4), range(1, 5), range(1, 5), range(4)):
        h = a + b + c + d
        if h > 10:
            continue
        sizes = Counter()
        for rows in combinations(range(h), a + c):
            labels = "".join("R" if j in rows else "D" for j in range(h))
            state = fold(trajectory((-a, b), labels))
            assert compatible(state, encode_raw_slice((-a, b)))
            sizes[state] += 1
            paths += 1
        assert sorted(sizes.values()) == geodesic_sizes(a, b, c, d), (a, b, c, d)
        cases += 1
    return dict(parameter_sets=cases, paths=paths)


def consumers(tables):
    path = ROOT / "tests/test_cell_address_contract.py"
    spec = spec_from_file_location("_original_address_consumer", path)
    test = module_from_spec(spec)
    spec.loader.exec_module(test)
    assert DIRS == test.DIRS
    raw_step = test.step_cell
    events = []

    def observe(start, direction):
        final = raw_step(start, direction)
        d = wire(start, final)
        assert LABEL[d] == CODES[list(DIRS).index(direction)]
        events.append((start, d, final))
        return final

    def read(length):
        body = events[:length]
        del events[:length]
        assert len(body) == length
        assert all(x[2] == y[0] for x, y in zip(body, body[1:]))
        a, z = body[0][0], body[-1][2]
        word = tuple(e[1] for e in body)
        state = fold(word)
        assert compatible(state, a) and state[:3] == wire(a, z) and scan(word) == state
        return decode_raw_slice(a), word, state

    try:
        test.step_cell = observe
        test.CellAddressContractTests("test_random_paths").test_random_paths()
        traces = []
        collision = None
        for case in range(100):
            start, word, state = read(100)
            labels = directions(word)
            traces.append([start, labels, state])
            assert trajectory(start, labels) == word
            if collision is not None:
                continue
            for i in range(99):
                if labels[i] == labels[i + 1]:
                    continue
                wrong = labels[:i] + labels[i:i + 2][::-1] + labels[i + 2:]
                altered = trajectory(start, wrong)
                if fold(altered) != state:
                    continue
                actual = projected_path(labels)[i + 1]
                other = projected_path(wrong)[i + 1]
                assert actual != other and scan(altered) == state
                collision = dict(zero_based_case=case, start=start, expected=labels, swapped=wrong,
                                 first_disagreement=i + 1, summary=state,
                                 decoded_expected=[x + v for x, v in zip(start, actual)],
                                 decoded_swapped=[x + v for x, v in zip(start, other)])
                break
        assert not events and collision
        test.CellAddressContractTests("test_brc_words_not_erased").test_brc_words_not_erased()
        by_state = defaultdict(list)
        for _ in range(15):
            start, word, state = read(6)
            assert start == (-2, 1)
            by_state[state].append(word)
        _, inverse, _ = read(2)
        assert directions(inverse) == "RL" and not events
    finally:
        test.step_cell = raw_step
    assert sorted(map(len, by_state.values())) == [3, 3, 9]
    classes = []
    for state, words in sorted(by_state.items()):
        rank = Rank(tables[:7], state)
        ordered = sorted(words)
        assert rank.count == len(ordered)
        for i, w in enumerate(ordered):
            assert rank.rank(w) == i and rank.unrank(i) == w
        classes.append(dict(summary=state, words_in_wire_order=list(map(directions, ordered))))
    return dict(random_paths=len(traces), random_sha256=digest(traces),
                prefix_collision=collision, six_step_classes=classes)


def census(tables):
    out = []
    for h, states in enumerate(tables):
        total = sum(states.values())
        R = max(states.values())
        target = min(s for s, n in states.items() if n == R)
        bound = comb(h, h // 2)**2
        assert R <= bound
        assert all(0 in s[3:6] and any(a == b for a, b in zip(s, s[3:6])) for s in states)
        out.append(dict(H=h, total=total, summaries=len(states), largest=R,
                        extra_bits=(R - 1).bit_length(), upper=bound, representative=target,
                        table_sha256=digest(sorted(states.items()))))
    final = out[-1]
    rank = Rank(tables, final["representative"])
    for x in (0, rank.count // 2, rank.count - 1):
        word = rank.unrank(x)
        assert scan(word) == rank.target and rank.rank(word) == x
    for x in (True, -1, rank.count):
        try:
            rank.unrank(x)
        except ValueError:
            continue
        raise AssertionError("out of range")
    for call, args in ((rank.rank, (((True, 0, 0),) * rank.H,)),
                       (compatible, (rank.target, (1, 1, 0))),
                       (rank.rank, ((),))):
        try:
            call(*args)
        except (TypeError, ValueError):
            continue
        raise AssertionError("bad type or length")
    return out


def main():
    tables = layers(16)
    pins = dict(PINS)
    for name in ("summary.py", "check.py"):
        pins[name] = sha256((Path(__file__).resolve().parent / name).read_bytes()).hexdigest()
    result = dict(source_sha256=pins, consumers=consumers(tables), geodesics=geodesics(),
                  independent=all_short(tables), census=census(tables))
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
