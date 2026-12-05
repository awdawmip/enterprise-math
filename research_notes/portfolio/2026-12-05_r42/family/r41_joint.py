"""A shared cut graph for all values of one transition occurring twice."""
from dataclasses import dataclass
from itertools import chain
from types import MappingProxyType
from r37_certificate import Segment, entry_width, verify


def width(top):
    return max(1,(top.bit_length()+7)//8)


def bit(data,i):
    return bool(data[i//8] & (1 << (i%8)))


def mark(data,i):
    data[i//8] |= 1 << (i%8)


def pack(values,w):
    return b''.join(v.to_bytes(w,'little') for v in values)


class Kernel:
    def __init__(self,model,old_packet,symbol,q):
        self.base = Segment(model.word,model.states,MappingProxyType(dict(model.rules)),frozenset(model.accepting))
        checked = verify(self.base,old_packet)
        if not isinstance(symbol,str) or len(symbol)!=1 or type(q) is not int or not 0<=q<model.states:
            raise ValueError('invalid edited table key')
        positions = [i for i,c in enumerate(model.word) if c==symbol]
        if len(positions)!=2:
            raise ValueError('edited symbol must occur exactly twice')
        self.symbol,self.q,self.s = symbol,q,model.states
        self.N = self.s*len(model.word)
        self.h,self.b = (self.N+7)//8,entry_width(self.s)
        self.pivots = tuple(i*self.s+q for i in positions)
        self.cycle = 2*self.s+1
        self.first_token = self.cycle+1
        self.tag = [-1]*self.N
        self.prefix = bytearray(self.h)
        for j,v in enumerate(self.pivots):
            self.tag[v] = self.first_token+j
        self._classify(checked.steps)
        self.clean,self.dirty = [[],[]],[[],[]]
        self.exit_rows,self.positive_rows = [[],[]],[[],[]]
        for v,t in enumerate(self.tag):
            if t >= self.first_token:
                (self.dirty if bit(self.prefix,v) else self.clean)[t-self.first_token].append(v)
        for row in range(2*self.s):
            side,r = divmod(row,self.s)
            v = side*(self.N-self.s)+r
            owner = self.tag[v]-self.first_token
            if owner >= 0:
                self.exit_rows[owner].append(row)
            # Positive acceptance at an edited entrance is recomputed from its actual new edge.
            dst = checked.steps[v]
            if v not in self.pivots and dst>=0 and self.tag[dst]>=self.first_token and not bit(self.prefix,dst):
                self.positive_rows[self.tag[dst]-self.first_token].append(row)
        self.old = old_packet
        self.initial = self.plan(self.base.rules.get((symbol,q)))
        for j,v in enumerate(self.pivots):
            if self.initial.ends[j]!=checked.exits[v] or self.initial.hits[j]!=bool(checked.hits[v]):
                raise ValueError('cut descriptors disagree with verified baseline')

    def _classify(self,steps):
        position = [-1]*self.N
        for start in range(self.N):
            if self.tag[start]>=0:
                continue
            v,path = start,[]
            while v>=0 and self.tag[v]<0 and position[v]<0:
                position[v] = len(path)
                path.append(v)
                v = steps[v]
            if v<0:
                t,hit = -v-1,False
            elif self.tag[v]>=0:
                t,hit = self.tag[v],bit(self.prefix,v)
            else:
                split = position[v]
                cycle_vertices = path[split:]
                t = self.cycle
                hit = any(x%self.s in self.base.accepting for x in cycle_vertices)
                for x in cycle_vertices:
                    self.tag[x] = t
                    if hit:
                        mark(self.prefix,x)
                del path[split:]
            for x in reversed(path):
                hit = hit or x%self.s in self.base.accepting
                self.tag[x] = t
                if hit:
                    mark(self.prefix,x)

    def _after_move(self,v,action):
        if action is None:
            return 0,False
        r,d = action
        land = v//self.s+d
        if land<0:
            return 1+r,False
        if land>=len(self.base.word):
            return 1+self.s+r,False
        dst = land*self.s+r
        return self.tag[dst],bit(self.prefix,dst)

    def plan(self,action):
        if action is not None and (not isinstance(action,tuple) or len(action)!=2 or type(action[0]) is not int
                or not 0<=action[0]<self.s or type(action[1]) is not int or action[1] not in (-1,0,1)):
            raise ValueError('invalid table action')
        seg = tuple(self._after_move(v,action) for v in self.pivots)
        own = self.q in self.base.accepting
        hits,ends = [],[]
        for origin in (0,1):
            j = origin
            seen = 0
            hit,end = False,0
            while not seen & (1<<j):
                seen |= 1<<j
                token,prefix = seg[j]
                hit |= own or prefix
                if token<self.first_token:
                    end = token if 1<=token<=2*self.s else 0
                    break
                j = token-self.first_token
            hits.append(hit)
            ends.append(end)
        positive = [pre or (t>=self.first_token and hits[t-self.first_token]) for t,pre in seg]
        return Plan(self,action,seg,tuple(ends),tuple(hits),tuple(positive))

    def wire(self):
        w = width(max(self.N,2*self.s+3))
        buckets = [bucket for j in (0,1) for bucket in (self.clean[j],self.dirty[j],self.exit_rows[j],self.positive_rows[j])]
        return bytes(self.prefix)+pack(chain(self.pivots,self.tag,map(len,buckets),chain.from_iterable(buckets)),w)


@dataclass(frozen=True)
class Plan:
    kernel: Kernel
    action: object
    segments: tuple
    ends: tuple
    hits: tuple
    positive: tuple

    def raw(self,v):
        k = self.kernel
        if type(v) is not int or not 0<=v<k.N:
            raise ValueError('invalid raw vertex')
        t = k.tag[v]
        h = bit(k.prefix,v)
        if t>=k.first_token:
            j = t-k.first_token
            return self.ends[j],h or self.hits[j]
        return (t if 1<=t<=2*k.s else 0),h

    def patch_from(self,previous):
        k = self.kernel
        if previous.kernel is not k:
            raise ValueError('plans must use the same cut index')
        masks,rows = {},{}
        def flip_mask(off,v):
            addr = off+v//8
            masks[addr] = masks.get(addr,0) ^ (1 << (v%8))
        def flip_row(r,bits):
            rows[r] = rows.get(r,0)^bits
        for j,u in enumerate(k.pivots):
            old,new = previous.ends[j],self.ends[j]
            if bool(old)!=bool(new):
                for v in chain(k.clean[j],k.dirty[j]):
                    flip_mask(0,v)
            if old!=new:
                change = (old^new)<<2
                for row in k.exit_rows[j]:
                    flip_row(row,change)
            if self.hits[j]!=previous.hits[j]:
                for v in k.clean[j]:
                    flip_mask(k.h,v)
                for row in k.positive_rows[j]:
                    flip_row(row,1)
            if self.positive[j]!=previous.positive[j]:
                if u<k.s:
                    flip_row(k.q,1)
                if u>=k.N-k.s:
                    flip_row(k.s+k.q,1)
        return Delta(k,masks,rows)


@dataclass
class Delta:
    kernel: Kernel
    masks: dict
    rows: dict

    def export(self,baseline):
        k = self.kernel
        if type(baseline) is not bytes or len(baseline)!=2*k.h+2*k.s*k.b:
            raise ValueError('invalid base packet length')
        out = bytearray(baseline)
        for off,m in self.masks.items():
            out[off] ^= m
        for r,m in self.rows.items():
            off = 2*k.h+r*k.b
            val = int.from_bytes(out[off:off+k.b],'little') ^ m
            out[off:off+k.b] = val.to_bytes(k.b,'little')
        return bytes(out)

    def wire(self):
        k = self.kernel
        w = width(max(k.N,2*k.s+3))
        a,r = width(2*k.h-1),width(2*k.s-1)
        masks = (off.to_bytes(a,'little') + bytes([m]) for off,m in self.masks.items())
        rows = (row.to_bytes(r,'little') + m.to_bytes(k.b,'little') for row,m in self.rows.items())
        return pack((len(self.masks),len(self.rows)),w)+b''.join(masks)+b''.join(rows)
