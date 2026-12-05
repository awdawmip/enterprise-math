"""Meter labelled complete endpoint ranks against the three published QR experiments."""
import argparse
import csv
import gzip
import importlib.util
import os
from collections import Counter
from hashlib import sha256
from math import isqrt
from pathlib import Path

HERE=Path(__file__).resolve().parent
paths=[HERE.parents[1]/v/'factor' for v in ('2026-12-05_r43','portfolio-r43')]
if os.environ.get('R43_FACTOR_DIR'):
    paths.insert(0,Path(os.environ['R43_FACTOR_DIR']))
BASE=next((p for p in paths if (p/'experiment.py').is_file()),None)
if BASE is None:
    raise SystemExit('Set R43_FACTOR_DIR to the published R43 factor directory.')
for path,digest in [('experiment.py','aaa656503cdf9f2d19485f2a543148fdb62124335f2578da9bf11dad97fb50f9'),
                    ('costs.csv.gz','6effade2a63c84f39a4a91e6b5606c0b04134026e18b1bde20a1457796ac43d4')]:
    if sha256((BASE/path).read_bytes()).hexdigest()!=digest:
        raise SystemExit('R43 published dependency differs: '+path)
spec=importlib.util.spec_from_file_location('r43_factor',BASE/'experiment.py')
r43=importlib.util.module_from_spec(spec)
spec.loader.exec_module(r43)
r42,r41,r40,r39,r38=r43.r42,r43.r41,r43.r40,r43.r39,r43.r38
NS=tuple(n for n,t in r39.PUBLIC)
POLICIES=('online','known-direct','known-ordinal','known-sorted','domain')
LIMIT=450


class Sweep:
    """Tabulate meter traces of a streaming algorithm. Each logical replay pays the full trace."""
    def __init__(self,n,x,limit,qr):
        m=r38.Meter()
        m.charge(2*9**2)  # public x*x
        if x:
            pos=m.sub(x*x,n)  # x=ceil sqrt(n)
        else:
            pos=m.sub(225,n)  # public n < 225
        step=m.add(m.add(x,x),1)
        self.start=m.total
        self.count=[0]
        self.cost=[0]
        for t in range(limit):
            before=m.total
            m.access(225,1)
            self.count.append(m.add(self.count[-1],int(qr[pos])))
            pos=r38.advance(pos,step,m)
            step=r38.advance(step,2,m)
            self.cost.append(self.cost[-1]+m.total-before)

    def advance(self,a,b,m):
        # Input is the register state at a; arithmetic and lookup from a to b are charged.
        assert 0<=a<=b<len(self.count)
        m.charge(self.cost[b]-self.cost[a])
        return self.count[b]


def add_scale(q,k,width,m):
    val=0
    for j in range(width):
        if m.branch((k>>j)&1,1):
            val=m.add(val,q<<j)
    return val


