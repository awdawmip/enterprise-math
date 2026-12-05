"""R39 occurrence lists and matched R38 controls. Python standard library only."""
import argparse
from bisect import bisect_left
from collections import Counter
from hashlib import sha256
from math import isqrt
from pathlib import Path

import r38

ROOT = Path(__file__).resolve().parent
PUBLIC = ((77,15),(91,225),(119,75),(217,45))
FORMATS = ('range', 'tight', 'byte')
FROZEN_COUNTS_SHA256 = 'a4996ad0d82cf5e7eeaf4d906040502a0dd1b459de34738be7ee773e2e206545'


class Occurrences(r38.Index):
    """Use the R38 interval endpoints and replace the inner rank implementation."""
    def __init__(self,n,qr,folded,encoding,supplied_t):
        self.folded = folded
        self.encoding = encoding
        meter = r38.Meter()
        meter.charge(8)
        self.t = r38.period(n,meter,supplied_t)
        self.c, square, diff = r38.square_start(n,meter)
        self.common_input = meter.total
        self.h = self.t//2
        self.domain = self.h if folded else self.t
        self.domain_width = (self.domain-1).bit_length()
        # All slots in this temporary row are set exactly once, so zeroing first
        # would be redundant. The final list is allocated after L and width are known.
        flags = []
        length = 0
        exact_width = 0
        occupied = 0
        v = meter.sub(r38.M,n) if folded else meter.sub(square,n)
        if folded:
            diff = 1
            meter.access(r38.M,1)
            center = int(qr[v])
        for pos in range(self.domain):
            if folded or pos:
                v = r38.advance(v,diff,meter)
                diff = r38.advance(diff,2,meter)
            meter.access(r38.M,1)
            flag = int(qr[v])
            meter.access(self.domain,1)
            flags.append(flag)
            length = meter.add(length,flag)
            if encoding == 'tight' and pos:
                # Static bit-length buckets; first OR input is a wire. At the
                # public end of a bucket select its width only if it was occupied.
                width = pos.bit_length()
                if pos == 1 << (width-1):
                    occupied = flag
                else:
                    meter.charge(1)
                    occupied |= flag
                if pos+1 == self.domain or pos+1 == 1 << width:
                    meter.charge(4)
                    exact_width = width if occupied else exact_width
        self.k = meter.add(2*length,center) if folded else length
        self.wk = meter.bitlength(self.k)
        self.s = self.wk-int(folded)
        if folded:
            meter.charge(4)  # derive the search-index width from K's width
        assert self.s == length.bit_length() and length > 0

        if encoding == 'tight':
            self.position_width = exact_width
        elif encoding == 'range':
            self.position_width = self.domain_width
        else:
            self.position_width = 8
        self.header = 28 if folded else 24
        header_padding = (-self.header)%8 if encoding=='byte' else 0
        self.header += header_padding
        self.mark_setup = meter.total-self.common_input
        self.positions = []
        pointer = 0
        for pos,flag in enumerate(flags):
            meter.access(self.domain,1)
            if meter.branch(flag,1):
                if self.position_width:
                    meter.access(length,self.position_width)
                self.positions.append(pos)
                pointer = meter.add(pointer,1,self.s)
        assert pointer == length
        if encoding == 'tight':
            assert self.position_width == max(self.positions).bit_length()
            assert self.mark_setup >= self.domain-1+3*self.domain_width
        meter.charge(self.header)
        self.build_setup = meter.total-self.common_input-self.mark_setup
        self.setup = meter.total
        self.payload = length*self.position_width
        self.stored = self.header+self.payload
        self.scratch = r38.REGISTER_BITS+self.domain
        self.peak = r38.M+self.scratch+self.stored
        self.padding = header_padding + (8-self.domain_width)*length if encoding=='byte' else 0
        self.stats = Counter()

    def start_stream(self,meter):
        meter.charge(self.header)
        if self.folded:
            meter.charge(4)  # s = wk - 1, once after loading the header
        if self.encoding == 'tight':
            meter.branch(self.position_width < self.domain_width,4)

    def rank(self,a,meter):
        """lower_bound(a) with paid loop, midpoint, address, comparison and update."""
        stats = self.stats
        stats['rank_calls'] += 1
        if meter.branch(a == 0):
            return 0
        cmp_width = self.domain_width
        if self.encoding=='tight' and self.position_width<self.domain_width:
            # a may not fit a packed field. Retain its high bits for this guard.
            high = self.domain_width-self.position_width
            if meter.branch(a >> self.position_width != 0,high):
                stats['high_returns'] += 1
                return len(self.positions)
            cmp_width = self.position_width
        lo,hi = 0,len(self.positions)
        while True:
            stats['loop_checks'] += 1
            if not meter.branch(lo<hi,self.s):
                break
            stats['probes'] += 1
            # A zero-extended addition fits even if the sum needs its carry bit.
            mid = meter.add(lo,hi,self.s+1) >> 1
            stats['midpoint_bits'] += self.s+1
            if self.position_width:
                meter.access(len(self.positions),self.position_width)
                stats['slot_address_bits'] += (len(self.positions)-1).bit_length()
                stats['slot_read_bits'] += self.position_width
            value = self.positions[mid]
            stats['predicate_bits'] += cmp_width+1
            if meter.branch(value<a,cmp_width):
                lo = meter.add(mid,1,self.s)
                stats['increment_bits'] += self.s
            else:
                hi = mid
        return lo


def direct_marks(n):
    return [int(any((y*y-x*x+n)%r38.M==0 for y in range(r38.M)))
            for x in range(r38.M)]


