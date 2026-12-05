"""Exact bit costs for common-radix-15 endpoint division, using the published R42 drivers."""
import argparse
import copy
import csv
import gzip
import importlib.util
import os
from collections import Counter
from hashlib import sha256
from math import isqrt
from pathlib import Path

HERE=Path(__file__).resolve().parent
choices=[HERE.parents[1]/name/'factor' for name in ('2026-12-05_r42','portfolio-r42')]
if os.environ.get('R42_FACTOR_DIR'):
    choices.insert(0,Path(os.environ['R42_FACTOR_DIR']))
BASE=next((p for p in choices if (p/'experiment.py').is_file()),None)
if BASE is None:
    raise SystemExit('Set R42_FACTOR_DIR to the published R42 factor directory.')
for file,expected in [('experiment.py','0bd4144859852c4e08aeb8c0ae988411d495734e2cd5ad5aad72f53d220952e9'),
                      ('costs.csv','b12bcb2b3291eb3b75dea4fa1d0118d5750cf7a616b549c4245177285efb5add')]:
    if sha256((BASE/file).read_bytes()).hexdigest()!=expected:
        raise SystemExit(f'R42 published dependency differs: {file}')
spec=importlib.util.spec_from_file_location('r42_factor',BASE/'experiment.py')
r42=importlib.util.module_from_spec(spec)
spec.loader.exec_module(r42)
r41,r40,r39,r38=r42.r41,r42.r40,r42.r39,r42.r38
SMALL=(3,5,15)
OWNERS=r42.OWNERS


def digits(y,m):
    a,z=divmod(y,16)  # both are bit slices
    t=m.add(a,z,6)
    if m.branch(t>=30,6):
        m.charge(6)
        return m.add(a,2,5),t-30
    if m.branch(t>=15,5):
        m.charge(5)
        return m.add(a,1,5),t-15
    return a,t


def check_root(y,v,w,m):
    m.charge(9)  # 16v-v
    value=m.add((v<<4)-v,w)
    if not (m.branch(w<15,4) and m.branch(value==y,9)):
        raise ValueError('invalid radix-15 split')


class Root:
    def __init__(self,kind,policy,m):
        self.kind=kind
        self.policy=policy
        self.table={}
        self.bits=self.scratch=0
        self.stats=Counter()
        if kind!='table':
            return
        self.bits=4050+(450 if policy=='online' else 0)
        self.scratch=450 if policy=='known' else 0
        if policy=='domain':
            v=w=0
            for y in range(450):
                check_root(y,v,w,m)
                m.access(450,9)
                self.table[y]=(v,w)
                self.stats['recurrence']+=1
                if y<449:
                    w=m.add(w,1,4)
                    if m.branch(w==15,4):
                        w=0
                        v=m.add(v,1,5)
        else:
            for _ in range(450):
                m.access(450,1)

    def run(self,y,m,plan=False):
        self.stats['requests']+=1
        if self.kind=='restore':
            return r40.div_small(y,15,m,self.stats)
        if self.kind=='digits':
            self.stats['digit_calls']+=1
            return digits(y,m)
        if self.policy=='online' or plan:
            m.access(450,1)
            if not m.branch(y in self.table,1):
                self.stats['digit_calls']+=1
                value=digits(y,m)
                check_root(y,*value,m)
                m.access(450,9)
                m.access(450,1)
                self.table[y]=value
                return value
        m.access(450,9)
        return self.table[y]


def verify_secondary(v,s,q,b,m):
    x=0
    for j in range(4):
        if m.branch((s>>j)&1,1):
            x=m.add(x,q<<j,5)
    x=m.add(x,b,5)
    if not (m.branch(b<s,4) and m.branch(x==v,5)):
        raise ValueError('invalid secondary divmod')