class Producer:
    def __init__(self,kind,indices,scans,absolute,period_weights,m):
        self.kind=kind
        self.indices=indices
        self.scans=scans
        self.abs=absolute
        self.weights=period_weights
        self.scratch=0
        self.extra=0
        self.physical=Counter()
        self.cursors=[0]*4
        if kind=='sweep':
            for sw in absolute:
                m.charge(sw.start)
        self.backend=None
        if kind=='full-key':
            self.backend=r41.Cache('online',m)
            self.extra=self.backend.space
        elif kind=='low225':
            self.backend=r42.Adapter('low225','domain',True,False,indices,m)
            self.extra=self.backend.directory.bits+self.backend.coeff_bits
        elif kind=='radix15':
            self.backend=r43.Radix('digits','domain','scaled',False,indices,m)
            self.extra=self.backend.sec.bits+16
        if self.backend:
            self.scratch=r41.ENGINE
        self.shifted=[]
        self.origins=[]
        for i,idx in enumerate(indices):
            shifted=(kind=='sweep' or (idx.mode=='paired' if isinstance(idx,r40.Rules) else idx.folded))
            self.shifted.append(shifted)
            if kind!='sweep':
                if isinstance(idx,(r39.Occurrences,r40.Rules)):
                    idx.start_stream(m)
                else:
                    m.charge(idx.header)
            if shifted:
                origin=self.one(i,idx.c,m)
                m.charge(4)
            else:
                origin=0
            self.origins.append(origin)
        self.origin_bits=4*sum(self.shifted)

    def divide(self,y,d,m):
        if self.backend is None:
            return r40.div_small(y,d,m,self.physical)
        return self.backend.lookup(y,d,m)

    def one(self,i,y,m):
        idx=self.indices[i]
        if self.kind=='sweep':
            # Independent absolute-coordinate generator; reset on backward demand.
            if m.branch(y<self.cursors[i]):
                self.cursors[i]=0
                m.charge(self.abs[i].start)
            ret=self.abs[i].advance(self.cursors[i],y,m)
            self.cursors[i]=y
            return ret
        overflow=False
        if self.shifted[i] and self.kind in ('low225','radix15'):
            if m.branch(y>=450):
                y=m.sub(y,225)
                overflow=True
        if not isinstance(idx,r40.Rules):
            if self.backend is None:
                value=r38.Index.whole(idx,y,464 if self.shifted[i] else 449,m)
            else:
                q,r=self.divide(y,idx.t,m)
                value=m.add(add_scale(q,idx.k,idx.wk,m),idx.remainder(r,m))
        elif idx.mode=='flat':
            value=0
            for pos,tag in idx.rows:
                m.access(idx.number,10)
                m.access(4,8)
                d=idx.shared.crt[tag][0]
                q,r=self.divide(y,d,m)
                m.charge((d-1).bit_length())
                value=m.add(value,m.add(q,int(pos<r)))
        else:
            value=0
            for tag,d,k,slots,width in idx.desc:
                q,r=self.divide(y,d,m)
                whole=r40.scale(q,k,m)
                rem=0
                if idx.mode=='paired':
                    if m.branch(k&1,1):
                        m.charge((d-1).bit_length())
                        rem=int(r>0)
                    comp=m.sub(d,r)
                for pos in idx.groups[tag]:
                    m.access(slots,width)
                    if idx.mode=='paired':
                        a=m.add(pos,1)
                        m.charge((d-1).bit_length()+d.bit_length()+1)
                        inc=int(a<r)+int(a>comp)
                    else:
                        m.charge((d-1).bit_length())
                        inc=int(pos<r)
                    rem=m.add(rem,inc,3)
                value=m.add(value,m.add(whole,rem))
        if overflow:
            m.access(4,8)
            value=m.add(value,self.weights[i])
        return value

    def rank(self,i,t,m):
        if not self.shifted[i]:
            return self.one(i,t,m)
        idx=self.indices[i]
        y=m.add(t,idx.c)
        value=self.one(i,y,m)
        m.charge(4)
        return m.sub(value,self.origins[i])


class PublicIndex:
    def __init__(self,n,t):
        m=r38.Meter()
        m.charge(8)
        self.t=r38.period(n,m,t)
        self.c,_,_=r38.square_start(n,m)
        m.charge(12)
        self.stored=12  # T and c
        self.scratch=r38.REGISTER_BITS
        self.setup=m.total


