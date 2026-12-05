"""Meter the common-225 quotient correction using the frozen R41 query kernels."""
import argparse
import csv
import importlib.util
import os
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
candidates = [HERE.parents[1] / p / 'factor' for p in ('2026-12-05_r41', 'portfolio-r41')]
if os.environ.get('R41_FACTOR_DIR'):
    candidates.insert(0, Path(os.environ['R41_FACTOR_DIR']))
BASE = next((path for path in candidates if (path/'check.py').exists()), None)
if BASE is None:
    raise SystemExit('Set R41_FACTOR_DIR to the pinned R41 factor directory.')
PIN = {'check.py':'cdd7e45cb698ea9985e9b13bc898d0ca825ad5aa7e1e20c5f839d89045615d33',
       'r38.py':'978f8d926958b3c81e7beb107f76d6d0405fae99281f5eb292567945be5a7144',
       'r39.py':'0f1229f898c90f76c39460b7a8a278beb6f5d8aebd772b88352ff31e4b358f2e',
       'r40.py':'ef0ef1099847a49debeb51638b32315de32fee59e2d065289e291528a68a2f9e',
       'costs.csv':'6cd76fddc383d96a64849c25f394e96933fdaf5c0175a58f93a2ffa94aa7c13e',
       'counts.csv':'a4996ad0d82cf5e7eeaf4d906040502a0dd1b459de34738be7ee773e2e206545'}
for filename, digest in PIN.items():
    if sha256((BASE/filename).read_bytes()).hexdigest()!=digest:
        raise SystemExit(f'R41 dependency differs: {filename}')
sys.path.insert(0,str(BASE))
spec=importlib.util.spec_from_file_location('r41_factor',BASE/'check.py')
r41=importlib.util.module_from_spec(spec)
spec.loader.exec_module(r41)
r38,r39,r40=r41.r38,r41.r39,r41.r40
M=225
DS=r41.DS
OWNERS=('full-P','fold-P','flat','group','paired','mixed')


