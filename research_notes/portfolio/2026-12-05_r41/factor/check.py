"""Whole-batch endpoint divmod experiment for the pinned R40 kernels."""
import argparse
import csv
from collections import Counter
from hashlib import sha256
from math import isqrt
from pathlib import Path

import r38
import r39
import r40

ROOT = Path(__file__).resolve().parent
DS = (15,45,75,225)
DOM = 465
WIDTH = {d:(464//d).bit_length()+(d-1).bit_length() for d in DS}
VALID_BITS = DOM*len(DS)
DIRECT_BITS = DOM*sum(WIDTH.values())
ENGINE = 32*9
MODES = ('native','window','online','known-direct','known-sorted','domain')


def check_value(y,d,q,r,m):
    # Every legal d has four set bits. All partial sums are <= q*d <=464.
    value=0
    for i in range(8):
        if m.branch((d>>i)&1,1):
            value=m.add(value,q<<i)
    value=m.add(value,r)
    if not (m.branch(r<d,8) and m.branch(value==y,9)):
        raise ValueError('invalid divmod entry')


def fill(y,d,m,stats):
    q,r=r40.div_small(y,d,m,stats)
    check_value(y,d,q,r,m)
    return q,r


def access(m,d,index_width,data_width):
    # Two explicit bank-address bits and an index within that bank.
    assert d in DS
    m.charge(2+index_width+data_width)


class Cache:
    def __init__(self,mode,m):
        self.mode=mode
        self.stats=Counter()
        self.tables={d:{} for d in DS}
        self.sorted={}
        self.space=0
        self.extra=0
        self.retain=0
        if mode=='window':
            # A side of any one of four lanes can contribute at most one key to a bank.
            self.space=8*(4*9+sum(WIDTH.values()))+4*4
        elif mode=='domain':
            self.space=self.retain=DIRECT_BITS
            for d in DS:
                q=r=0
                for y in range(DOM):
                    check_value(y,d,q,r,m)
                    access(m,d,9,WIDTH[d])
                    self.tables[d][y]=(q,r)
                    self.stats['recurrence_entries']+=1
                    if y+1<DOM:
                        r=m.add(r,1,d.bit_length())
                        if m.branch(r==d,d.bit_length()):
                            r=0
                            q=m.add(q,1,(464//d).bit_length())
        elif mode in ('online','known-direct','known-sorted'):
            for d in DS:
                for y in range(DOM):
                    access(m,d,9,1)
            if mode=='online':
                self.space=self.retain=VALID_BITS+DIRECT_BITS
            elif mode=='known-direct':
                self.space=self.retain=DIRECT_BITS
                self.extra=VALID_BITS
            else:
                self.extra=VALID_BITS

    def begin(self,m):
        if self.mode=='window':
            for d in DS:
                access(m,d,0,4)
                self.tables[d].clear()

    def plan_key(self,y,d,m):
        tab=self.tables[d]
        access(m,d,9,1)
        if m.branch(y in tab,1):
            return
        access(m,d,9,1)
        if self.mode=='known-direct':
            tab[y]=fill(y,d,m,self.stats)
            access(m,d,9,WIDTH[d])
        else:
            tab[y]=None
            m.add(len(tab)-1,1)  # bank-specific counter in a working register

    def seal(self,m):
        if self.mode!='known-sorted':
            return
        storage=36  # four nine-bit lengths
        m.charge(36)
        for d in DS:
            tab=self.tables[d]
            n=len(tab)
            m.bitlength(n)
            m.bitlength(m.sub(n,1))
            storage += n*(9+WIDTH[d])
            rows=[]
            for y in range(DOM):
                access(m,d,9,1)
                if m.branch(y in tab,1):
                    rows.append((y,fill(y,d,m,self.stats)))
                    access(m,d,(n-1).bit_length(),9+WIDTH[d])
                    m.add(len(rows)-1,1,n.bit_length())
            self.sorted[d]=rows
        self.tables.clear()
        self.space=self.retain=storage

    def stream_header(self,m):
        if self.mode=='known-sorted':
            m.charge(36)
            for d in DS:
                n=len(self.sorted[d])
                m.bitlength(n)
                m.bitlength(m.sub(n,1))

    def lookup(self,y,d,m):
        self.stats['calls']+=1
        w=WIDTH[d]
        if self.mode in ('known-direct','domain'):
            access(m,d,9,w)
            return self.tables[d][y]
        if self.mode=='known-sorted':
            rows=self.sorted[d]
            n=len(rows)
            s=n.bit_length()
            addr=(n-1).bit_length()
            lo,hi=0,n
            while m.branch(lo<hi,s):
                mid=m.add(lo,hi,s+1)>>1
                access(m,d,addr,9)
                if m.branch(rows[mid][0]<y):
                    lo=m.add(mid,1,s)
                else:
                    hi=mid
            if not m.branch(lo<n,s):
                raise ValueError("unplanned key above the final row")
            access(m,d,addr,9)
            if not m.branch(rows[lo][0]==y):
                raise ValueError('unplanned key')
            access(m,d,addr,w)
            return rows[lo][1]
        tab=self.tables[d]
        if self.mode=='online':
            access(m,d,9,1)
            if m.branch(y in tab,1):
                access(m,d,9,w)
                return tab[y]
            value=fill(y,d,m,self.stats)
            access(m,d,9,w)
            access(m,d,9,1)
            tab[y]=value
            return value
        # Per-window cache: exact endpoint comparisons within one selected bank.
        access(m,d,0,4)
        for i,key in enumerate(tab):
            m.branch(i<len(tab),4)
            access(m,d,3,9)
            if m.branch(key==y):
                access(m,d,3,w)
                return tab[key]
            m.add(i,1,4)
        m.branch(False,4)
        assert len(tab)<8
        value=fill(y,d,m,self.stats)
        access(m,d,3,9+w)
        m.add(len(tab),1,4)
        access(m,d,0,4)
        tab[y]=value
        return value


def keyplan(indices,m):
    """Extract a paid eight-bit (four-bit mask + four-bit shift) description per lane."""
    desc=[]
    for idx in indices:
        if isinstance(idx,r40.Rules):
            shift=idx.c if idx.mode=='paired' else 0
            active=set()
            if idx.mode=='flat':
                m.charge(idx.header)
                for a,tag in idx.rows:
                    m.access(idx.number,10)
                    m.access(4,8)
                    d=idx.shared.crt[tag][0]
                    m.charge(2+1)
                    active.add(d)
            else:
                # Read the packed header and inspect all four group lengths.
                m.charge(idx.header)
                for tag,k in enumerate(idx.counts):
                    if m.branch(k!=0,3):
                        m.access(4,8)
                        m.charge(1)  # set a descriptor mask bit
                        active.add(idx.shared.crt[tag][0])
        else:
            m.charge(idx.header)
            shift=idx.c if idx.folded else 0
            active={idx.t}
        m.charge(8)
        desc.append((shift,active))
    return desc


def prepare_offline(indices,cache,pairs,m):
    desc=keyplan(indices,m)
    for shift,active in desc:
        m.charge(8)  # read the descriptor into the reserved bank for the prepass
    # The extra public stream pass is charged separately by the caller.
    for a,l in pairs:
        for shift,active in desc:
            m.charge(16)
            start=m.add(a,shift) if shift else a
            end=m.add(start,l)
            for d in DS:
                if m.branch(d in active,1):
                    cache.plan_key(start,d,m)
                    cache.plan_key(end,d,m)
    cache.seal(m)


def selections():
    return [(layout+'-'+str(method),[(layout,method)]*4)
            for layout in ('full','fold') for method in ('P',*r38.BLOCKS,*r39.FORMATS)] + [
                (layout,[(layout,'rules')]*4) for layout in r40.MODES] + [
                ('mixed',[(layout,'rules') for layout in ('group','group','paired','paired')])]


def indexes(choice,qr,local):
    result=[]
    for (n,t),(layout,method) in zip(r39.PUBLIC,choice):
        if method=='rules':
            result.append(r40.Rules(n,t,qr,local,layout))
        elif method in r39.FORMATS:
            result.append(r39.Occurrences(n,qr,layout=='fold',method,t))
        else:
            result.append(r38.Index(n,qr,layout=='fold',0 if method=='P' else method,t))
    return result


class Runner:
    def __init__(self,indices,cache):
        self.plan=cache
        self.indices=indices
        self.keys=[]
        self.window_keys=[]
        for ix in indices:
            if isinstance(ix,r40.Rules):
                ix.divide=self.divide
            else:
                ix.whole=lambda y,bound,m,idx=ix:self.whole(idx,y,bound,m)

    def divide(self,y,d,m,stats):
        self.window_keys.append((y,d))
        if self.plan.mode=='native':
            return r40.div_small(y,d,m,stats)
        return self.plan.lookup(y,d,m)

    def whole(self,idx,y,bound,m):
        self.window_keys.append((y,idx.t))
        if self.plan.mode=='native':
            return r38.Index.whole(idx,y,bound,m)
        q,r=self.plan.lookup(y,idx.t,m)
        # The R38 native kernel fuses quotient-digit extraction with K scaling.
        # A cached quotient is instead multiplied by K with billed shifts/adds.
        total=0
        for i in range(idx.wk):
            if m.branch((idx.k>>i)&1,1):
                total=m.add(total,q<<i)
        return m.add(total,idx.remainder(r,m))

    def stream(self,pairs,answers):
        meter=r38.Meter()
        self.plan.stream_header(meter)
        for idx in self.indices:
            if isinstance(idx,(r40.Rules,r39.Occurrences)):
                idx.start_stream(meter)
            else:
                meter.charge(idx.header)
        self.keys=[]
        for j,(a,l) in enumerate(pairs):
            self.window_keys=[]
            self.plan.begin(meter)
            for idx,expected in zip(self.indices,answers[j]):
                meter.charge(24)
                actual=idx.query(a,l,meter)
                assert actual==expected,(j,a,l,actual,expected)
            self.keys.append(self.window_keys)
        return meter.total

def unique_banks(keys):
    allpairs=[p for row in keys for p in row]
    return tuple(len({y for y,d0 in allpairs if d0==d}) for d in DS)


def main(write):
    qr,atlas_setup=r38.wheel(r38.M)
    local=r40.Shared()
    pairs,generator=r38.workload()
    answers=[[r38.oracle(n,a,l,isqrt(n-1)+1) for n,t in r39.PUBLIC] for a,l in pairs]
    cols=[['j','start','length',*['N'+str(n) for n,t in r39.PUBLIC]]]
    cols.extend([j,a,l,*ans] for j,((a,l),ans) in enumerate(zip(pairs,answers)))
    answer_csv=r38.serial(cols)
    assert sha256(answer_csv.encode()).hexdigest()==r39.FROZEN_COUNTS_SHA256
    for d in DS:
        for y in range(DOM):
            assert r40.div_small(y,d,r38.Meter(),Counter())==divmod(y,d)
    ends={e for a,l in pairs for e in (a,a+l)}
    assert (min(ends),max(ends),len(ends))==(1,431,104)
    assert tuple(len({e%d for e in ends}) for d in DS)==(9,21,33,77)
    rows=[]; keys_table=[]; base_summary=[]
    numeric_keys={}
    for name,choice in selections():
        idx=indexes(choice,qr,local)
        index_bits=sum(x.stored for x in idx)
        setup=sum(x.setup for x in idx)
        rules=any(isinstance(x,r40.Rules) for x in idx)
        shared_bits=225+(local.stored if rules else 0)
        shared_build=atlas_setup+(local.setup if rules else 0)
        query_shared=32 if rules else 0
        expected=None
        for mode in MODES:
            build=r38.Meter()
            cache=Cache(mode,build)
            if mode.startswith('known'):
                build.charge(generator)
                prepare_offline(idx,cache,pairs,build)
            plan_div=cache.stats['divisions']
            runner=Runner(idx,cache)
            first=runner.stream(pairs,answers)
            first_div=cache.stats['divisions']-plan_div
            sequence=runner.keys
            calls=sum(map(len,sequence))
            within=sum(len(set(v)) for v in sequence)
            banks=unique_banks(sequence)
            distinct=sum(banks)
            if mode=='native':
                first_div=calls
                numeric_keys[name]={p for window in sequence for p in window}
                expected=(calls,within,banks)
                keys_table.append(dict(method=name,calls=calls,within_window=within,
                                       distinct=distinct,**{'d'+str(d):n for d,n in zip(DS,banks)}))
                base_summary.append(dict(method=name,index_bits=index_bits,setup=setup,
                                         four_query_no_generator=first,calls=calls))
            else:
                assert (calls,within,banks)==expected
                want=within if mode=='window' else distinct
                if mode=='domain':
                    assert plan_div+first_div==0 and cache.stats['recurrence_entries']==1860
                else:
                    assert plan_div+first_div==want,(name,mode,plan_div,first_div,want)
            old=cache.stats['divisions']
            repeat=runner.stream(pairs,answers)
            repeat_div=cache.stats['divisions']-old if mode!='native' else calls
            if mode in ('online','known-sorted','known-direct','domain'):
                assert repeat_div==0
            elif mode=='window':
                assert repeat_div==within
            # Reserve all four result arenas. Each lane owns 24 nine-bit registers.
            lane_regs=4*r38.REGISTER_BITS
            engine=0 if mode=='native' else ENGINE
            stage_temp=max(i.scratch-r38.REGISTER_BITS for i in idx)
            peak=index_bits+shared_bits+lane_regs+max(stage_temp,engine+cache.space+cache.extra)
            resident=index_bits+query_shared+cache.space
            row=dict(method=name,cache=mode,index_bits=index_bits,query_shared=query_shared,
                     cache_bits=cache.space,build_map_bits=cache.extra,
                     query_resident_bits=resident,
                     reusable_after_batch=index_bits+query_shared+cache.retain,
                     base_setup=setup,shared_setup=shared_build,cache_setup=build.total,
                     warm_setup=setup+build.total,cold_setup=setup+build.total+shared_build,
                     query_stream=first+generator,repeat_stream=repeat+generator,
                     cold_total=setup+build.total+shared_build+first+generator,
                     peak_with_warm_shared=peak,register_bits=lane_regs+engine,
                     peak_scratch=lane_regs+max(stage_temp,engine+cache.extra),
                     calls=calls,build_divisions=plan_div,run_divisions=first_div,
                     repeat_divisions=repeat_div,cold_divisions=plan_div+first_div,
                     recurrence_entries=cache.stats["recurrence_entries"])
            rows.append(row)
    def pareto(data,axes):
        return [x for x in data if not any(all(y[k]<=x[k] for k in axes) and
                    any(y[k]<x[k] for k in axes) for y in data)]
    cold=pareto(rows,('query_resident_bits','cold_setup','query_stream'))
    warm=pareto(rows,('query_resident_bits','warm_setup','query_stream'))
    for r in rows:
        own=[s for s in rows if s['method']==r['method']]
        r['pareto_within_method']=int(r in pareto(own,('query_resident_bits','cold_setup','query_stream')))
        r['pareto_cold']=int(r in cold)
        r['pareto_warm']=int(r in warm)
    representatives=('full-P','fold-P','flat','group','paired','mixed')
    union=set().union(*(numeric_keys[k] for k in representatives))
    assert len(numeric_keys['group'] & numeric_keys['paired'])==207 and len(union)==774
    detail=[{'endpoint':y,'modulus':d,**{k:int((y,d) in numeric_keys[k])
            for k in representatives}} for y,d in sorted(union)]
    texts={'counts.csv':answer_csv,'costs.csv':r39.csv_rows(rows),
           'keys.csv':r39.csv_rows(keys_table),'keysets.csv':r39.csv_rows(detail)}
    for file,data in texts.items():
        target=ROOT/file
        if write:
            target.write_text(data,encoding='utf-8')
        else:
            assert target.read_text(encoding='utf-8')==data,file
    print('1028 direct counts,',len(rows),'method/cache combinations and two completed passes each')
    native_digest=sha256(r39.csv_rows(base_summary[:-1]).encode()).hexdigest()
    assert native_digest=='6ef88a63753d97199fd3d3f329520133ad16f917241c1282a798dee0f03b1015'
    print('native baseline digest:',native_digest)
    for name in ('group','paired','mixed'):
        print(next(x for x in keys_table if x['method']==name))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write',action='store_true',help='regenerate the four CSV files')
    main(p.parse_args().write)