class Directory:
    def __init__(self,policy,packing,indices,kind,qr,scans,absolute,pairs,m):
        self.policy=policy
        self.packing=packing
        self.scans=scans
        self.width=[]
        self.sums=[]
        self.values={}
        self.compact=[]
        self.labels=NS
        self.keys=[]
        self.cursor=0
        self.fills=0
        self.ordinal={}
        self.address=9
        self.plan_bits=0
        self.scratchmap=0
        self.header=48  # 4 eight-bit input labels and 4 four-bit rank widths
        self.checkpoints=0
        for n,sw in zip(NS,scans):
            m.charge(8)  # read input label to bind the physical port
            m.charge(sw.start)
            K=sw.advance(0,225,m)
            # 449=2*225-1; the last marker was observed by this paid sweep.
            max_rank=m.sub(m.add(K,K),K-sw.count[224])
            self.width.append(m.bitlength(max_rank))
            self.sums.append(K)
            m.charge(8)  # retain this weight during rank production
        m.charge(self.header)
        self.producer=Producer(kind,indices,scans,absolute,self.sums,m)
        self.builder_regs=4*5*9  # four independent (n,t,pos,step,count) canonical verifier states
        self.row_width=sum(self.width)
        self.size=450
        if policy=='online':
            self.plan_bits=450
            for _ in range(450):
                m.access(450,1)
            # Every online miss is independently checked from its 32-coordinate anchor.
            self.checkpoints=15*sum(w+16 for w in self.width)
            for sw,w in zip(scans,self.width):
                m.charge(sw.start)
                sw.advance(0,448,m)
                for _ in range(15):
                    m.charge(2+4+w+16)
        if policy.startswith('known'):
            self.scratchmap=450
            for _ in range(450):
                m.access(450,1)
            _,generator=r38.workload()
            m.charge(generator)
            present=set()
            for a,length in pairs:
                m.charge(16)
                end=m.add(a,length)
                for t in (a,end):
                    m.access(450,1)
                    if not m.branch(t in present,1):
                        m.access(450,1)
                        present.add(t)
                        m.add(len(present)-1,1)
            self.keys=sorted(present)
            self.ordinal={t:i for i,t in enumerate(self.keys)}
            if policy!='known-direct':
                self.size=len(self.keys)
                self.address=m.bitlength(m.sub(self.size,1))
                self.header+=13  # nine-bit count + four-bit address width
                m.charge(13)
                self.plan_bits=(450*self.address if policy=='known-ordinal' else self.size*9)
            for t in range(450):
                m.access(450,1)
                if m.branch(t in present,1):
                    j=self.ordinal[t]
                    if policy=='known-ordinal':
                        m.access(450,self.address)
                    elif policy=='known-sorted':
                        m.access(self.size,9)
                    self.fill(t,m)
                    m.add(j,1,self.address+1)
        elif policy=='domain':
            for t in range(450):
                self.fill(t,m)

    def verify(self,i,t,v,m):
        sw=self.scans[i]
        if self.policy=='online':
            w=self.width[i]
            m.charge(2+4+16+w)
            value=sw.advance(t//32*32,t,m)
        else:
            if self.fills==0:
                m.charge(sw.start)
            value=sw.advance(self.cursor,t,m)
        if not m.branch(value==v,9):
            raise ValueError('incorrect normalized endpoint rank')

    def data_io(self,m):
        if self.packing=='row':
            m.access(self.size,self.row_width)  # fixed label lanes are slices of this loaded row
        else:
            for w in self.width:
                m.charge(2+self.address+w)

    def fill(self,t,m):
        row=tuple(self.producer.rank(i,t,m) for i in range(4))
        for i,v in enumerate(row):
            self.verify(i,t,v,m)
        if self.policy in ('known-ordinal','known-sorted'):
            self.compact.append(row)
        else:
            self.values[t]=row
        self.data_io(m)
        self.cursor=t
        self.fills+=1
        return row

    def lookup(self,t,m):
        if self.policy=='online':
            m.access(450,1)
            if not m.branch(t in self.values,1):
                row=self.fill(t,m)
                m.access(450,1)
                return row
        elif self.policy=='known-ordinal':
            m.access(450,self.address)
            ordinal=self.ordinal[t]
            self.data_io(m)
            return self.compact[ordinal]
        elif self.policy=='known-sorted':
            lo,hi=0,self.size
            while m.branch(lo<hi,self.address):
                j=m.add(lo,hi,self.address+1)>>1
                m.access(self.size,9)
                if m.branch(self.keys[j]<t,9):
                    lo=m.add(j,1,self.address)
                else:
                    hi=j
            if not m.branch(lo<self.size,self.address):
                raise ValueError('key outside preplanned stream')
            m.access(self.size,9)
            if not m.branch(self.keys[lo]==t,9):
                raise ValueError('unknown planned key')
            self.data_io(m)
            return self.compact[lo]
        self.data_io(m)
        return self.values[t]

    def stream(self,pairs,answers):
        m=r38.Meter()
        m.charge(self.header)
        for i,n in enumerate(NS):
            m.charge(8)
            if not m.branch(n==self.labels[i],8):  # four fixed port comparisons
                raise ValueError('unbound input port')
        for (a,length),answer in zip(pairs,answers):
            m.charge(4*24)
            end=m.add(a,length)
            left=self.lookup(a,m)
            right=self.lookup(end,m)
            assert tuple(m.sub(b,a0) for a0,b in zip(left,right))==tuple(answer)
        return m.total


def prior():
    with gzip.open(BASE/'costs.csv.gz','rt') as f:
        old=list(csv.DictReader(f))
    names=('generation','method','cache','query_resident_bits','cold_setup','warm_setup','query_stream',
           'repeat_stream','cold_total','peak_with_warm_shared','peak_scratch','cache_setup','base_setup',
           'shared_setup','calls')
    return [{k:(r[k] if k in ('method','cache') else int(r[k])) for k in names} for r in old]


def main(write):
    rows=prior()
    extra=('table_bits','directory_bits','header_bits','widths','origin_terms','producer_bits',
           'validation_checkpoint_bits','build_map_bits','build_rows','first_fill_rows','repeat_fill_rows')
    for r in rows:
        r.update({k:'' for k in extra})
    pairs,generator=r38.workload()
    qr,atlas_cost=r38.wheel(225)
    local=r40.Shared()
    endpoints={t for a,l in pairs for t in (a,a+l)}
    ks=[isqrt(n-1)+1 for n in NS]
    scans=[Sweep(n,x,450,qr) for n,x in zip(NS,ks)]
    absolute=[Sweep(n,0,464,qr) for n in NS]
    answers=[[r38.oracle(n,a,l,c) for n,c in zip(NS,ks)] for a,l in pairs]
    assert len(endpoints)==104 and [sw.count[19] for sw in scans]==[3,1,2,2]
    details=[]
    for t in range(450):
        v={'t':t,'used':int(t in endpoints)}
        for n,c,sw,ab in zip(NS,ks,scans,absolute):
            v['absolute_'+str(n)]=ab.count[c+t]
            v['rank_'+str(n)]=sw.count[t]
            assert sw.count[t]==ab.count[c+t]-ab.count[c]
        details.append(v)
    for name,choice in [*r41.selections(),('public-sweep',None)]:
        inputs=r41.indexes(choice,qr,local) if choice else [PublicIndex(n,t) for n,t in r39.PUBLIC]
        ix_bits=sum(ix.stored for ix in inputs)
        base=sum(ix.setup for ix in inputs)
        rules=any(isinstance(ix,r40.Rules) for ix in inputs)
        shared_build=atlas_cost+(local.setup if rules else 0)
        shared_store=225+(local.stored if rules else 0)
        stage=max(ix.scratch-r38.REGISTER_BITS for ix in inputs)
        for kind in (('native','full-key','low225','radix15') if choice else ('sweep',)):
            for policy in POLICIES:
                for packing in ('banked','row'):
                    m=r38.Meter()
                    d=Directory(policy,packing,inputs,kind,qr,scans,absolute,pairs,m)
                    built=d.fills
                    first=d.stream(pairs,answers)+generator
                    first_filled=d.fills-built
                    repeat=d.stream(pairs,answers)+generator
                    assert d.fills==built+first_filled
                    assert (d.fills==450 if policy=='domain' else d.fills==104)
                    payload=d.row_width*d.size
                    bank=d.producer
                    # Once a known or domain cache is built the original ranks are dispensable.
                    producer_bits=ix_bits+(32 if rules else 0)+bank.extra+bank.origin_bits+32
                    resident=payload+d.header+d.plan_bits
                    if policy=='online':
                        resident+=producer_bits+d.checkpoints+225  # live verifier QR atlas
                    regs=4*r38.REGISTER_BITS+bank.scratch+d.builder_regs
                    if kind=='sweep':
                        regs+=4*5*9
                    peak=ix_bits+shared_store+regs+max(stage,payload+d.header+d.plan_bits+d.checkpoints+
                        d.scratchmap+bank.extra+bank.origin_bits+32)
                    row=dict(generation=44,method=name,cache='/'.join((kind,policy,packing)),
                        query_resident_bits=resident,cold_setup=base+shared_build+m.total,
                        warm_setup=base+m.total,query_stream=first,repeat_stream=repeat,
                        cold_total=base+shared_build+m.total+first,peak_with_warm_shared=peak,
                        peak_scratch=regs+max(stage,d.scratchmap),cache_setup=m.total,base_setup=base,
                        shared_setup=shared_build,calls=8*len(pairs),table_bits=payload,
                        directory_bits=d.plan_bits,header_bits=d.header,widths='6/5/6/6',
                        origin_terms=sum(bank.shifted),producer_bits=producer_bits,
                        validation_checkpoint_bits=d.checkpoints,build_map_bits=d.scratchmap,
                        build_rows=built,first_fill_rows=first_filled,repeat_fill_rows=0)
                    assert d.width==[6,5,6,6]
                    rows.append(row)
    for flag,axes in [('pareto_cold',('query_resident_bits','cold_setup','query_stream')),
                      ('pareto_warm',('query_resident_bits','warm_setup','query_stream')),
                      ('pareto_repeat',('query_resident_bits','cold_total','repeat_stream'))]:
        r42.pareto(rows,axes,flag)
    dump('ranks.csv.gz',details,write)
    dump('costs.csv.gz',rows,write)
    cols=('generation','method','cache','query_resident_bits','cold_setup','warm_setup','query_stream',
          'repeat_stream','cold_total','pareto_cold','pareto_warm','pareto_repeat')
    dump('frontier.csv',[{k:r[k] for k in cols} for r in rows if any(r[k] for k in cols[-3:])],write)
    print('1028 direct answers, 1,800 normalized ranks,',len(rows)-1200,'new combinations twice, 1200 prior controls.')


def dump(file,rows,write):
    data=r39.csv_rows(rows).encode()
    path=HERE/file
    if write:
        path.write_bytes(gzip.compress(data,mtime=0) if path.suffix=='.gz' else data)
    else:
        actual=path.read_bytes()
        assert (gzip.decompress(actual) if path.suffix=='.gz' else actual)==data,file


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write',action='store_true')
    main(p.parse_args().write)