class Directory:
    """A direct-address table, packed by modulus, prepared on or before demand."""
    def __init__(self,mode,domain,wire,m):
        self.mode=mode
        self.domain=domain
        self.ds=tuple(d for d in DS if not (wire and d==M))
        self.qw={d:((domain-1)//d).bit_length() for d in self.ds}
        self.rw={d:(d-1).bit_length() for d in self.ds}
        self.width={d:self.qw[d]+self.rw[d] for d in self.ds}
        self.adr=(domain-1).bit_length()
        self.stats=Counter()
        self.table={d:{} for d in self.ds}
        valid=domain*len(self.ds)
        self.result_bits=domain*sum(self.width.values())
        self.bits=self.result_bits+(valid if mode=='online' else 0)
        self.builder=valid if mode=='known' else 0
        for d in self.ds:
            if mode=='domain':
                q=r=0
                for z in range(domain):
                    r41.check_value(z,d,q,r,m)
                    self.io(d,self.width[d],m)
                    self.table[d][z]=(q,r)
                    self.stats['recurrence']+=1
                    if z+1<domain:
                        r=m.add(r,1,d.bit_length())
                        if m.branch(r==d,d.bit_length()):
                            r=0
                            q=m.add(q,1,self.qw[d])
            else:
                for z in range(domain):
                    self.io(d,1,m)  # zero validation bitmap

    def io(self,d,width,m):
        r41.access(m,d,self.adr,width)

    def insert(self,z,d,m):
        value=r41.fill(z,d,m,self.stats)
        self.table[d][z]=value
        self.io(d,self.width[d],m)
        self.io(d,1,m)
        return value

    def plan(self,z,d,m):
        self.io(d,1,m)
        if not m.branch(z in self.table[d],1):
            self.insert(z,d,m)

    def lookup(self,z,d,m):
        if self.mode=='online':
            self.io(d,1,m)
            if not m.branch(z in self.table[d],1):
                return self.insert(z,d,m)
        self.io(d,self.width[d],m)
        return self.table[d][z]


class Adapter:
    """Translate each truthful endpoint/modulus request emitted by the R41 kernels."""
    def __init__(self,coordinate,mode,wire,broadcast,indices,m):
        self.mode='correction'  # R41 Runner dispatches native as a special case.
        self.reduced=coordinate=='low225'
        self.wire=wire
        self.broadcast=broadcast
        self.directory=Directory(mode,225 if self.reduced else 450,wire,m)
        self.log=Counter()
        self.coeffs={}
        if self.reduced:
            # Four typed, equal 4-bit slots. Build from the public moduli once.
            for d in DS:
                qq,rr=r41.fill(225,d,m,self.log)
                if not m.branch(rr==0,8):
                    raise ValueError('modulus must divide 225')
                m.access(4,4)
                self.coeffs[d]=qq
        self.coeff_bits=16 if self.reduced else 0
        # Wire each query call site to one coordinate family. Unshifted lanes
        # are the same input. Shifted lanes keep separate register pairs.
        origins=[]
        self.lane=[]
        self.rule=[]
        for i,ix in enumerate(indices):
            rule=isinstance(ix,r40.Rules)
            shifted=ix.mode=='paired' if rule else ix.folded
            origin=i if shifted else -1
            if origin not in origins:
                origins.append(origin)
            self.lane.append(origins.index(origin))
            self.rule.append(rule)
        self.slots=2*len(origins)
        self.reg_bits=10*self.slots+1 if broadcast else 0
        self.scratch={}
        self.slot=0
        self.side=0

    def seal(self,m):
        pass  # Direct arrays have fixed addressing.

    def stream_header(self,m):
        pass  # Coefficients are addressed when used.

    def begin(self,m):
        self.scratch={}
        if self.broadcast:
            for _ in range(self.slots):
                m.access(self.slots,1)

    def enter(self,lane,m):
        if self.broadcast:
            self.slot=2*self.lane[lane]
            self.side=0 if self.rule[lane] else 1
            m.charge(1)  # initialize side flip-flop on the fixed lane port

    def split(self,y,m):
        self.log['splits']+=1
        h=m.branch(y>=M)
        return h,m.sub(y,M) if h else y

    def parts(self,y,m):
        if not self.broadcast:
            return self.split(y,m)
        address=self.slot+self.side  # concatenate family and one-bit side
        self.side ^= 1
        m.charge(1)
        m.access(self.slots,1)
        if m.branch(address in self.scratch,1):
            m.access(self.slots,9)
            h,u=self.scratch[address]
            assert 225*h+u==y  # external check on the call-site routing
            return h,u
        value=self.split(y,m)
        m.access(self.slots,9)
        m.access(self.slots,1)
        self.scratch[address]=value
        return value

    def plan_key(self,y,d,m):
        if self.wire and m.branch(d==M,2):
            return
        z=self.split(y,m)[1] if self.reduced else y
        self.directory.plan(z,d,m)

    def lookup(self,y,d,m):
        self.log['calls']+=1
        if self.reduced:
            h,u=self.parts(y,m)
            if self.wire and m.branch(d==M,2):
                return int(h),u
            q,r=self.directory.lookup(u,d,m)
            if m.branch(h,1):
                m.access(4,4)
                q=m.add(q,self.coeffs[d],(449//d).bit_length())
                self.log['corrections']+=1
            return q,r
        if self.wire and m.branch(d==M,2):
            return self.split(y,m)
        return self.directory.lookup(y,d,m)


class FourStreams(r41.Runner):
    def __init__(self,indices,cache):
        super().__init__(indices,cache)
        for lane,idx in enumerate(indices):
            def query(start,length,m,run=idx.query,port=lane):
                cache.enter(port,m)
                return run(start,length,m)
            idx.query=query


def write_or_check(name,rows,write):
    data=r39.csv_rows(rows)
    path=HERE/name
    if write:
        path.write_text(data,encoding='utf-8')
    elif path.read_text(encoding='utf-8')!=data:
        raise AssertionError(name)


def old_costs():
    rows=[]
    names=('index_bits','query_shared','cache_bits','build_map_bits','query_resident_bits',
           'reusable_after_batch','base_setup','shared_setup','cache_setup','warm_setup',
           'cold_setup','query_stream','repeat_stream','cold_total','peak_with_warm_shared',
           'register_bits','peak_scratch','calls','build_divisions','run_divisions',
           'repeat_divisions','recurrence_entries')
    with (BASE/'costs.csv').open() as file:
        for x in csv.DictReader(file):
            row=dict(generation=41,method=x['method'],cache=x['cache'])
            row.update({key:int(x[key]) for key in names})
            row.update(coeff_bits=0,fanout_bits=0,coeff_build_divisions=0,
                       build_splits=0,query_splits=0,corrections=0)
            rows.append(row)
    return rows


def summaries(keys):
    seq=[k for window in keys for k in window]
    exact=set(seq)
    low={(y%225,d) for y,d in exact}
    return dict(calls=len(seq),y_keys=len(exact),u_keys=len(low),double_keys=len(exact)-len(low),
                remainder_values=len({(y%d,d) for y,d in exact}),
                quotient_values=len({(y//d,d) for y,d in exact}),
                high_calls=sum(y>=225 for y,d in seq),min_y=min(y for y,d in seq),
                max_y=max(y for y,d in seq))


def pareto(rows,axes,flag):
    points=[tuple(r[k] for k in axes) for r in rows]
    distinct=set(points)
    live={p for p in distinct if not any(q!=p and all(y<=x for x,y in zip(p,q)) for q in distinct)}
    for r,p in zip(rows,points):
        r[flag]=int(p in live)


def main(write):
    pairs,generator=r38.workload()
    qr,atlas_setup=r38.wheel(225)
    local=r40.Shared()
    # Independent literal square-root search at every integer in all 1028 actual windows.
    from math import isqrt
    answers=[[r38.oracle(n,a,l,isqrt(n-1)+1) for n,t in r39.PUBLIC] for a,l in pairs]
    with (BASE/'counts.csv').open() as f:
        frozen=list(csv.DictReader(f))
    assert all(v==[int(frozen[j]['N'+str(n)]) for n,t in r39.PUBLIC] for j,v in enumerate(answers))
    assert max(a+l for a,l in pairs)+max(1+isqrt(n-1) for n,t in r39.PUBLIC)==446
    for y in range(450):
        h,u=divmod(y,225)
        for d in DS:
            q,r=divmod(u,d)
            assert (q+(225//d)*h,r)==divmod(y,d)
    rows=old_costs()
    digest=[]
    exact_sets={}
    for name,choice in r41.selections():
        reference=None
        for coordinate in ('raw450','low225'):
            for wire in (False,True):
                for broadcast in ((False,True) if coordinate=='low225' else (False,)):
                    for mode in ('online','known','domain'):
                        idx=r41.indexes(choice,qr,local)
                        m=r38.Meter()
                        cache=Adapter(coordinate,mode,wire,broadcast,idx,m)
                        directory=cache.directory
                        if mode=='known':
                            m.charge(generator)
                            r41.prepare_offline(idx,cache,pairs,m)
                        pre=directory.stats['divisions']
                        build_splits=cache.log['splits']
                        runner=FourStreams(idx,cache)
                        first=runner.stream(pairs,answers)+generator
                        firstdiv=directory.stats['divisions']-pre
                        query_splits=cache.log['splits']-build_splits
                        corrections=cache.log['corrections']
                        keyseq=runner.keys
                        counts=summaries(keyseq)
                        exact={key for window in keyseq for key in window}
                        assert 0<=counts['min_y']<=counts['max_y']<450
                        unseen={(y%225 if coordinate=='low225' else y,d)
                                for y,d in exact if not wire or d!=225}
                        if mode!='domain':
                            assert pre+firstdiv==len(unseen)
                        else:
                            assert pre+firstdiv==0
                        if reference is None:
                            reference=counts
                            digest.append(dict(method=name,**counts))
                            exact_sets[name]=exact
                        assert counts==reference and exact==exact_sets[name]
                        repeat=runner.stream(pairs,answers)+generator
                        assert directory.stats['divisions']==pre+firstdiv
                        rules=any(isinstance(ix,r40.Rules) for ix in idx)
                        index_bits=sum(ix.stored for ix in idx)
                        lane_regs=4*r38.REGISTER_BITS
                        engine=r41.ENGINE+cache.reg_bits
                        stage=max(ix.scratch-r38.REGISTER_BITS for ix in idx)
                        common=atlas_setup+(local.setup if rules else 0)
                        shared=225+(local.stored if rules else 0)
                        setup=sum(ix.setup for ix in idx)
                        aux=directory.bits+cache.coeff_bits
                        query_shared=32 if rules else 0
                        resident=index_bits+query_shared+aux
                        label='/'.join([coordinate,'wire225' if wire else 'table225',
                                        'fanout' if broadcast else 'inline',mode])
                        rows.append(dict(generation=42,method=name,cache=label,
                            index_bits=index_bits,query_shared=query_shared,cache_bits=aux,
                            build_map_bits=directory.builder,query_resident_bits=resident,
                            reusable_after_batch=resident,base_setup=setup,shared_setup=common,
                            cache_setup=m.total,warm_setup=setup+m.total,cold_setup=setup+m.total+common,
                            query_stream=first,repeat_stream=repeat,cold_total=setup+m.total+common+first,
                            peak_with_warm_shared=index_bits+shared+lane_regs+max(stage,engine+aux+directory.builder),
                            register_bits=lane_regs+engine,peak_scratch=lane_regs+max(stage,engine+directory.builder),
                            calls=counts['calls'],build_divisions=pre,run_divisions=firstdiv,repeat_divisions=0,
                            recurrence_entries=directory.stats['recurrence'],coeff_bits=cache.coeff_bits,
                            fanout_bits=cache.reg_bits,coeff_build_divisions=cache.log['divisions'],
                            build_splits=build_splits,query_splits=query_splits,corrections=corrections))
    for flag,axes in [('pareto_cold',('query_resident_bits','cold_setup','query_stream')),
                      ('pareto_warm',('query_resident_bits','warm_setup','query_stream')),
                      ('pareto_repeat',('query_resident_bits','cold_total','repeat_stream'))]:
        pareto(rows,axes,flag)
    validate_names=('full-P','fold-P','flat','group','paired','mixed')
    union=set().union(*(exact_sets[k] for k in validate_names))
    details=[]
    for y,d in sorted(union):
        h,u=divmod(y,225)
        details.append(dict(endpoint=y,modulus=d,h=h,u=u,base_q=u//d,quotient=y//d,
                            remainder=y%d,**{k:int((y,d) in exact_sets[k]) for k in OWNERS}))
    write_or_check('keys.csv',digest,write)
    write_or_check('keysets.csv',details,write)
    write_or_check('costs.csv',rows,write)
    print('Verified 1,028 direct answers, 360 new combinations twice, 120 archived baselines and 1,800 correction identities.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true',help='regenerate CSV outputs')
    main(parser.parse_args().write)
