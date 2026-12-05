"""R40 minimum positive congruence rules, with paid construction and validation."""
import argparse
from collections import Counter
from hashlib import sha256
from math import isqrt
from pathlib import Path

import r38
import r39

ROOT = Path(__file__).resolve().parent
B = r38.B
D_ORDER = (15,75,45,225)  # direct concatenation of the two prime-power tag bits
MODES = ('flat','group','paired')


def bits(value):
    return value.bit_length()


def mul(x,y,m):
    m.charge(2*B*B)
    assert 0<=x*y<1<<B
    return x*y


def mod(x,d,m):
    m.charge(3*B*B)
    return x%d


def reduce_once(x,d,m):
    assert 0<=x<2*d
    return m.sub(x,d) if m.branch(x>=d) else x


def add_mod(x,y,d,m):
    return reduce_once(m.add(x,y),d,m)


class Shared:
    """Finite square data from the public 3² and 5², plus four CRT coefficient pairs."""
    def __init__(self):
        m = r38.Meter()
        self.squares = {}
        self.units = {}
        for p in (3,5):
            hits = [False]*p
            for _ in hits:
                m.access(p,1)
            for d in (p,p*p):
                v,step = 0,1
                row = []
                for x in range(d):
                    m.access(d,bits(d-1))
                    row.append(v)
                    if d==p and x:
                        m.access(p,1)
                        hits[v] = True
                    if x+1<d:
                        v = add_mod(v,step,d,m)
                        step = add_mod(step,2,d,m)
                self.squares[d] = row
            self.units[p] = hits
        self.crt = []
        for d in (3,9):
            for e in (5,25):
                step = reduce_once(d,e,m)
                w, rem = 0,0
                while not m.branch(rem==1):
                    w = m.add(w,1)
                    rem = add_mod(rem,step,e,m)
                product = mul(d,e,m)
                m.access(4,8)
                m.access(4,5)
                self.crt.append((product,w))
        assert tuple(d for d,_ in self.crt)==D_ORDER
        self.setup = m.total
        self.stored = sum(p+sum(d*bits(d-1) for d in (p,p*p)) for p in (3,5))+4*(8+5)
        assert self.stored == 242

    def local(self,n,p,m):
        q = p*p
        residue = n%p  # tap already-paid r38.period remainder
        residue2 = mod(n,q,m)
        out = []
        cap = (p+1)//2
        field = bits(q-1)+1
        for x in range(p):
            m.access(p,bits(p-1))
            sq = self.squares[p][x]
            delta = reduce_once(m.sub(m.add(sq,p),residue),p,m)
            m.access(p,1)
            if m.branch(self.units[p][delta],1):
                m.access(cap,field)
                m.charge(bits(cap))  # append cursor
                out.append((x,0))
            elif m.branch(delta==0):
                for j in range(p):
                    # p, x and j are fixed public unrolled loop positions
                    y = x+j*p
                    m.access(q,bits(q-1))
                    if m.branch(self.squares[q][y]==residue2,bits(q-1)):
                        m.access(cap,field)
                        m.charge(bits(cap))
                        out.append((y,1))
        return out


def crt_rows(n,shared,m):
    left,right = (shared.local(n,p,m) for p in (3,5))
    rows = []
    for a,ta in left:
        m.access(2,5)
        for b,tb in right:
            m.access(3,6)
            tag = 2*ta+tb  # wire concatenation
            d,e = (9 if ta else 3),(25 if tb else 5)
            m.charge(2*B)  # two controlled choices of public local moduli
            m.access(4,5)
            _,inv = shared.crt[tag]
            a_mod_e = reduce_once(a,e,m)
            delta = reduce_once(m.sub(m.add(b,e),a_mod_e),e,m)
            z = mod(mul(delta,inv,m),e,m)
            x = m.add(a,mul(d,z,m))
            m.access(6,10)
            m.charge(3)  # next position in the six-slot CRT staging list
            rows.append((x,tag))
    return rows