def csv_rows(records):
    return r38.serial([list(records[0]),*[list(r.values()) for r in records]])


def run(write):
    qr,atlas_cost = r38.wheel(r38.M)
    pairs,generator_cost = r38.workload()
    assert (atlas_cost,generator_cost)==(13587,19650)
    outputs = [['j','start','length',*['N'+str(n) for n,t in PUBLIC]]]
    outputs.extend([j,*pair] for j,pair in enumerate(pairs))
    costs,probes,lists = [],[],[]
    for n,t in PUBLIC:
        c = isqrt(n-1)+1
        ref = [r38.oracle(n,start,length,c) for start,length in pairs]
        for row,count in zip(outputs[1:],ref):
            row.append(count)
        marks = direct_marks(n)
        assert next(q for q in range(1,r38.M+1) if r38.M%q==0 and
                    all(marks[x]==marks[(x+q)%r38.M] for x in range(r38.M)))==t
        group = []
        for folded in (False,True):
            layout = 'fold' if folded else 'full'
            expected = ([x-1 for x in range(1,t//2+1) if marks[x]] if folded
                        else [x for x in range(t) if marks[(x+c)%r38.M]])
            lists.append(dict(N=n,layout=layout,T=t,c=c,length=len(expected),
                              positions=' '.join(map(str,expected))))
            cumulative = {}
            for method in ('P',*r38.BLOCKS,*FORMATS):
                sparse = method in FORMATS
                if sparse:
                    idx = Occurrences(n,qr,folded,method,t)
                    assert idx.positions==expected
                    build,gen = idx.build_setup,idx.mark_setup
                else:
                    block = 0 if method=='P' else method
                    idx = r38.Index(n,qr,folded,block,t)
                    build,gen = idx.index_setup,idx.marks_setup
                meter = r38.Meter()
                if sparse:
                    idx.start_stream(meter)
                else:
                    meter.charge(idx.header)
                elapsed = [idx.setup+meter.total]
                for (start,length),ans in zip(pairs,ref):
                    meter.charge(24)
                    answer = idx.query(start,length,meter)
                    assert answer==ans,(n,layout,method,start,length)
                    elapsed.append(idx.setup+meter.total)
                if sparse:
                    cumulative[method] = elapsed
                name = 'L-'+method if sparse else ('P' if method=='P' else f'B{method}')
                record = dict(N=n,T=t,c=c,K=idx.k,layout=layout,method=name,
                              header_bits=idx.header,payload_bits=idx.payload,
                              position_width=idx.position_width if sparse else '',
                              list_padding_vs_range=idx.padding if sparse else '',
                              stored_bits=idx.stored,scratch_bits=idx.scratch,peak_with_atlas=idx.peak,
                              validated_parameters=idx.common_input,mark_setup=gen,structure_setup=build,
                              setup_cached=idx.setup,setup_cold=idx.setup+atlas_cost,
                              query_stream=meter.total,query_with_generator=meter.total+generator_cost)
                if method=='tight':
                    gaps = [a-b for a,b in zip(elapsed,cumulative['range'])]
                    first = next((q for q,gap in enumerate(gaps) if gap<0),None)
                    record['first_tight_cheaper'] = first if first is not None else ''
                    record['stays_cheaper_through_257'] = int(all(gap<0 for gap in gaps[first:])) if first is not None else ''
                else:
                    record['first_tight_cheaper'] = ''
                    record['stays_cheaper_through_257'] = ''
                group.append(record)
                if sparse:
                    stats = idx.stats.copy()
                    probes.append(dict(N=n,layout=layout,method=name,
                                       **{k:stats[k] for k in (
                                           'rank_calls','high_returns','loop_checks','probes',
                                           'midpoint_bits','increment_bits','slot_address_bits',
                                           'slot_read_bits','predicate_bits')}))
                    for end in range(idx.domain):
                        assert idx.rank(end,r38.Meter()) == bisect_left(expected,end)
                for r in range(t):
                    raw = marks if folded else [marks[(x+c)%r38.M] for x in range(t)]
                    assert idx.remainder(r,r38.Meter())==sum(raw[:r])
        efficient = r38.frontier(group)
        for row in group:
            row['pareto_space_setup_query'] = int(row in efficient)
        costs.extend(group)
    # Fixed digest from the published R38 table. The matched R39 public
    # validation adds exactly 46 per-input units before any of these kernels.
    baseline = ''.join(','.join([str(row[k]) for k in ('N','layout','method','stored_bits','peak_with_atlas')]
                                +[str(row['setup_cached']-46), str(row['query_stream'])])+'\n'
                       for row in costs if not row['method'].startswith('L-'))
    assert sha256(baseline.encode()).hexdigest() == 'b0d6302be362012434ebabc532616fee8c677ee5cef058d8f4f14f7865cb2015'
    texts = dict([('counts.csv',r38.serial(outputs)),('costs.csv',csv_rows(costs)),
                  ('search.csv',csv_rows(probes)),('positions.csv',csv_rows(lists))])
    assert sha256(texts['counts.csv'].encode()).hexdigest()==FROZEN_COUNTS_SHA256
    for name,text in texts.items():
        target=ROOT/name
        if write:
            target.write_text(text,encoding='utf-8')
        else:
            assert target.read_text(encoding='utf-8')==text,name
    print('1028 directly enumerated windows, 16448 index queries, all residues and occurrence lists verified.')
    for n,t in PUBLIC:
        print(n,' '.join(x['layout']+'-'+x['method'] for x in costs
                         if x['N']==n and x['pareto_space_setup_query']))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true',help='regenerate the four archived tables')
    run(parser.parse_args().write)
