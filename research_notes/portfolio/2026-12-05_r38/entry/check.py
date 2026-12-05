"""Reusable named-entry observer. Only setup and the literal oracle see the original word."""
from itertools import product
from random import Random


def edges(word, states, rules):
    targets = []
    for pos, symbol in enumerate(word):
        for q in range(states):
            rule = rules.get((symbol, q))
            if rule is None:
                targets.append(-1)
                continue
            r, step = rule
            dest = pos + step
            if dest < 0:
                targets.append(-2 - r)
            elif dest == len(word):
                targets.append(-2 - states - r)
            else:
                targets.append(dest * states + r)
    return targets


def forward_profiles(targets, states):
    """Reachable state colors and unique exit, including each cycle exactly once."""
    profiles = [None] * len(targets)
    exits = [None] * len(targets)
    stack_at = [-1] * len(targets)
    for start in range(len(targets)):
        if profiles[start] is not None:
            continue
        path = []
        v = start
        while v >= 0 and profiles[v] is None and stack_at[v] < 0:
            stack_at[v] = len(path)
            path.append(v)
            v = targets[v]
        if v < 0:
            mask, exit_id = 0, -1 - v
        elif profiles[v] is not None:
            mask, exit_id = profiles[v], exits[v]
        else:
            cycle = path[stack_at[v]:]
            mask, exit_id = 0, 0
            for w in cycle:
                mask |= 1 << (w % states)
            for w in cycle:
                profiles[w], exits[w] = mask, exit_id
            del path[stack_at[v]:]
        for w in reversed(path):
            mask |= 1 << (w % states)
            profiles[w], exits[w] = mask, exit_id
    return profiles, exits


class EntryObserver:
    def __init__(self, word, states, rules):
        self.states = states
        self.empty = not word
        self.accepting = [False] * states
        self.counts = [0] * (2 * states)
        self.exits = [0] * (2 * states)
        width = (2 * states + 7) // 8
        self.columns = [bytearray(width) for _ in range(states)]
        if not word:
            return
        targets = edges(word, states, rules)
        profiles, exits = forward_profiles(targets, states)
        for row in range(2 * states):
            side, q = divmod(row, states)
            v = side * (len(word) - 1) * states + q
            self.exits[row] = exits[v]
            dest = targets[v]
            mask = profiles[dest] if dest >= 0 else 0
            for color in range(states):
                if mask >> color & 1:
                    self.columns[color][row // 8] |= 1 << (row % 8)

    def toggle(self, color):
        self.accepting[color] = not self.accepting[color]
        delta = 1 if self.accepting[color] else -1
        for k, block in enumerate(self.columns[color]):
            while block:
                one = block & -block
                self.counts[8*k + one.bit_length() - 1] += delta
                block ^= one

    def outputs(self, side, q, flag):
        if self.empty:
            return {('X', 1-side, q, flag)}
        row = side * self.states + q
        found = set()
        if self.exits[row]:
            exit_side, r = divmod(self.exits[row]-1, self.states)
            found.add(('X', exit_side, r, 1))
        if self.accepting[q]:
            found.add(('A', flag))
        if self.counts[row]:
            found.add(('A', 1))
        return found


def direct(word, rules, accepting, side, q, flag):
    if not word:
        return {('X', 1-side, q, flag)}
    pos = 0 if side == 0 else len(word)-1
    visited, out = set(), set()
    while (pos, q, flag) not in visited:
        visited.add((pos, q, flag))
        if q in accepting:
            out.add(('A', flag))
        move = rules.get((word[pos], q))
        if move is None:
            break
        q, direction = move
        pos += direction
        flag = 1
        if not 0 <= pos < len(word):
            out.add(('X', int(pos >= len(word)), q, flag))
            break
    return out


def matrix_machine(m):
    # Rows, column scanners and column colors are disjoint ranges of size m.
    rules = {}
    for i in range(m):
        rules['H', i] = (i-1 if i else m, 1)
        for bit in '01':
            rules[bit, i] = (i, 1)
        rules['1', m+i] = (2*m+i, 0)
        if i+1 < m:
            rules['0', m+i] = (m+i+1, 1)
            rules['1', 2*m+i] = (m+i+1, 1)
    return rules


def binary_matrix_machine(m):
    # A block-start state and two second-bit states for each row or scanner.
    original = matrix_machine(m)
    codes = {'00': 'H', '01': '0', '10': '1'}
    rules = {}
    for q in range(2*m):
        for first in (0, 1):
            decoding = 2*m + 2*q + first
            rules[str(first), q] = (decoding, 1)
            for second in '01':
                move = original.get((codes.get(str(first) + second), q))
                if move is None:
                    continue
                target, step = move
                rules[second, decoding] = (target if step else 6*m+target-2*m, step)
    for j in range(m-1):
        rules['0', 6*m+j] = (m+j+1, 1)
    return rules


def verify_matrices():
    cases = entries = 0
    for m in (1, 2, 3):
        rules = matrix_machine(m)
        binary_rules = binary_matrix_machine(m)
        for data in product('01', repeat=m*m):
            word = ''.join('H' + ''.join(data[i:i+m]) for i in range(0, m*m, m))
            observer = EntryObserver(word, 3*m, rules)
            binary_word = ''.join({'H':'00', '0':'01', '1':'10'}[c] for c in word)
            binary_observer = EntryObserver(binary_word, 7*m, binary_rules)
            for j in range(m):
                observer.toggle(2*m+j)
                binary_observer.toggle(6*m+j)
                for i in range(m):
                    expected = data[i*m+j] == '1'
                    assert (('A', 1) in observer.outputs(0, i, 0)) == expected
                    assert (('A', 1) in direct(word, rules, {2*m+j}, 0, i, 0)) == expected
                    assert (('A', 1) in binary_observer.outputs(0, i, 0)) == expected
                    assert (('A', 1) in direct(binary_word,binary_rules,{6*m+j},0,i,0)) == expected
                    entries += 1
                observer.toggle(2*m+j)
                binary_observer.toggle(6*m+j)
            cases += 1
    return cases, entries


def verify_edits():
    rng = Random(38)
    edits = rows = 0
    for states in (1, 2, 3, 6, 9):
        for n in (0, 1, 2, 7, 19):
            for _ in range(8):
                word = ''.join(rng.choice('ab') for _ in range(n))
                rules = {(a,q): (rng.randrange(states),rng.choice((-1,0,1)))
                         for a in 'ab' for q in range(states) if rng.randrange(5)}
                observer = EntryObserver(word, states, rules)
                accepting = set()
                for _ in range(19):
                    q = rng.randrange(states)
                    observer.toggle(q)
                    accepting.symmetric_difference_update({q})
                    edits += 1
                    for side, q, flag in product((0,1), range(states), (0,1)):
                        assert observer.outputs(side,q,flag) == direct(word,rules,accepting,side,q,flag)
                        rows += 1
    return edits, rows


if __name__ == '__main__':
    print('Matrices and entries checked on both alphabets:', verify_matrices())
    print('Repeated edits and complete named-output row comparisons:', verify_edits())
