"""Independent small finite checks for the three owner-side notes, using Python 3."""
import hashlib
import itertools
import json
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path


@lru_cache(maxsize=None)
def cyclotomic(n):
    poly = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d == 0:
            poly, rem = divide(poly, cyclotomic(d))
            assert not any(rem)
    return poly


def divide(dividend, divisor):
    # All divisors constructed here are monic. Coefficients use ascending powers.
    rem = list(dividend)
    quotient = [0] * max(0, len(rem) - len(divisor) + 1)
    for j in reversed(range(len(quotient))):
        quotient[j] = rem[j + len(divisor) - 1]
        for i, c in enumerate(divisor):
            rem[i + j] -= quotient[j] * c
    return quotient, rem[:len(divisor) - 1]


def circulant_rank(row):
    return sum(len(cyclotomic(d)) - 1 for d in range(1, len(row) + 1)
               if len(row) % d == 0 and any(divide(row, cyclotomic(d))[1]))


def prime_powers(n):
    for p in range(2, isqrt(n) + 2):
        if n % p == 0:
            q = 1
            while n % p == 0:
                n //= p
                q *= p
            yield p, q
    if n != 1:
        yield n, n


def check_wheels():
    count = 0
    exhibits = {}
    for m in (3, 5, 7, 9, 15, 25, 27, 45, 49, 63, 75, 81, 125, 225):
        squares = {a*a % m for a in range(m)}
        for n in ({1, 7, 11, 17, 19, 23, 31, 77, 91, 119, 217} if m > 81 else range(1, m)):
            if gcd(n, m) != 1:
                continue
            shift = isqrt(n - 1) + 1
            row = [int(((a + shift)**2 - n) % m in squares) for a in range(m)]
            period = 1
            for p, q in prime_powers(m):
                period *= q if pow(n, (p-1)//2, p) == 1 else p
            first = next(d for d in range(1, m + 1) if all(row[i] == row[(i+d) % m] for i in range(m)))
            assert first == period == circulant_rank(row)
            doubled = row * 3
            cumulative = [0]
            for mark in doubled:
                cumulative.append(cumulative[-1] + mark)
            for length in sorted({0, 1, 2, 3, 5, 9, 15, m, m+1, 2*m}):
                if length > 2*m:
                    continue
                window = [cumulative[i+length]-cumulative[i] for i in range(m)]
                actual = circulant_rank(window)
                assert actual == (period-gcd(period, length)+1 if length else 0)
                if m == 225 and length == 15:
                    exhibits[n] = (period, actual)
                count += 1
    return count, exhibits


def follow(table, word, seam, initial, start_left):
    s = len(table[0])
    pos = 0 if start_left else len(word)-1
    state = initial
    crossed = 0
    seen = set()
    while 0 <= pos < len(word):
        if (pos, state) in seen:
            return None
        seen.add((pos, state))
        move = table[word[pos]][state]
        if move is None:
            return None
        state, direction = move
        nxt = pos + direction
        crossed += ((pos < seam) != (nxt < seam))
        pos = nxt
    same = (pos < 0) == start_left
    assert crossed <= 2*s - (2 if same else 1)
    return same, crossed


def check_seams():
    runs = terminal = 0
    for s in (1, 2):
        actions = [None, *itertools.product(range(s), (-1, 0, 1))]
        for rules in itertools.product(actions, repeat=2*s):
            table = (rules[:s], rules[s:])
            for word, seam in (((0, 1), 1), ((0, 1, 0), 1), ((0, 1, 0), 2), ((1, 0, 1, 1), 2)):
                for initial, left in itertools.product(range(s), (False, True)):
                    terminal += follow(table, word, seam, initial, left) is not None
                    runs += 1
    for s in range(1, 25):
        for same in (False, True):
            left = [(i, 1) for i in range(s)]
            right = [(i+1, -1) for i in range(s-1)] + [(s-1, 1)]
            if same:
                left[-1] = (s-1, -1)
            assert follow((left, right), (0, 1), 1, 0, True) == (same, 2*s-(2 if same else 1))
    return runs, terminal


def first_accept(table, word, seam, initial, start_left, accepting):
    size = len(table[0])
    ordinary = size - len(accepting)
    pos = 0 if start_left else len(word)-1
    state, steps, crossed = initial, 0, 0
    seen = set()
    while 0 <= pos < len(word):
        if steps and state in accepting:
            same = (pos < seam) == start_left
            bound = 2*ordinary if same else 2*ordinary + (1 if initial in accepting else -1)
            assert crossed <= bound
            return same, crossed
        if (pos, state) in seen:
            return None
        seen.add((pos, state))
        move = table[word[pos]][state]
        if move is None:
            return None
        state, direction = move
        nxt = pos + direction
        crossed += (pos < seam) != (nxt < seam)
        steps += 1
        pos = nxt
    return None


def check_first_accept():
    total = witnessed = 0
    for size in (1, 2):
        actions = [None, *itertools.product(range(size), (-1, 0, 1))]
        for rules in itertools.product(actions, repeat=2*size):
            table = (rules[:size], rules[size:])
            for mask in range(1, 2**size):
                accepting = {i for i in range(size) if mask & (1 << i)}
                for word, seam in (((0, 1), 1), ((0, 1, 0), 2)):
                    for initial, left in itertools.product(range(size), (False, True)):
                        witnessed += first_accept(table, word, seam, initial, left, accepting) is not None
                        total += 1
    for ordinary, final in itertools.product(range(9), range(1, 4)):
        end = ordinary
        accepting = set(range(ordinary, ordinary+final))
        for inside, same in itertools.product((False,True), repeat=2):
            if not ordinary and not inside:
                continue
            left = [None] * (ordinary+final)
            right = list(left)
            if not ordinary:
                left[end] = (end, 0 if same else 1)
            elif inside:
                left[end] = (0, 1)
                for i in range(ordinary):
                    right[i] = (end if same and i == ordinary-1 else i, -1)
                    left[i] = (i+1, 1)
            else:
                for i in range(ordinary):
                    left[i] = (end if not same and i == ordinary-1 else i, 1)
                    right[i] = (i+1, -1)
            want = 2*ordinary if same else 2*ordinary + (1 if inside else -1)
            assert first_accept((left,right), (0,1), 1, end if inside else 0, True, accepting) == (same, want)
    return total, witnessed


def lambda_fibers(s, q):
    return Counter((-s*a - pow(2*a, -1, q)) % q for a in range(q) if gcd(a, q) == 1)


def check_lanes():
    tested = 0
    for p in (3, 5, 7, 11, 13, 17):
        for e in range(1, 6):
            q = p**e
            if q > 7000:
                continue
            for s in range(3, 38, 2):
                if s % p == 0:
                    continue
                fibers = lambda_fibers(s, q)
                sign = 1 if pow(2*s, (p-1)//2, p) == 1 else -1
                model = Counter({2: ((p - 2 - sign)//2)*p**(e-1)})
                branch = 1 + sign
                model[p**(e//2)] += branch
                for k in range(1, (e-1)//2+1):
                    model[2*p**k] += branch*(p-1)*p**(e-2*k-1)//2
                assert +model == Counter(fibers.values())
                assert sum(a*b for a,b in model.items()) == q-q//p
                # Direct target-by-target check, including for empty fibers.
                roots = Counter(t*t % q for t in range(q))
                assert all(fibers[j] == roots[(j*j - 2*s) % q] for j in range(q))
                tested += 1
    assert lambda_fibers(3, 25)[9] == 5
    assert max(lambda_fibers(3, 35).values()) == 4
    return tested


def check_control():
    s = json.loads(Path(__file__).with_name('source.json').read_text())
    assert len(s['source_blobs']) == 23 and all(len(v) == 40 for v in s['source_blobs'].values())
    for group, head, child in zip(s['groups'],s['heads'],s['published']):
        assert group['mother_problem_id'] == head['objective_id'] == child['objective']
        assert not group['available_for_budget'] and head['objective_status'] == group['status'] == 'OPEN'
        if child['task'] == 'RS-FACTOR-BLIND-QR-CRT-PREFIX-INDEX-COST':
            assert 'generation' not in child  # Historical publication has no prospective parent generation.
        else:
            assert head['objective_generation_id'] == child['generation']
        assert child['terminal'] and child['disposition'] == 'ACCEPTED'
    f = s['filament']
    old, new, pub, review = (f[k] for k in ('old_packet','new_packet','new_publication','old_review'))
    previous, = old['task_publications']
    assert (old['review_id'],old['source_publication_id']) == (review['review_id'],review['publication_id'])
    assert previous['task_id'] == pub['task_id'] == new['task_id']
    assert previous['publication_id'] == pub['supersedes_publication_id'] == pub['migration_source']['source_publication_id']
    assert pub['publication_id'] == new['source_publication_id'] == s['published'][2]['publication']
    assert new['review_id'] == s['published'][2]['review'] and not new['task_publications']
    assert not new['parent_completion_granted'] and not new['parent_final_granted']
    code = json.loads(Path(__file__).with_name('filament_control.json').read_text())
    assert code['source'] == s['source']
    def packet_id(rid, decision, publications, supersedes=None):
        fields = dict(review_id=rid, decision=decision, task_publication_ids=sorted(publications))
        if supersedes:
            fields['supersedes_packet_id'] = supersedes
        payload = json.dumps(fields, sort_keys=True, separators=(',', ':')).encode()
        return 'DFU-' + hashlib.sha256(payload).hexdigest()[:20].upper()
    assert packet_id(old['review_id'],old['decision'],[previous['publication_id']]) == 'DFU-2D01B09A46FE0376ACC4' != old['packet_id']
    assert packet_id(new['review_id'],new['decision'],[]) == new['packet_id']
    exact_ref = review['destination_ref_or_none']
    for proposed in (previous['publication_id'], pub['publication_id']):
        exact = exact_ref == previous['task_id'] + '/' + proposed
        current = proposed == pub['publication_id']
        assert exact != current
        expected = packet_id(old['review_id'],'EXISTING_PUBLISHED_TASK_BOUND',[proposed],old['packet_id'])
        assert code['checked_paths'][f"research_driver_followups/{old['review_id']}/{expected}.json"] == 404
    print('Control: three pinned OPEN heads, ACCEPTED child reviews, connected exact Filament obligation and two publication IDs')


if __name__ == '__main__':
    check_control()
    print('Paid QR: cases and M=225 (effective period, length-15 rank)', check_wheels())
    print('Family129: exhaustive raw runs, terminating runs', check_seams())
    print('Family129: first positive acceptance cases, accepted cases', check_first_accept())
    print('Filament: exact local multiplicity distributions', check_lanes())