def div_small(y,d,m,stats):
    """Exact restoring division. All denominators >=15 and all operands <=464."""
    q = 0
    for j in range(4,-1,-1):
        # Compare the shifted dividend, so a losing shifted divisor need not fit in B.
        success = m.branch((y >> j) >= d)
        m.charge(1)  # write the quotient bit
        if success:
            y = m.sub(y,d << j)
            q |= 1 << j
    stats['divisions'] += 1
    return q,y


def scale(q,k,m):
    out = 0
    for j in range(3):
        if m.branch((k>>j)&1,1):
            out = m.add(out,q<<j)
    return out


class Rules:
    def __init__(self,n,t,qr,shared,mode):
        self.mode = mode
        self.shared = shared
        self.stats = Counter()
        m = r38.Meter()
        m.charge(8)
        self.t = r38.period(n,m,t)
        self.c,square,odd = r38.square_start(n,m)
        common = m.total
        rows = crt_rows(n,shared,m)
        self.common_input = common
        self.derivation = m.total-common
        self.number = len(rows)
        self.rows = []
        self.counts = [0]*4
        self.groups = [[] for _ in range(4)]
        self.header = {'flat':11,'group':20,'paired':24}[mode]
        for a,tag in rows:
            m.access(6,10)
            m.access(4,8)
            d = shared.crt[tag][0]
            if mode!='paired':
                a = reduce_once(m.sub(m.add(a,d),self.c),d,m)
            if mode=='flat':
                m.access(self.number,10)
                self.rows.append((a,tag))
            else:
                m.access(4,3)
                self.counts[tag] = m.add(self.counts[tag],1,3)
                m.access(4,3)
                # Store transformed entries in the six-slot temporary, then repack.
                m.access(6,10)
                self.rows.append((a,tag))
        if mode=='flat':
            self.payload = 10*self.number
        else:
            self.payload = 0
            for tag,(d,_) in enumerate(shared.crt):
                m.access(4,8)
                k = self.counts[tag]
                if not m.branch(k!=0,3):
                    continue
                pair = mode=='paired'
                slots = k//2 if pair else k
                w = bits((d-1)//2-1) if pair else bits(d-1)
                self.payload += slots*w
                for a,g in self.rows:
                    m.access(6,10)
                    if not m.branch(g==tag,2):
                        continue
                    if pair:
                        if not m.branch(a!=0) or not m.branch(a<=d//2):
                            continue
                        a = m.sub(a,1)
                    m.access(slots,w)
                    m.charge(bits(slots))  # conditional group append cursor
                    self.groups[tag].append(a)
                assert len(self.groups[tag])==slots
            self.rows = []  # the temporary rows are released before validation
        self.stored = self.header+self.payload
        m.charge(self.header)
        self.encoding = m.total-common-self.derivation
        validate_start = m.total
        self.validate(n,qr,square,odd,m)
        self.validation = m.total-validate_start
        self.setup = m.total
        self.scratch = r38.REGISTER_BITS+max(28+60,t)
        self.peak = r38.M+shared.stored+self.stored+self.scratch

    def open(self,m):
        """Pay for header and each group descriptor; arrays are typed slot arrays as in R38."""
        m.charge(self.header)
        if self.mode=='flat':
            return []
        groups = []
        offset = self.header
        for tag,k in enumerate(self.counts):
            if not m.branch(k!=0,3):
                continue
            m.access(4,8)
            d = self.shared.crt[tag][0]
            paired = self.mode=='paired'
            slots = k//2 if paired else k
            w = bits(d//2-1) if paired else bits(d-1)
            # Compile each consecutively packed typed field's base once from actual counts.
            # Constant width multiplier via shift/add, followed by base-address advance.
            m.charge((w.bit_count()-1)*B)
            offset = m.add(offset,slots*w)
            groups.append((tag,d,k,slots,w))
        assert offset==self.stored
        return groups

    def decoded(self,m):
        desc = self.open(m)
        if self.mode=='flat':
            for a,tag in self.rows:
                m.access(self.number,10)
                m.access(4,8)
                yield a,self.shared.crt[tag][0]
            return
        for tag,d,k,slots,w in desc:
            if self.mode=='paired' and m.branch(k&1,1):
                yield 0,d
            for pos in self.groups[tag]:
                m.access(slots,w)
                if self.mode=='paired':
                    a = m.add(pos,1)
                    yield a,d
                    yield m.sub(d,a),d
                else:
                    yield pos,d

    def validate(self,n,qr,square,odd,m):
        # Nonzero-square status modulo 3 and 5 also gives the theorem's sharp cardinality.
        local_counts=[]
        for p in (3,5):
            m.access(p,1)
            local_counts.append(m.add((p-1)//2,self.shared.units[p][n%p]))
        target=mul(*local_counts,m)
        seen=[False]*self.t
        for _ in seen:
            m.access(self.t,1)
        nr=0
        for a,d in self.decoded(m):
            nr=m.add(nr,1)
            if not (m.branch(d>0) and m.branch(a<d) and m.branch(mod(self.t,d,m)==0)):
                raise ValueError('invalid encoded rule')
            x=a
            while m.branch(x<self.t):
                m.access(self.t,1)
                if m.branch(seen[x],1):
                    raise ValueError('overlap')
                m.access(self.t,1)
                seen[x]=True
                x=m.add(x,d)
        if not m.branch(nr==target):
            raise ValueError('nonminimum size')
        absolute = self.mode=='paired'
        v = m.sub(r38.M,n) if absolute else m.sub(square,n)
        step = 1 if absolute else odd
        for x in range(self.t):
            m.access(self.t,1)
            m.access(r38.M,1)
            if not m.branch(seen[x]==qr[v],1):
                raise ValueError('wrong union')
            if x+1<self.t:
                v=r38.advance(v,step,m)
                step=r38.advance(step,2,m)

    divide = staticmethod(div_small)

    def start_stream(self,m):
        self.desc = self.open(m)

    def query(self,start,length,m):
        paired = self.mode=='paired'
        if paired:
            start=m.add(start,self.c)
        end=m.add(start,length)
        result=0
        if self.mode=='flat':
            for a,tag in self.rows:
                m.access(self.number,10)
                m.access(4,8)
                d = self.shared.crt[tag][0]
                self.stats['rule_reads']+=1
                q1,r1=self.divide(start,d,m,self.stats)
                q2,r2=self.divide(end,d,m,self.stats)
                g=bits(d-1)
                m.charge(2*g)
                # Arrange count arithmetic nonnegatively even for an empty half-open window.
                value=m.add(m.sub(q2,q1),int(a<r2))
                result=m.add(result,m.sub(value,int(a<r1)))
            return result
        for tag,d,k,slots,w in self.desc:
            q1,r1=self.divide(start,d,m,self.stats)
            q2,r2=self.divide(end,d,m,self.stats)
            value=scale(m.sub(q2,q1),k,m)
            high=low=0
            g=bits(d-1)
            if paired:
                if m.branch(k&1,1):
                    m.charge(2*g)
                    high,low=int(r2>0),int(r1>0)
                v1,v2=m.sub(d,r1),m.sub(d,r2)
            for pos in self.groups[tag]:
                m.access(slots,w)
                self.stats['rule_reads']+=1
                if paired:
                    a=m.add(pos,1)
                    # v_i can equal d; the public domain width bits(d) fits here.
                    m.charge(2*g+2*bits(d))
                    up=int(a<r2)+int(a>v2)
                    down=int(a<r1)+int(a>v1)
                    m.charge(2)  # add each pair of comparison bits
                else:
                    m.charge(2*g)
                    up,down=int(pos<r2),int(pos<r1)
                high=m.add(high,up,3)
                low=m.add(low,down,3)
            result=m.add(result,m.sub(m.add(value,high),low))
        return result
