"""Exact shared first-exit and finite-acceptance certificates for deterministic two-way segments."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Segment:
    word: str
    states: int
    rules: dict        # (symbol, state) -> (next state, direction); absence means halt
    accepting: frozenset

    def check(self):
        s = self.states
        if type(s) is not int or s < 1 or not isinstance(self.word, str):
            raise ValueError('invalid state set or word')
        if any(type(q) is not int or not 0 <= q < s for q in self.accepting):
            raise ValueError('invalid accepting state')
        for (symbol, q), (r, direction) in self.rules.items():
            if not (isinstance(symbol, str) and len(symbol) == 1 and type(q) is int and 0 <= q < s
                    and type(r) is int and 0 <= r < s and type(direction) is int and direction in (-1, 0, 1)):
                raise ValueError('invalid transition')

    def edges(self):
        # A nonnegative value is a raw configuration. -1 is undefined. -(1+e) is named exit e.
        s, n = self.states, len(self.word)
        result = []
        for i, symbol in enumerate(self.word):
            for q in range(s):
                rule = self.rules.get((symbol, q))
                if rule is None:
                    result.append(-1)
                    continue
                r, d = rule
                j = i + d
                if j < 0:
                    result.append(-(2 + r))
                elif j >= n:
                    result.append(-(2 + s + r))
                else:
                    result.append(j*s + r)
        return result


def mask_bytes(truth):
    data = bytearray((len(truth) + 7) // 8)
    for i, value in enumerate(truth):
        if value:
            data[i//8] |= 1 << (i % 8)
    return data


def entry_width(s):
    return ((8*s + 3).bit_length() + 7) // 8


def produce(segment):
    """Construct masks by functional-orbit decomposition, with explicit handling of directed cycles."""
    segment.check()
    n, s = len(segment.word), segment.states
    if not n:
        return b''
    steps = segment.edges()
    endpoint = [None] * len(steps)
    accepts = [False] * len(steps)
    for start in range(len(steps)):
        cur = start
        path, index = [], {}
        while cur >= 0 and endpoint[cur] is None and cur not in index:
            index[cur] = len(path)
            path.append(cur)
            cur = steps[cur]
        if cur < 0:
            end, hit = -cur-1, False
        elif endpoint[cur] is not None:
            end, hit = endpoint[cur], accepts[cur]
        else:
            cut = index[cur]
            cycle = path[cut:]
            end, hit = 0, any(v % s in segment.accepting for v in cycle)
            for v in cycle:
                endpoint[v], accepts[v] = end, hit
            del path[cut:]
        for v in reversed(path):
            hit = hit or (v % s in segment.accepting)
            endpoint[v], accepts[v] = end, hit
    data = mask_bytes(endpoint) + mask_bytes(accepts)
    for side in (0, 1):
        for q in range(s):
            v = side*(n-1)*s + q
            successor = steps[v]
            immediate = q in segment.accepting
            positive = successor >= 0 and accepts[successor]
            code = 4*endpoint[v] + 2*int(immediate) + int(positive)
            data.extend(code.to_bytes(entry_width(s), 'little'))
    return bytes(data)


def certify_forest(marks, successors):
    """Check closure on zero vertices and a finite terminal witness on every positive vertex."""
    size = len(marks)
    visiting = bytearray(size)
    labels = [0] * size
    for start, marked in enumerate(marks):
        if not marked:
            dst = successors[start]
            if dst < -1 or (dst >= 0 and marks[dst]):
                raise ValueError('negative proof is not closed')
            continue
        if labels[start]:
            continue
        cur, path = start, []
        while not labels[cur]:
            if visiting[cur]:
                raise ValueError('positive pointers cycle without a terminal')
            visiting[cur] = 1
            path.append(cur)
            dst = successors[cur]
            if dst < -1:
                label = -dst-1
                break
            if dst == -1 or not marks[dst]:
                raise ValueError('positive pointer has no certified continuation')
            cur = dst
        else:
            label = labels[cur]
        for v in path:
            labels[v] = label
            visiting[v] = 0
    return labels


@dataclass
class Verified:
    segment: Segment
    steps: list
    exits: list
    hits: list

    def outputs(self, vertex):
        """At most three named outputs from an I/C vertex, or the sink itself for X/A."""
        kind = vertex[0]
        if kind in ('X', 'A'):
            return {vertex}
        if kind not in ('I', 'C'):
            raise ValueError('invalid vertex')
        _, pos, q, b = vertex
        n, s = len(self.segment.word), self.segment.states
        if kind == 'I':
            if not n:
                return {('X', 1-pos, q, b)}
            pos *= n-1
        v = pos*s + q
        found = set()
        if self.exits[v]:
            side, r = divmod(self.exits[v]-1, s)
            found.add(('X', side, r, 1))
        if q in self.segment.accepting:
            found.add(('A', b))
        nxt = self.steps[v]
        if nxt >= 0 and self.hits[nxt]:
            found.add(('A', 1))
        return found

    def in_closed_cut(self, entry, vertex):
        return self.outputs(vertex) <= self.outputs(entry)

    def witness(self, entry, target):
        """Expand a verified shared path on demand, including the real step before A1 when needed."""
        if target not in self.outputs(entry):
            return None
        _, side, q, b = entry
        path = [entry]
        n, s = len(self.segment.word), self.segment.states
        if not n:
            return path + [target]
        v = side*(n-1)*s + q
        while True:
            i, q = divmod(v, s)
            path.append(('C', i, q, b))
            if target == ('A', b) and q in self.segment.accepting:
                return path + [target]
            nxt = self.steps[v]
            if nxt < 0:
                assert nxt < -1 and target[0] == 'X'
                return path + [target]
            v, b = nxt, 1


def verify(segment, certificate):
    """Verify all shared instructions, false-set closures and every advertised named entry row."""
    segment.check()
    n, s = len(segment.word), segment.states
    cells = n*s
    count, width = (cells+7)//8, entry_width(s)
    expected = 2*count + 2*s*width if n else 0
    if type(certificate) is not bytes or len(certificate) != expected:
        raise ValueError('certificate length mismatch')
    if not n:
        return Verified(segment, [], [], [])
    masks = []
    for offset in (0, count):
        data = certificate[offset:offset+count]
        if cells % 8 and (data[-1] >> (cells % 8)):
            raise ValueError('nonzero unused certificate bits')
        masks.append([(data[i//8] >> (i % 8)) & 1 for i in range(cells)])
    steps = segment.edges()
    exits = certify_forest(masks[0], steps)
    accept_edges = [-2 if (v % s in segment.accepting) else dst if dst >= 0 else -1
                    for v, dst in enumerate(steps)]
    hits = certify_forest(masks[1], accept_edges)
    offset = 2*count
    for side in (0, 1):
        for q in range(s):
            v = (n-1)*s*side + q
            dst = steps[v]
            flags = 2*int(q in segment.accepting) + int(dst >= 0 and hits[dst] != 0)
            declared = int.from_bytes(certificate[offset:offset+width], 'little')
            if declared != 4*exits[v] + flags:
                raise ValueError('advertised entry row disagrees with shared witnesses')
            offset += width
    return Verified(segment, steps, exits, hits)
