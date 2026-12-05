"""Exact accepting-set interrogation for one hidden, twice-occurring transition key."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product
from types import MappingProxyType

from r37_certificate import Segment,entry_width


def states_of(mask):
    return frozenset(i for i in range(mask.bit_length()) if mask>>i&1)


class Experiment:
    def __init__(self,word,states,rules,symbol,q):
        rule_copy=dict(rules)
        rule_copy.pop((symbol,q),None)
        m=Segment(word,states,MappingProxyType(rule_copy),frozenset())
        m.check()
        if type(q) is not int or not 0<=q<states or not isinstance(symbol,str) or len(symbol)!=1:
            raise ValueError('invalid key')
        pos=[i for i,c in enumerate(word) if c==symbol]
        if len(pos)!=2:
            raise ValueError('key must occur twice')
        self.word,self.s,self.rules,self.symbol,self.q=word,states,m.rules,symbol,q
        self.pivots=tuple(i*states+q for i in pos)
        self.N=len(word)*states
        self.first=2*states+2
        self.h=(self.N+7)//8
        self.b=entry_width(states)
        self.tags=[-1]*self.N
        self.colors=[0]*self.N
        for j,v in enumerate(self.pivots):
            self.tags[v]=self.first+j
        self._trace(m.edges())
        self.witness=[None,None]
        self.physical=[None,None]
        for row in range(2*states):
            side,r=divmod(row,states)
            v=side*(self.N-states)+r
            if self.tags[v]>=self.first:
                self.witness[self.tags[v]-self.first]=row
            if v in self.pivots:
                self.physical[self.pivots.index(v)]=row
        self.actions=[None]+list(product(range(states),(-1,0,1)))
        self.profiles=[self._profile(action) for action in self.actions]
        self.classes=[]
        self.class_of=[]
        names={}
        for i,v in enumerate(self.profiles):
            if v not in names:
                names[v]=len(self.classes)
                self.classes.append([])
            c=names[v]
            self.class_of.append(c)
            self.classes[c].append(i)

    def _trace(self,steps):
        where=[-1]*self.N
        for start in range(self.N):
            if self.tags[start]>=0:
                continue
            path=[];v=start
            while v>=0 and self.tags[v]<0 and where[v]<0:
                where[v]=len(path);path.append(v);v=steps[v]
            if v<0:
                tag,mask=-v-1,0
            elif self.tags[v]>=0:
                tag,mask=self.tags[v],self.colors[v]
            else:
                cycle=path[where[v]:]
                tag,mask=self.first-1,0
                for x in cycle:
                    mask|=1<<(x%self.s)
                for x in cycle:
                    self.tags[x],self.colors[x]=tag,mask
                del path[where[v]:]
            for x in reversed(path):
                mask|=1<<(x%self.s)
                self.tags[x],self.colors[x]=tag,mask

    def _segment(self,v,action):
        if action is None:
            return 0,0
        r,d=action;pos=v//self.s+d
        if not 0<=pos<len(self.word):
            return 1+int(pos>=len(self.word))*self.s+r,0
        x=pos*self.s+r
        return self.tags[x],self.colors[x]

    def _profile(self,action):
        seg=[self._segment(v,action) for v in self.pivots]
        end,hit=[],[]
        for j in (0,1):
            seen=0;mask=0;e=0
            while not seen&(1<<j):
                seen|=1<<j
                t,b=seg[j];mask|=(1<<self.q)|b
                if t<self.first:
                    e=t if 1<=t<=2*self.s else 0
                    break
                j=t-self.first
            end.append(e);hit.append(mask)
        result=[]
        for j,(t,b) in enumerate(seg):
            e=end[j] if self.witness[j] is not None else int(bool(end[j]))
            strict=None
            if self.physical[j] is not None:
                strict=b|(hit[t-self.first] if t>=self.first else 0)
            result.append((e,hit[j],strict))
        return tuple(result)

    def signature(self,action_id,Fmask):
        return tuple((e,int(bool(h&Fmask)),None if p is None else int(bool(p&Fmask))) for e,h,p in self.profiles[action_id])

    def read(self,packet):
        if type(packet) is not bytes or len(packet)!=2*self.h+2*self.s*self.b:
            raise ValueError('unrecognized packet length')
        def row(i):
            x=2*self.h+i*self.b
            return int.from_bytes(packet[x:x+self.b],'little')
        value=[]
        for j,v in enumerate(self.pivots):
            r=self.witness[j];p=self.physical[j]
            e=row(r)//4 if r is not None else int(bool(packet[v//8] & (1<<(v%8))))
            h=int(bool(packet[self.h+v//8] & (1<<(v%8))))
            value.append((e,h,row(p)&1 if p is not None else None))
        return tuple(value)

    def model(self,action_id,Fmask):
        table=dict(self.rules)
        action=self.actions[action_id]
        if action is not None:
            table[self.symbol,self.q]=action
        return Segment(self.word,self.s,table,states_of(Fmask))


class Design:
    """Minimum fixed panel and minimum worst-case adaptive decision depth on universal classes."""
    def __init__(self,experiment):
        self.m=len(experiment.classes)
        self.pairs=list(combinations(range(self.m),2))
        self.universe=(1<<len(self.pairs))-1
        self.covers=[];self.blocks=[]
        for f in range(1<<experiment.s):
            observed=[experiment.signature(group[0],f) for group in experiment.classes]
            groups=defaultdict(int)
            for i,v in enumerate(observed):groups[v]|=1<<i
            self.blocks.append(tuple(groups.values()))
            self.covers.append(sum(1<<k for k,(i,j) in enumerate(self.pairs) if observed[i]!=observed[j]))

    def fixed(self):
        @lru_cache(None)
        def best(missing):
            if not missing:return ()
            witness=missing & -missing
            return min(((f,)+best(missing & ~cover) for f,cover in enumerate(self.covers) if cover&witness),key=lambda p:(len(p),p))
        return tuple(sorted(best(self.universe)))

    def adaptive(self):
        @lru_cache(None)
        def best(alive):
            if alive.bit_count()<=1:return 0,None
            winner=None
            for f,blocks in enumerate(self.blocks):
                parts=[x&alive for x in blocks if x&alive]
                if len(parts)<2:continue
                value=1+max(best(x)[0] for x in parts)
                if winner is None or (value,f)<winner:winner=(value,f)
            return winner
        root=(1<<self.m)-1
        def tree(alive):
            depth,f=best(alive)
            if not depth:return {'class':alive.bit_length()-1}
            return {'F':f,'branches':{str(x&alive):tree(x&alive) for x in self.blocks[f] if x&alive}}
        return best(root)[0],tree(root)

    def failure(self,panel):
        missing=self.universe
        for f in panel:missing&=~self.covers[f]
        if not missing:return None
        return self.pairs[(missing & -missing).bit_length()-1]
