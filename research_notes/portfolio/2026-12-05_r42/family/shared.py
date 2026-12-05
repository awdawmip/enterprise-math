"""Global first-hit indices for every postselected two-occurrence transition key."""
from collections import deque
from dataclasses import dataclass
from itertools import chain, groupby
from operator import itemgetter

from r37_certificate import entry_width,verify
from r41_joint import Delta,bit,mark,pack,width


def action_code(a):
    return 0 if a is None else 2+3*a[0]+a[1]


def decode(code):
    if not code:
        return None
    r,d=divmod(code-1,3)
    return r,d-1


class Directory:
    """Three fixed 7-bit digits, occupancy masks and ranks on Unicode scalar/codepoint values."""
    def __init__(self,word):
        entries=[(ord(c),i) for i,c in enumerate(word)]
        for shift in (0,7,14):
            buckets=[[] for _ in range(128)]
            for code,i in entries:
                buckets[code>>shift&127].append((code,i))
            entries=list(chain.from_iterable(buckets))
        self.root=0
        self.mids,self.lows,self.pairs=[],[],[]
        last1=last2=-1
        for code,group in groupby(entries,key=itemgetter(0)):
            positions=[i for _,i in group]
            if len(positions)!=2:
                continue
            high,mid,low=code>>14,(code>>7)&127,code&127
            if high!=last1:
                self.root |= 1<<high
                self.mids.append([0,len(self.lows)])
                last1=high
            if code>>7!=last2:
                self.mids[-1][0] |= 1<<mid
                self.lows.append([0,len(self.pairs)])
                last2=code>>7
            self.lows[-1][0] |= 1<<low
            self.pairs.append(tuple(positions))

    @staticmethod
    def rank(mask,digit):
        b=1<<digit
        if not mask & b:
            raise ValueError('symbol must occur exactly twice')
        return (mask & (b-1)).bit_count()

    def lookup(self,symbol):
        if not isinstance(symbol,str) or len(symbol)!=1:
            raise ValueError('one Unicode codepoint is required')
        c=ord(symbol)
        mask,offset=self.mids[self.rank(self.root,c>>14)]
        mask,offset=self.lows[offset+self.rank(mask,(c>>7)&127)]
        slot=offset+self.rank(mask,c&127)
        return slot,self.pairs[slot]

    def wire(self,w):
        data=bytearray(pack((len(self.mids),len(self.lows),len(self.pairs)),w)+self.root.to_bytes(16,'little'))
        for mask,off in chain(self.mids,self.lows):
            data.extend(mask.to_bytes(16,'little')+off.to_bytes(w,'little'))
        data.extend(pack(chain.from_iterable(self.pairs),w))
        return bytes(data)


def nonempty(*pieces):
    return tuple((l,r) for l,r in pieces if l<r)


