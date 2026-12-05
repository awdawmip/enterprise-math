"""Verified single-state changes to a frozen six-channel R37 segment certificate."""
from dataclasses import dataclass
from r37_certificate import entry_width, verify


NONE, MANY = -1, -2


def join(a, b):
    if a == NONE or a == b:
        return b
    if b == NONE:
        return a
    return MANY


def components(steps):
    """Successor-first SCCs of a partial functional graph, including singleton loops."""
    component = [-1] * len(steps)
    position = [-1] * len(steps)
    groups, parents = [], []

    def register(vertices, parent):
        for v in vertices:
            component[v] = len(groups)
        groups.append(vertices)
        parents.append(parent)

    for start in range(len(steps)):
        if component[start] >= 0:
            continue
        path, v = [], start
        while v >= 0 and component[v] < 0 and position[v] < 0:
            position[v] = len(path)
            path.append(v)
            v = steps[v]
        if v >= 0 and component[v] < 0:
            cut = position[v]
            register(path[cut:], -1)
            del path[cut:]
        for u in reversed(path):
            successor = steps[u]
            register([u], component[successor] if successor >= 0 else -1)
    return groups, parents


@dataclass
class Overlay:
    base: bytes
    masks: dict
    changed_cells: int
    changed_positive_rows: int

    def byte(self, offset):
        if type(offset) is not int or not 0 <= offset < len(self.base):
            raise IndexError('packet offset outside the base')
        return self.base[offset] ^ self.masks.get(offset, 0)

    def materialize(self):
        result = bytearray(self.base)
        for off, mask in self.masks.items():
            result[off] ^= mask
        return bytes(result)


def width(value):
    return max(1, (value.bit_length()+7)//8)


class Index:
    """Trusted dependency index explicitly bound to one verified (word, delta, F, packet)."""

    def __init__(self, segment, old):
        checked = verify(segment, old)
        self.old = old
        self.s = s = segment.states
        self.n = n = len(segment.word)
        self.F = frozenset(segment.accepting)
        self.token_width = ((s-1).bit_length()+7)//8
        self.address_width = width(max(0, len(old)-1))
        self.add, self.remove, self.first, self.order = [], [], [], []
        if not n:
            return
        groups, parents = components(checked.steps)
        signature = []
        children = [[] for vertices in groups]
        sizes = [len(vertices) for vertices in groups]
        roots = []
        self.remove = [[] for q in range(s)]
        self.add = [[] for q in range(s)]
        for c, vertices in enumerate(groups):
            parent = parents[c]
            sig = signature[parent] if parent >= 0 else NONE
            for v in vertices:
                if v % s in self.F:
                    sig = join(sig, v % s)
            for v in vertices:
                if bool(checked.hits[v]) != (sig != NONE):
                    raise ValueError('signatures disagree with verified old hit mask')
            signature.append(sig)
            if sig >= 0:
                self.remove[sig].extend(vertices)
            elif sig == NONE:
                if parent >= 0:
                    children[parent].append(c)
                else:
                    roots.append(c)
        for c in reversed(range(len(groups))):
            parent = parents[c]
            if signature[c] == NONE and parent >= 0:
                sizes[parent] += sizes[c]
        stack = roots
        while stack:
            c = stack.pop()
            left = len(self.order)
            right = left + sizes[c]
            for v in groups[c]:
                intervals = self.add[v % s]
                if intervals and right <= intervals[-1][1]:
                    continue
                if intervals and intervals[-1][1] == left:
                    intervals[-1] = (intervals[-1][0], right)
                else:
                    intervals.append((left, right))
            self.order.extend(groups[c])
            stack.extend(children[c])
        self.first = [[] for v in checked.steps]
        for row in range(2*s):
            side, q = divmod(row, s)
            dst = checked.steps[side*(n-1)*s + q]
            if dst >= 0:
                self.first[dst].append(row)

    def encoded_index(self):
        if not self.n:
            return b''
        w = width(max(self.n*self.s, 2*self.s))
        fields = [len(self.order), sum(map(len,self.add)), sum(map(len,self.remove)), sum(map(len,self.first))]
        fields.extend(self.order)
        for buckets in (self.add, self.remove, self.first):
            off = 0
            fields.append(off)
            for bucket in buckets:
                off += len(bucket)
                fields.append(off)
            for bucket in buckets:
                for item in bucket:
                    if isinstance(item, tuple):
                        fields.extend(item)
                    else:
                        fields.append(item)
        return b''.join(value.to_bytes(w, 'little') for value in fields)

    def token(self, q):
        if type(q) is not int or not 0 <= q < self.s:
            raise ValueError('invalid toggled state')
        return q.to_bytes(self.token_width, 'little')

    def edit(self, token):
        if type(token) is not bytes or len(token) != self.token_width:
            raise ValueError('invalid edit length')
        q = int.from_bytes(token,'little')
        if q >= self.s:
            raise ValueError('invalid toggled state')
        masks = {}
        dc = dp = 0
        if self.n:
            hbase = (self.n*self.s+7)//8
            rows = 2*hbase
            stride = entry_width(self.s)
            def flip(off, val):
                masks[off] = masks.get(off,0) ^ val
            for row in (q, self.s+q):
                flip(rows + row*stride, 2)
            if q in self.F:
                cells = self.remove[q]
            else:
                cells = (self.order[j] for a,b in self.add[q] for j in range(a,b))
            for v in cells:
                dc += 1
                flip(hbase + v//8, 1 << (v % 8))
                for row in self.first[v]:
                    dp += 1
                    flip(rows + row*stride, 1)
        return Overlay(self.old, masks, dc, dp)

    def sparse_wire(self, token):
        masks = self.edit(token).masks
        return token + b''.join(k.to_bytes(self.address_width,'little') + bytes([m]) for k,m in masks.items())

    def check_sparse(self, packet):
        if type(packet) is not bytes:
            raise ValueError('invalid sparse edit type')
        t, w = self.token_width, self.address_width
        result = self.edit(packet[:t])
        if len(packet) != t + (w+1)*len(result.masks):
            raise ValueError('wrong number of changes')
        seen = set()
        for i in range(t,len(packet),w+1):
            k = int.from_bytes(packet[i:i+w],'little')
            if k in seen or result.masks.get(k) != packet[i+w]:
                raise ValueError('unexpected or repeated change')
            seen.add(k)
        return result
