"""One-edge surgery on a verified R37 deterministic two-way segment."""
from dataclasses import dataclass
from types import MappingProxyType

from r37_certificate import Segment, entry_width, verify


def width(maximum):
    return max(1,(maximum.bit_length()+7)//8)


def pack(values,w):
    return b''.join(v.to_bytes(w,'little') for v in values)


def bit(data,i):
    return bool(data[i//8] & (1 << (i%8)))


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


class Basin:
    """For every pivot give its reverse reachability set as one DFS interval."""

    def __init__(self,steps,row_nodes):
        groups,parents = components(steps)
        sizes = [len(group) for group in groups]
        children = [[] for group in groups]
        roots = []
        for c in reversed(range(len(groups))):
            par = parents[c]
            if par < 0:
                roots.append(c)
            else:
                sizes[par] += sizes[c]
                children[par].append(c)
        self.lo,self.hi = [0]*len(steps),[0]*len(steps)
        self.order = []
        stack = roots
        while stack:
            c = stack.pop()
            lo = len(self.order)
            for u in groups[c]:
                self.lo[u] = lo
                self.hi[u] = lo+sizes[c]
            self.order.extend(groups[c])
            stack.extend(children[c])
        # Several rows may share the first position of one SCC.
        by_position = [[] for u in steps]
        for row,v in enumerate(row_nodes):
            if v >= 0:
                by_position[self.lo[v]].append(row)
        self.offsets,self.row_ids = [0],[]
        for bucket in by_position:
            self.row_ids.extend(bucket)
            self.offsets.append(len(self.row_ids))

    def contains(self,pivot,v):
        return v >= 0 and self.lo[pivot] <= self.lo[v] < self.hi[pivot]

    def vertices(self,u):
        for i in range(self.lo[u],self.hi[u]):
            yield self.order[i]

    def rows(self,u):
        for j in range(self.offsets[self.lo[u]],self.offsets[self.hi[u]]):
            yield self.row_ids[j]

    def fields(self):
        for group in (self.lo,self.hi,self.order,self.offsets,self.row_ids):
            yield from group


class Index:
    def __init__(self,segment,old_packet):
        self.base = Segment(segment.word,segment.states,MappingProxyType(dict(segment.rules)),frozenset(segment.accepting))
        checked = verify(self.base,old_packet)
        self.old = old_packet
        self.n,self.s = len(self.base.word),self.base.states
        self.N = self.n*self.s
        self.h,self.b = (self.N+7)//8,entry_width(self.s)
        self.steps,self.exits = checked.steps,checked.exits
        self.unique = bytearray((self.n+7)//8)
        seen = {}
        for i,c in enumerate(self.base.word):
            seen[c] = i if c not in seen else -1
        for i in seen.values():
            if i >= 0:
                self.unique[i//8] |= 1 << (i%8)
        self.B,self.C = None,None
        if not self.N:
            return
        starts = [self.start(row) for row in range(2*self.s)]
        stopped = [-1 if v%self.s in self.base.accepting else dst for v,dst in enumerate(self.steps)]
        self.B = Basin(self.steps,starts)
        self.C = Basin(stopped,[self.steps[v] for v in starts])

    def start(self,row):
        side,q = divmod(row,self.s)
        return side*(self.N-self.s)+q

    def hit(self,v):
        return v >= 0 and bit(self.old,8*self.h+v)

    def wire(self):
        if not self.N:
            return b''
        w = width(self.N+2*self.s)
        code = (-dst-1 if dst<0 else 1+2*self.s+dst for dst in self.steps)
        return bytes(self.unique)+pack(code,w)+pack(self.exits,w)+pack(self.B.fields(),w)+pack(self.C.fields(),w)

    def prepare(self,pos,q,action):
        if type(pos) is not int or not 0 <= pos < self.n or not bit(self.unique,pos):
            raise ValueError('edited symbol must occur at exactly one position')
        if type(q) is not int or not 0 <= q < self.s:
            raise ValueError('invalid source state')
        u = pos*self.s+q
        dst = -1
        if action is not None:
            if (not isinstance(action,tuple) or len(action)!=2 or type(action[0]) is not int
                    or not 0<=action[0]<self.s or type(action[1]) is not int or action[1] not in (-1,0,1)):
                raise ValueError('invalid replacement')
            r,d = action
            landing = pos+d
            if landing<0:
                dst = -2-r
            elif landing>=self.n:
                dst = -2-self.s-r
            else:
                dst = self.s*landing+r
        if dst == self.steps[u]:
            raise ValueError('replacement equals the baseline action')
        cycle = self.B.contains(u,dst)
        accepting = q in self.base.accepting
        if dst < 0:
            endpoint,positive = -dst-1,False
        elif cycle:
            endpoint,positive = 0,accepting or not self.C.contains(u,dst)
        else:
            endpoint,positive = self.exits[dst],self.hit(dst)
        return Plan(self,u,action,dst,cycle,endpoint,accepting or positive,positive)


@dataclass
class Plan:
    index: Index
    u: int
    action: object
    dst: int
    cycle: bool
    endpoint: int
    hit: bool
    positive: bool

    def outputs_at(self,v):
        """Updated named first exit code and zero-or-more-step hit at one raw vertex."""
        idx = self.index
        if type(v) is not int or not 0<=v<idx.N:
            raise ValueError('invalid raw vertex')
        end = self.endpoint if idx.B.contains(self.u,v) else idx.exits[v]
        hit = self.hit if idx.C.contains(self.u,v) else idx.hit(v)
        return end,hit

    def model(self):
        idx = self.index
        pos,q = divmod(self.u,idx.s)
        key = (idx.base.word[pos],q)
        rules = dict(idx.base.rules)
        if self.action is None:
            rules.pop(key)
        else:
            rules[key] = self.action
        return Segment(idx.base.word,idx.s,rules,idx.base.accepting)

    def patch(self):
        idx,u = self.index,self.u
        masks,rows = {},{}
        def change_mask(off,v):
            k = off+v//8
            masks[k] = masks.get(k,0) ^ (1 << (v%8))
        def change_row(row,mask):
            rows[row] = rows.get(row,0) ^ mask
        if bool(self.endpoint) != bool(idx.exits[u]):
            for v in idx.B.vertices(u):
                change_mask(0,v)
        if self.endpoint != idx.exits[u]:
            renamed = (self.endpoint ^ idx.exits[u]) << 2
            for row in idx.B.rows(u):
                change_row(row,renamed)
        if self.hit != idx.hit(u):
            for v in idx.C.vertices(u):
                change_mask(idx.h,v)
            for row in idx.C.rows(u):
                if idx.start(row) != u:
                    change_row(row,1)
        if self.positive != idx.hit(idx.steps[u]):
            i,q = divmod(u,idx.s)
            if i==0:
                change_row(q,1)
            if i==idx.n-1:
                change_row(idx.s+q,1)
        return Patch(idx,masks,rows)


@dataclass
class Patch:
    index: Index
    masks: dict
    rows: dict

    def export(self):
        idx = self.index
        result = bytearray(idx.old)
        for off,mask in self.masks.items():
            result[off] ^= mask
        for row,mask in self.rows.items():
            off = 2*idx.h+row*idx.b
            value = int.from_bytes(result[off:off+idx.b],'little') ^ mask
            result[off:off+idx.b] = value.to_bytes(idx.b,'little')
        return bytes(result)

    def sparse_wire(self):
        idx = self.index
        w = width(idx.N+2*idx.s)
        a = width(2*idx.h-1)
        r = width(2*idx.s-1)
        head = pack((len(self.masks),len(self.rows)),w)
        mask_records = (off.to_bytes(a,'little')+bytes([val]) for off,val in self.masks.items())
        row_records = (row.to_bytes(r,'little')+val.to_bytes(idx.b,'little') for row,val in self.rows.items())
        return head+b''.join(mask_records)+b''.join(row_records)
