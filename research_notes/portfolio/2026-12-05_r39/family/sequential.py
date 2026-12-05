"""Exact R37 certificate under arbitrary sequential accepting-state toggles."""
from dataclasses import dataclass
from types import MappingProxyType

from r37_certificate import Segment, entry_width, verify


def width(v):
    return max(1, (v.bit_length() + 7) // 8)


def packed(values, size):
    return b''.join(value.to_bytes(size, 'little') for value in values)


def marked(bits, i):
    return bool(bits[i >> 3] & (1 << (i & 7)))


def flip(bits, i):
    bits[i >> 3] ^= 1 << (i & 7)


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


class Topology:
    """Static interval buckets and reverse first-step rows, independent of F."""

    def __init__(self, word, states, rules):
        self.word, self.s = word, states
        self.rules = MappingProxyType(dict(rules))
        model = self.model(frozenset())
        model.check()
        self.N = len(word)*states
        self.order, self.ranges, self.first = [], [], []
        if not self.N:
            return
        steps = model.edges()
        groups, parents = components(steps)
        sizes = [len(group) for group in groups]
        children = [[] for group in groups]
        roots = []
        for c in reversed(range(len(groups))):
            parent = parents[c]
            if parent < 0:
                roots.append(c)
            else:
                sizes[parent] += sizes[c]
                children[parent].append(c)
        self.ranges = [[] for _ in range(states)]
        stack = roots
        while stack:
            c = stack.pop()
            start = len(self.order)
            end = start + sizes[c]
            for v in groups[c]:
                bucket = self.ranges[v % states]
                if bucket and end <= bucket[-1][1]:
                    continue
                if bucket and bucket[-1][1] == start:
                    bucket[-1] = (bucket[-1][0], end)
                else:
                    bucket.append((start,end))
            self.order.extend(groups[c])
            stack.extend(children[c])
        self.first = [[] for v in steps]
        for row in range(2*states):
            side,q = divmod(row,states)
            dst = steps[side*(self.N-states)+q]
            if dst >= 0:
                self.first[dst].append(row)

    def model(self, F):
        return Segment(self.word, self.s, self.rules, frozenset(F))

    def counts(self, F):
        changes = [0]*(self.N+1)
        if self.N:
            for q in F:
                for start,end in self.ranges[q]:
                    changes[start] += 1
                    changes[end] -= 1
        current = 0
        for i in range(self.N):
            current += changes[i]
            yield current

    def wire(self):
        if not self.N:
            return b''
        w = width(max(self.N,2*self.s))
        fields = [sum(map(len,self.ranges)),sum(map(len,self.first)),*self.order]
        for buckets in (self.ranges,self.first):
            total = 0
            fields.append(0)
            for bucket in buckets:
                total += len(bucket)
                fields.append(total)
            for bucket in buckets:
                for item in bucket:
                    if isinstance(item,tuple):
                        fields.extend(item)
                    else:
                        fields.append(item)
        return packed(fields,w)


@dataclass
class Work:
    ranges: int = 0
    visited: int = 0
    inspected: int = 0
    cells: int = 0
    rows: int = 0


class Editor:
    """Keep one original-format packet plus a lazy minimum tree for the current F."""

    def __init__(self, topology, F, packet):
        self.topology = top = topology
        model = top.model(F)
        verify(model,packet)
        self.packet = bytearray(packet)
        self.F = bytearray((top.s+7)//8)
        for q in model.accepting:
            flip(self.F,q)
        self.mask_size = (top.N+7)//8
        self.row_width = entry_width(top.s)
        self.cap = 0
        self.low, self.lazy = [], []
        if top.N:
            self.cap = 1 << (top.N-1).bit_length()
            self.low = [top.s+1]*(2*self.cap)
            self.lazy = [0]*self.cap
            for j,value in enumerate(top.counts(model.accepting)):
                v = top.order[j]
                old_H = marked(self.packet,8*self.mask_size+v)
                if old_H != bool(value):
                    raise ValueError('base disagrees with topology')
                self.low[self.cap+j] = value
            for k in reversed(range(1,self.cap)):
                self.low[k] = min(self.low[2*k],self.low[2*k+1])

    def _shift(self,k,d):
        self.low[k] += d
        if k < self.cap:
            self.lazy[k] += d

    def _push(self,k):
        delta = self.lazy[k]
        if delta:
            self._shift(2*k,delta)
            self._shift(2*k+1,delta)
            self.lazy[k] = 0

    def toggle(self,q):
        top = self.topology
        if type(q) is not int or not 0 <= q < top.s:
            raise ValueError('invalid state name')
        decrement = marked(self.F,q)
        delta = -1 if decrement else 1
        threshold = int(decrement)
        flip(self.F,q)
        work = Work()
        if not top.N:
            return work
        windows = top.ranges[q]
        work.ranges = len(windows)
        cursor = 0
        row_base = 2*self.mask_size
        for row in (q,top.s+q):
            self.packet[row_base+row*self.row_width] ^= 2

        def collect(k,a,b):
            work.inspected += 1
            if self.low[k] != threshold:
                return
            if b-a == 1:
                v = top.order[a]
                flip(self.packet,8*self.mask_size+v)
                work.cells += 1
                for row in top.first[v]:
                    self.packet[row_base+row*self.row_width] ^= 1
                    work.rows += 1
                return
            self._push(k)
            mid = (a+b)//2
            collect(2*k,a,mid)
            collect(2*k+1,mid,b)

        def update(k,a,b):
            nonlocal cursor
            work.visited += 1
            if cursor == len(windows) or b <= windows[cursor][0]:
                return
            lo,hi = windows[cursor]
            if lo <= a and b <= hi:
                collect(k,a,b)
                self._shift(k,delta)
                if b == hi:
                    cursor += 1
                return
            self._push(k)
            mid = (a+b)//2
            update(2*k,a,mid)
            update(2*k+1,mid,b)
            self.low[k] = min(self.low[2*k],self.low[2*k+1])

        update(1,0,self.cap)
        assert cursor == len(windows)
        return work

    def export(self):
        return bytes(self.packet)

    def accepting(self):
        return frozenset(q for q in range(self.topology.s) if marked(self.F,q))

    def verify_export(self, advertised):
        """Independent R37 graph verifier, requiring the bound frozen input."""
        return verify(self.topology.model(self.accepting()),advertised)

    def dynamic_wire(self):
        top = self.topology
        return (bytes(self.F) + self.export() + packed(self.low[1:],width(top.s+1))
                + packed((x+top.s for x in self.lazy[1:]),width(2*top.s)))

    def audit_counts(self):
        """Check every maintained tree node and effective leaf against fresh interval sweeps."""
        top = self.topology
        expected = list(top.counts(self.accepting()))
        def walk(k,ancestors):
            if k >= self.cap:
                pos = k-self.cap
                want = expected[pos] if pos < top.N else top.s+1
                if ancestors + self.low[k] != want:
                    raise ValueError('incorrect leaf multiplicity')
                if pos < top.N and marked(self.packet,8*self.mask_size + top.order[pos]) != bool(want):
                    raise ValueError('incorrect hit bit')
                return
            if self.low[k] != min(self.low[2*k],self.low[2*k+1])+self.lazy[k]:
                raise ValueError('incorrect subtree minimum')
            walk(2*k,ancestors+self.lazy[k])
            walk(2*k+1,ancestors+self.lazy[k])
        if self.cap:
            walk(1,0)