class Atlas:
    """Tree preorder grouped by cyclically ordered roots; every two-target class uses <=2 ranges."""
    def __init__(self,steps,row_nodes,cycle_code,keep_fates):
        n=len(steps)
        indegree=[0]*n
        for dst in steps:
            if dst>=0:
                indegree[dst]+=1
        queue=deque(i for i,d in enumerate(indegree) if not d)
        while queue:
            v=queue.popleft(); dst=steps[v]
            if dst>=0:
                indegree[dst]-=1
                if not indegree[dst]:
                    queue.append(dst)
        children=[[] for _ in steps]
        for v,dst in enumerate(steps):
            if dst>=0 and not indegree[v]:
                children[dst].append(v)
        self.tin,self.tout,self.clo,self.chi=([0]*n for _ in range(4))
        self.order=[]
        self.fate=[0]*n if keep_fates else []
        def tree(root,fate):
            stack=[root]
            while stack:
                v=stack.pop()
                if v<0:
                    self.tout[~v]=len(self.order)
                    continue
                self.tin[v]=len(self.order)
                self.order.append(v)
                if keep_fates:
                    self.fate[v]=fate
                stack.append(~v)
                stack.extend(children[v])
        for v,dst in enumerate(steps):
            if dst<0:
                tree(v,-dst-1)
        used=bytearray(n)
        for v in range(n):
            if not indegree[v] or used[v]:
                continue
            ring=[]
            u=v
            while not used[u]:
                used[u]=1
                ring.append(u)
                u=steps[u]
            lo=len(self.order)
            for u in ring:
                tree(u,cycle_code)
            hi=len(self.order)
            for u in ring:
                self.clo[u],self.chi[u]=lo,hi
        assert len(self.order)==n
        rows=[[] for _ in steps]
        for r,v in enumerate(row_nodes):
            if v>=0:
                rows[self.tin[v]].append(r)
        self.offsets,self.row_ids=[0],[]
        for bucket in rows:
            self.row_ids.extend(bucket)
            self.offsets.append(len(self.row_ids))

    def basin(self,u):
        return (self.clo[u],self.chi[u]) if self.chi[u] else (self.tin[u],self.tout[u])

    def split(self,u,v):
        if u==v:
            raise ValueError('different targets required')
        a,b=self.basin(u),self.basin(v)
        if a==b:
            # Distinct vertices with equal reverse basins are on the very same directed cycle.
            lo,hi=a
            def arc(start,end):
                return ((start,end),) if start<end else nonempty((lo,end),(start,hi))
            return arc(self.tout[v],self.tout[u]),arc(self.tout[u],self.tout[v])
        def minus(outer,inner):
            if outer[0]<=inner[0] and inner[1]<=outer[1]:
                return nonempty((outer[0],inner[0]),(inner[1],outer[1]))
            return (outer,)
        return minus(a,b),minus(b,a)

    def cells(self,intervals):
        for l,r in intervals:
            for i in range(l,r):
                yield self.order[i]

    def rows(self,intervals):
        for l,r in intervals:
            for i in range(self.offsets[l],self.offsets[r]):
                yield self.row_ids[i]

    def wire(self,w):
        return pack(chain(self.tin,self.tout,self.clo,self.chi,self.order,self.offsets,self.row_ids,self.fate),w)


def owner(rank,classes):
    for j,pieces in enumerate(classes):
        if any(lo<=rank<hi for lo,hi in pieces):
            return j
    return None