def narrow_div(v,s,m):
    q=0
    for j in reversed(range((29//s).bit_length())):
        ok=m.branch((v>>j)>=s,5)
        m.charge(1)
        if ok:
            m.charge(5)
            v-=s<<j
            q|=1<<j
    return q,v


class Secondary:
    def __init__(self,kind,policy,m):
        self.kind=kind
        self.policy=policy
        self.tab={s:{} for s in SMALL}
        self.stats=Counter()
        self.width={s:(29//s).bit_length()+((s-1) if kind=='raw' else (15*s-1)).bit_length() for s in SMALL}
        self.bits=30*sum(self.width.values())+(90 if policy=='online' else 0)
        self.scratch=90 if policy=='known' else 0
        for s in SMALL:
            if policy=='domain':
                q=b=0
                for v in range(30):
                    self.write(v,s,q,b,m)
                    self.stats['recurrence']+=1
                    if v<29:
                        b=m.add(b,1,s.bit_length())
                        if m.branch(b==s,s.bit_length()):
                            b=0
                            q=m.add(q,1,(29//s).bit_length())
            else:
                for _ in range(30):
                    self.io(s,1,m)

    @staticmethod
    def io(s,width,m):
        # The physical bank uses the same two tag wires as the public d=15s.
        m.charge(2+5+width)

    def write(self,v,s,q,b,m):
        verify_secondary(v,s,q,b,m)
        z=b
        if self.kind=='scaled':
            width=(15*s-1).bit_length()
            m.charge(width)   # (b<<4)-b
            z=(b<<4)-b
            # z + b <= 16(s-1) fits in width bits for all three banks.
            if not m.branch(m.add(z,b,width)==b<<4,width):
                raise ValueError('invalid scaled remainder')
        self.io(s,self.width[s],m)
        self.tab[s][v]=(q,z)
        return q,z

    def load(self,v,s,m,plan=False):
        if self.policy=='online' or plan:
            self.io(s,1,m)
            if not m.branch(v in self.tab[s],1):
                q,b=narrow_div(v,s,m)
                self.stats['divisions']+=1
                value=self.write(v,s,q,b,m)
                self.io(s,1,m)
                return value
            if plan:
                return None  # all needed build work for this cell is finished
        self.io(s,self.width[s],m)
        return self.tab[s][v]


class Radix:
    mode='radix15'
    begin=r42.Adapter.begin
    enter=r42.Adapter.enter
    seal=r42.Adapter.seal
    stream_header=r42.Adapter.stream_header

    def __init__(self,k,policy,encoding,broadcast,idx,m):
        self.root=Root(k,policy,m)
        self.sec=Secondary(encoding,policy,m)
        self.encoding=encoding
        self.broadcast=broadcast
        self.stats=Counter()
        self.smap={}
        for expected,d in zip((1,3,5,15),r41.DS):
            s,r=r41.fill(d,15,m,self.stats)
            if not (m.branch(r==0,4) and m.branch(s==expected,4)):
                raise ValueError('invalid scaled denominator')
            m.access(4,4)
            self.smap[d]=s
        origins=[]
        self.rule=[]
        self.lane=[]
        for i,x in enumerate(idx):
            rule=isinstance(x,r40.Rules)
            shifted=x.mode=='paired' if rule else x.folded
            origin=i if shifted else -1
            if origin not in origins:
                origins.append(origin)
            self.lane.append(origins.index(origin))
            self.rule.append(rule)
        self.slots=2*len(origins)
        self.reg_bits=10*self.slots+1 if broadcast else 0

    def plan_key(self,y,d,m):
        m.access(4,4)
        s=self.smap[d]
        identity=m.branch(s==1,4)
        if identity and self.root.kind!='table':
            return
        v,w=self.root.run(y,m,plan=True)
        if not identity:
            self.sec.load(v,s,m,plan=True)

    def parts(self,y,m):
        if not self.broadcast:
            return self.root.run(y,m)
        at=self.slot+self.side
        self.side^=1
        m.charge(1)
        m.access(self.slots,1)
        if m.branch(at in self.scratch,1):
            m.access(self.slots,9)
            v,w=self.scratch[at]
            assert 15*v+w==y
            return v,w
        value=self.root.run(y,m)
        m.access(self.slots,9)
        m.access(self.slots,1)
        self.scratch[at]=value
        return value

    def lookup(self,y,d,m):
        v,w=self.parts(y,m)
        m.access(4,4)
        s=self.smap[d]
        if m.branch(s==1,4):
            return v,w
        q,z=self.sec.load(v,s,m)
        width=(d-1).bit_length()
        if self.encoding=='raw':
            m.charge(width)
            z=(z<<4)-z
            self.stats['run_products']+=1
        self.stats['rejoins']+=1
        return q,m.add(z,w,width)


def trace(keys):
    sequence=[k for window in keys for k in window]
    exact=set(sequence)
    sec={(y//15,d//15) for y,d in exact}
    counts=Counter((y//15,d//15) for y,d in exact)
    return exact,dict(calls=len(sequence),y_d_keys=len(exact),root_y_keys=len({y for y,d in exact}),
                      secondary_keys=len(sec),multiple_w_keys=sum(cnt>1 for cnt in counts.values()),
                      window_root_keys=sum(len({y for y,d in w}) for w in keys),
                      min_y=min(y for y,d in exact),max_y=max(y for y,d in exact))


def dump(filename,rows,write):
    s=r39.csv_rows(rows).encode()
    p=HERE/filename
    if write:
        p.write_bytes(gzip.compress(s,mtime=0) if p.suffix=='.gz' else s)
    else:
        actual=p.read_bytes()
        assert (gzip.decompress(actual) if p.suffix=='.gz' else actual)==s,filename


def prior():
    with (BASE/'costs.csv').open() as f:
        data=list(csv.DictReader(f))
    keep=('generation','method','cache','query_resident_bits','cold_setup','warm_setup',
          'query_stream','repeat_stream','cold_total','peak_with_warm_shared','peak_scratch',
          'base_setup','shared_setup','cache_setup','cache_bits','build_map_bits','register_bits',
          'reusable_after_batch','calls')
    return [{k:(x[k] if k in ('method','cache') else int(x[k])) for k in keep} for x in data]


def main(write):
    rows=prior()
    prior_count=len(rows)
    extras=('root_bits','secondary_bits','fanout_bits','root_build_requests','root_query_requests',
            'root_build_divisions','root_query_divisions','root_build_digits','root_query_digits',
            'root_domain_entries','sec_build_divisions','sec_query_divisions','sec_domain_entries',
            'run_products','rejoins')
    for row in rows:
        row.update({k:'' for k in extras})
    pairs,generator=r38.workload()
    qr,atlas=r38.wheel(225)
    local=r40.Shared()
    answers=[[r38.oracle(n,a,l,isqrt(n-1)+1) for n,t in r39.PUBLIC] for a,l in pairs]
    with (r42.r41.ROOT/'counts.csv').open() as f:
        previous=list(csv.DictReader(f))
    assert all(ans==[int(previous[j]['N'+str(n)]) for n,t in r39.PUBLIC] for j,ans in enumerate(answers))
    for y in range(450):
        v,w=digits(y,r38.Meter())
        assert (v,w)==divmod(y,15)
        for s in (1,*SMALL):
            q,b=narrow_div(v,s,r38.Meter())
            assert (q,(b<<4)-b+w)==divmod(y,15*s)
    keyrows=[]
    owner_keys={}
    for name,specification in r41.selections():
        idx0=r41.indexes(specification,qr,local)
        # The four kernels contain only immutable indexes plus per-stream headers/counters.
        # Each new Runner attaches its own callbacks, so give each independent index wrappers.
        index_bits=sum(i.stored for i in idx0)
        base_setup=sum(i.setup for i in idx0)
        rules=any(isinstance(i,r40.Rules) for i in idx0)
        common=atlas+(local.setup if rules else 0)
        shared=225+(local.stored if rules else 0)
        stage=max(i.scratch-r38.REGISTER_BITS for i in idx0)
        for kind in ('restore','digits','table'):
            for policy in ('online','known','domain'):
                for encoding in ('raw','scaled'):
                    for fan in (False,True):
                        idx=copy.deepcopy(idx0)
                        m=r38.Meter()
                        adapter=Radix(kind,policy,encoding,fan,idx,m)
                        root,sec=adapter.root,adapter.sec
                        if policy=='known':
                            m.charge(generator)
                            r41.prepare_offline(idx,adapter,pairs,m)
                        rb,sb=root.stats.copy(),sec.stats.copy()
                        runner=r42.FourStreams(idx,adapter)
                        first=runner.stream(pairs,answers)+generator
                        rf,sf=root.stats.copy(),sec.stats.copy()
                        products=adapter.stats['run_products']
                        joins=adapter.stats['rejoins']
                        exact,summary=trace(runner.keys)
                        if name not in owner_keys:
                            owner_keys[name]=exact
                            keyrows.append(dict(method=name,**summary))
                        assert exact==owner_keys[name]
                        repeat=runner.stream(pairs,answers)+generator
                        assert sec.stats['divisions']==sf['divisions']
                        assert rf['requests']-rb['requests']==root.stats['requests']-rf['requests']
                        expected_cells={(y//15,d//15) for y,d in exact if d!=15}
                        if policy!='domain':
                            assert sf['divisions']==len(expected_cells)
                            if kind=='table':
                                assert rf['digit_calls']==summary['root_y_keys']
                        aux=16+root.bits+sec.bits
                        build_map=root.scratch+sec.scratch
                        regs=4*r38.REGISTER_BITS
                        engine=r41.ENGINE+adapter.reg_bits
                        total=index_bits+(32 if rules else 0)+aux
                        label='/'.join((kind,policy,encoding,'fanout' if fan else 'inline'))
                        row=dict(generation=43,method=name,cache=label,query_resident_bits=total,
                            cold_setup=base_setup+common+m.total,warm_setup=base_setup+m.total,
                            query_stream=first,repeat_stream=repeat,cold_total=base_setup+common+m.total+first,
                            peak_with_warm_shared=index_bits+shared+regs+max(stage,engine+aux+build_map),
                            peak_scratch=regs+max(stage,engine+build_map),base_setup=base_setup,
                            shared_setup=common,cache_setup=m.total,cache_bits=aux,build_map_bits=build_map,
                            register_bits=regs+engine,reusable_after_batch=total,calls=summary['calls'],
                            root_bits=root.bits,secondary_bits=sec.bits,fanout_bits=adapter.reg_bits,
                            root_build_requests=rb['requests'],root_query_requests=rf['requests']-rb['requests'],
                            root_build_divisions=rb['divisions'],root_query_divisions=rf['divisions']-rb['divisions'],
                            root_build_digits=rb['digit_calls'],root_query_digits=rf['digit_calls']-rb['digit_calls'],
                            root_domain_entries=rb['recurrence'],sec_build_divisions=sb['divisions'],
                            sec_query_divisions=sf['divisions']-sb['divisions'],sec_domain_entries=sb['recurrence'],
                            run_products=products,rejoins=joins)
                        rows.append(row)
    for flag,axes in [('pareto_cold',('query_resident_bits','cold_setup','query_stream')),
                      ('pareto_warm',('query_resident_bits','warm_setup','query_stream')),
                      ('pareto_repeat',('query_resident_bits','cold_total','repeat_stream'))]:
        r42.pareto(rows,axes,flag)
    union=set().union(*(owner_keys[k] for k in OWNERS))
    details=[]
    for y,d in sorted(union):
        v,w=divmod(y,15)
        s=d//15
        q,b=divmod(v,s)
        details.append(dict(endpoint=y,modulus=d,v=v,w=w,s=s,q=q,b=b,remainder=15*b+w,
                            **{k:int((y,d) in owner_keys[k]) for k in OWNERS}))
    dump('keys.csv',keyrows,write)
    dump('keysets.csv.gz',details,write)
    dump('costs.csv.gz',rows,write)
    axes=('generation','method','cache','query_resident_bits','cold_setup','warm_setup',
          'query_stream','repeat_stream','cold_total','pareto_cold','pareto_warm','pareto_repeat')
    dump('frontier.csv',[{k:r[k] for k in axes} for r in rows if any(r[k] for k in axes[-3:])],write)
    print(f'{len(answers)*4} direct answers. {len(rows)-prior_count} new combinations twice, '
          f'{prior_count} published controls, {len(details)} actual endpoint/modulus keys.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write',action='store_true')
    main(p.parse_args().write)
