"""Paid QR rank for the four frozen zero-shift workloads. Standard library only."""
import argparse
import csv
import io
from math import isqrt
from pathlib import Path

M = 225
INPUTS = (77, 91, 119, 217)
B = 9
BLOCK = 8
ROOT = Path(__file__).resolve().parent


class Meter:
    def __init__(self):
        self.total = 0

    def charge(self, cost):
        self.total += cost

    def branch(self, test, width=B):
        self.charge(width + 1)
        return test

    def add(self, x, y, width=B):
        self.charge(width)
        return x + y

    def sub(self, x, y):
        self.charge(B)
        return x - y

    def access(self, slots, width):
        self.charge((slots - 1).bit_length() + width)

    def bitlength(self, v):
        self.charge(2 * (B - v.bit_length() + 1) if v else 2*B)
        return v.bit_length()


def advance(x, delta, meter):
    v = meter.add(x, delta)
    if meter.branch(v >= M):
        v = meter.sub(v, M)
    return v


def wheel():
    meter = Meter()
    qr = [False] * M
    for x in range(M):
        meter.access(M, 1)
    v, delta = 0, 1
    for x in range(M):
        meter.access(M, 1)
        qr[v] = True
        if x + 1 < M:
            v = advance(v, delta, meter)
            delta = advance(delta, 2, meter)
    return qr, meter.total


def period(n, meter):
    meter.charge(2 * 3 * B**2)   # two unsigned divmod operations
    a, b = n % 3, n % 5
    meter.charge(3*B + 1 + 2*B + 2*B**2)  # equality, OR, two muxes, multiply
    return (9 if a == 1 else 3) * (25 if b in (1, 4) else 5)