class Global:
    def __init__(self,m,old):
        checked=verify(m,old)
        self.n,self.s=len(m.word),m.states
        self.N=self.n*self.s
        self.h,self.b=(self.N+7)//8,entry_width(self.s)
        self.cycle,self.first=2*self.s+1,2*self.s+2
        self.old=old
        self.directory=Directory(m.word)
        self.original=[]
        for i,_ in self.directory.pairs:
            self.original.extend(action_code(m.rules.get((m.word[i],q))) for q in range(self.s))
        self.F=bytearray((self.s+7)//8)
        for q in m.accepting:
            mark(self.F,q)
        starts=[self.start(row) for row in range(2*self.s)] if self.n else []
        steps=checked.steps
        self.all=Atlas(steps,starts,self.cycle,True)
        stopped=[-1 if bit(self.F,v%self.s) else dst for v,dst in enumerate(steps)]
        self.clean=Atlas(stopped,[steps[v] for v in starts],self.cycle,False)

    def start(self,row):
        side,q=divmod(row,self.s)
        return side*(self.N-self.s)+q

    def select(self,symbol,q):
        if type(q) is not int or not 0<=q<self.s:
            raise ValueError('invalid state')
        rank,positions=self.directory.lookup(symbol)
        return Query(self,tuple(pos*self.s+q for pos in positions),q,decode(self.original[rank*self.s+q]))

    def wire(self):
        w=width(max(self.N,2*self.s+3))
        return (self.directory.wire(w)+bytes(self.F)+pack(self.original,width(3*self.s))+
                self.all.wire(w)+self.clean.wire(w))


class Query:
    def __init__(self,g,pivots,q,original):
        self.g,self.pivots,self.q=g,pivots,q
        self.zones=g.all.split(*pivots)
        self.clear=g.clean.split(*pivots)
        self.initial=self.plan(original)

    def cut(self,v):
        g=self.g
        if type(v) is not int or not 0<=v<g.N:
            raise ValueError('invalid raw vertex')
        j=owner(g.all.tin[v],self.zones)
        if j is None:
            return g.all.fate[v],bit(g.old,8*g.h+v)
        return g.first+j,owner(g.clean.tin[v],self.clear)!=j

    def plan(self,action):
        if action is not None and (not isinstance(action,tuple) or len(action)!=2 or type(action[0]) is not int
                or not 0<=action[0]<self.g.s or type(action[1]) is not int or action[1] not in (-1,0,1)):
            raise ValueError('invalid table action')
        g=self.g
        seg=[]
        for v in self.pivots:
            if action is None:
                seg.append((0,False));continue
            r,d=action
            land=v//g.s+d
            if land<0 or land>=g.n:
                seg.append((1+int(land>=g.n)*g.s+r,False))
            else:
                seg.append(self.cut(land*g.s+r))
        ends,hits=[],[]
        for i in (0,1):
            seen=0; j=i; end=0; hit=False
            while not seen&(1<<j):
                seen|=1<<j
                t,b=seg[j]
                hit |= bit(g.F,self.q) or b
                if t<g.first:
                    end=t if 1<=t<=2*g.s else 0
                    break
                j=t-g.first
            ends.append(end);hits.append(hit)
        pos=tuple(b or (t>=g.first and hits[t-g.first]) for t,b in seg)
        return Plan(self,action,tuple(seg),tuple(ends),tuple(hits),pos)


@dataclass(frozen=True)
class Plan:
    query: Query
    action: object
    segments: tuple
    ends: tuple
    hits: tuple
    positive: tuple

    def raw(self,v):
        g=self.query.g
        t,b=self.query.cut(v)
        if t>=g.first:
            j=t-g.first
            return self.ends[j],b or self.hits[j]
        return (t if 1<=t<=2*g.s else 0),b

    def packet_signature(self):
        """Complete invariant for equality of native packet bytes at this fixed key."""
        k=self.query;g=k.g
        fields=[]
        for j,v in enumerate(k.pivots):
            exposed=any(g.all.offsets[hi]!=g.all.offsets[lo] for lo,hi in k.zones[j])
            fields.append(self.ends[j] if exposed else int(bool(self.ends[j])))
            fields.append(int(self.hits[j]))
            if v<g.s or v>=g.N-g.s:
                fields.append(int(self.positive[j]))
        return tuple(fields)

    def patch_from(self,prev):
        k=self.query;g=k.g
        if prev.query is not k:
            raise ValueError('plans need the same selected baseline key')
        masks,rows={},{}
        def flip_mask(off,v):
            i=off+v//8
            masks[i]=masks.get(i,0)^(1<<(v%8))
        def flip_row(row,x):
            rows[row]=rows.get(row,0)^x
        for j,v in enumerate(k.pivots):
            old,new=prev.ends[j],self.ends[j]
            if bool(old)!=bool(new):
                for x in g.all.cells(k.zones[j]):
                    flip_mask(0,x)
            if old!=new:
                for row in g.all.rows(k.zones[j]):
                    flip_row(row,(old^new)<<2)
            if prev.hits[j]!=self.hits[j]:
                for x in g.clean.cells(k.clear[j]):
                    flip_mask(g.h,x)
                for row in g.clean.rows(k.clear[j]):
                    if g.start(row) not in k.pivots:
                        flip_row(row,1)
            if prev.positive[j]!=self.positive[j]:
                if v<g.s:
                    flip_row(k.q,1)
                if v>=g.N-g.s:
                    flip_row(g.s+k.q,1)
        return Delta(g,masks,rows)