def stage(n, qr, coordinate):
    meter = Meter()
    meter.charge(8)  # read the public N
    t = period(n, meter)
    bits = [False] * t
    if coordinate == 'frozen_t':
        # Successive squares have odd differences. Keep both c² and 2c+1.
        c, square, delta = 0,0,1
        while meter.branch(square < n):
            square = meter.add(square,delta)
            delta = meter.add(delta,2)
            c = meter.add(c,1)
        v = meter.sub(square,n)
    else:
        v, delta = meter.sub(M, n), 1
    count = 0
    last_sample = BLOCK*((t-1)//BLOCK)
    last_sample_count = 0
    for i in range(t):
        meter.access(M, 1)
        meter.access(t, 1)
        bits[i] = qr[v]
        count = meter.add(count, bits[i])
        if i+1 == last_sample:
            last_sample_count = count
        if i+1 == t-1:
            before_last = count
        if i+1 < t:
            v = advance(v, delta, meter)
            delta = advance(delta, 2, meter)
    meter.bitlength(count)  # shared adder width saved in the header
    return bits, count, before_last, last_sample_count, meter.total


class Index:
    def __init__(self, bits, count, max_prefix, max_sample, kind):
        self.t, self.count, self.kind = len(bits), count, kind
        self.block_count = (self.t+BLOCK-1)//BLOCK
        self.samples = []
        self.blocks = None
        meter = Meter()
        width = meter.bitlength(max_prefix if kind == 'prefix' else max_sample)
        self.width = width
        running = 0
        if kind == 'prefix':
            for i, bit in enumerate(bits[:-1]):
                meter.access(self.t, 1)
                running = meter.add(running, bit, count.bit_length())
                meter.access(self.t-1, width)
                self.samples.append(running)
            payload = (self.t-1)*width
        else:
            # The packed input row is retained in place. The last chunk is short.
            self.blocks = [bits[i:i+BLOCK] for i in range(0,self.t,BLOCK)]
            for chunk in self.blocks[:-1]:
                meter.access(self.block_count, BLOCK)
                meter.charge(11)  # balanced adder tree over eight input bits
                running = meter.add(running,sum(chunk),count.bit_length())
                meter.access(self.block_count-1,width)
                self.samples.append(running)
            payload = self.t+(self.block_count-1)*width
        self.stored = 24 + payload   # T, K 8 bits each, field and adder widths 4 bits each
        meter.charge(24)   # header store; receiver reads it once per stream
        self.setup = meter.total

    def residual(self, r, meter):
        if meter.branch(r == 0):
            return 0
        if self.kind == 'prefix':
            meter.access(self.t-1,self.width)
            return self.samples[r-1]
        q,u = divmod(r,BLOCK)  # fixed wiring into high and low bits
        v = 0
        if meter.branch(q != 0, (self.block_count-1).bit_length()):
            meter.access(self.block_count-1,self.width)
            v = self.samples[q-1]
        if meter.branch(u != 0,3):
            chunk = self.blocks[q]
            meter.access(self.block_count,len(chunk))
            meter.charge(8*(3+1)+11)  # mask by u, then tree population count
            v = meter.add(v,sum(chunk[:u]),self.count.bit_length())
        return v

    def whole_prefix(self, x, bound, meter):
        # Binary long division specialized to public endpoint bounds. Accumulate
        # K times the quotient alongside the remainder, without a multiplication.
        result = 0
        for j in reversed(range((bound//self.t).bit_length())):
            threshold = self.t << j
            if meter.branch(x >= threshold):
                x = meter.sub(x,threshold)
                result = meter.add(result,self.count << j)
        return meter.add(result,self.residual(x,meter))

    def ask(self,start,length,meter):
        end = meter.add(start,length)
        top = self.whole_prefix(end,2*M-1,meter)
        bottom = self.whole_prefix(start,M-1,meter)
        return meter.sub(top,bottom)


def workload():
    s,d,v = 7,62,11
    meter = Meter()
    pairs = []
    for j in range(257):
        pairs.append((s,meter.add(v,1)))
        if j != 256:
            s = advance(s,d,meter)
            d = advance(d,86,meter)
            v = advance(v,71,meter)
    assert pairs == [((43*j*j+19*j+7)%M,1+(71*j+11)%M) for j in range(257)]
    assert len(set(pairs))==225 and pairs[225:] == pairs[:32]
    return pairs,meter.total


def oracle(n,s,l,shift):
    # Enumerate y residues, then visit every integer in the actual window.
    return sum(any((y*y-(x*x-n))%M==0 for y in range(M))
               for x in range(s+shift,s+l+shift))


def serial(rows):
    out = io.StringIO()
    csv.writer(out,lineterminator='\n').writerows(rows)
    return out.getvalue()


def main(write):
    atlas, atlas_cost = wheel()
    pairs, generator_cost = workload()
    tables = {}
    ledger = [['coordinate','N','T','hits_per_period','method','field_bits','stored_bits',
               'shared_N_setup','index_setup','queries_257','replay_bits_extra','queries_replay_257',
               'prefix_oracle_payload']]
    for coordinate in ('frozen_t','absolute_x'):
        rows = [['j','start','length',*['N'+str(n) for n in INPUTS]]]
        rows += [[j,*pair] for j,pair in enumerate(pairs)]
        for n in INPUTS:
            bits,k,last,sample,setup = stage(n,atlas,coordinate)
            shift = isqrt(n-1)+1 if coordinate=='frozen_t' else 0
            ref = [oracle(n,s,l,shift) for s,l in pairs]
            for row,val in zip(rows[1:],ref):
                row.append(val)
            t = len(bits)
            assert all(bits[i%t] == any((y*y-(i+shift)**2+n)%M==0 for y in range(M))
                       for i in range(M))
            assert t == next(d for d in range(1,M+1) if M%d==0
                             and all(bits[i%t]==bits[(i+d)%t] for i in range(M)))
            ideal = sum((min(i,last)-max(0,last-(t-1-i))).bit_length() for i in range(1,t-1))
            for kind in ('prefix','block8'):
                idx = Index(bits,k,last,sample,kind)
                costs = []
                answers = []
                for j,(start,length) in enumerate(pairs):
                    check = Meter()
                    check.charge(24)  # receive start and length, emit the answer
                    answers.append(idx.ask(start,length,check))
                    assert answers[-1]==ref[j]
                    costs.append(check.total)
                total = 24+sum(costs)
                # M/T is a constant for the chosen period plan; multiply by
                # shifts and adds, then encode the resulting positive width.
                aux = Meter()
                aux.charge(((M//t).bit_count()-1)*B)
                answer_width = aux.bitlength((M//t)*k)
                replay = 24+sum(costs[:225])+32*24+64*(5+answer_width)+aux.total
                cache = answers[:32]
                assert cache == ref[225:]
                ledger.append([coordinate,n,t,k,kind,idx.width,idx.stored,setup,idx.setup,
                               total,32*answer_width,replay,ideal])
        tables['counts.csv' if coordinate=='frozen_t' else 'counts_x.csv'] = rows
    tables['costs.csv'] = ledger
    for name,data in tables.items():
        path=ROOT/name
        if write:
            path.write_text(serial(data),encoding='utf-8')
        else:
            assert path.read_text(encoding='utf-8') == serial(data), name
    print('Exact windows per coordinate:',len(rows)-1,'x',len(INPUTS))
    print('Reusable QR atlas setup:',atlas_cost,'; shared query generator:',generator_cost)
    print(serial(ledger),end='')


if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write',action='store_true',help='regenerate the two CSVs')
    main(p.parse_args().write)
