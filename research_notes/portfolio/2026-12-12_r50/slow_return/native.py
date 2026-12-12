"""Full-61 fixed-case comparison. Requires the two pinned ZIPs. Writes only stdout."""
from pathlib import Path
import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256,sha1
import gzip
import importlib.util
from itertools import product
import json
import sys
from tempfile import TemporaryDirectory
import zipfile

if not __debug__:
    raise RuntimeError('Assertions required')
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
QUEUE=ROOT/'research_notes/portable_direct/20261118_fair_queue_6b0fba'
SOURCE=ROOT/'research_notes/directed_recovery/20260926_C6438C'
N=12972963
BASE=(1,8648641,8646562,2473303,7366549,4322242,779740,7246162,
      10146802,11330773,4290901,7176892,4704037,12575587,8749762,3838075)
PLAN='13e5b268b7ffd7c24d927d532af4f95112444994efea12db4ad206d83b03e22a'
RP='c1547e8d87aedcf5549af23d50200b23bbbfdf4641e6d1accdb37da717161b73'
AUDIT='df9808c2bee3365d46e3f1c2b674245115cad457711c37a1c7ee1b2e88124e78'
LATEST='2bd3e8dd5307895657ab32ce85e6bb24cd4dde973a8caad8295e7bfa7d1043bc'


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def module(p,pin):
    assert digest(p)==pin,p
    spec=importlib.util.spec_from_file_location('prior_'+p.stem,p)
    v=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(v)
    return v


def extract(path,sub,pin,size):
    assert path.stat().st_size==size and digest(path)==pin
    with zipfile.ZipFile(path) as z:
        assert all((sub/p).resolve().is_relative_to(sub) for p in z.namelist())
        z.extractall(sub)


def bind(temp,rp,audit):
    assert digest(HERE/'plan.md')==PLAN
    rr=temp/'rp'
    aa=temp/'audit'
    extract(rp,rr,RP,85191935)
    extract(audit,aa,AUDIT,95202)
    stage=rr/'RP14_Run'
    for name,n,expected in [('PARENT_RUNTIME_PINS.json',1010,'4ee3bdd5611b2fa4586724cf00589165f4f5051f6e2ed23cf60691b66d9ea26a'),
                            ('MANIFEST.json',150,'4f241bc3ca5c762ce88dff846562f4a10b60af14208c23dcffb09117093626df')]:
        path=stage/'rp15_fused'/name
        assert digest(path)==expected
        entries=json.loads(path.read_bytes())
        assert len(entries)==n
        for rel,h in entries.items():
            q=(stage/rel).resolve()
            assert q.is_relative_to(stage) and digest(q)==h
    manifest=json.loads((aa/'MANIFEST.json').read_bytes())['files']
    assert len(manifest)==8
    for rel,z in manifest.items():
        raw=(aa/rel).read_bytes()
        assert len(raw)==z['bytes'] and sha256(raw).hexdigest()==z['sha256']
        assert sha1(b'blob '+str(len(raw)).encode()+b'\x00'+raw).hexdigest()==z['git_blob']
    top=module(QUEUE/'hundredthirtyfirst/slow_check.py',LATEST)
    lib=module(QUEUE/'eighteenth/return_defect_check.py',top.HELPER_SHA)
    assert digest(SOURCE/'optimization/streaming/lazy_streaming.py')==top.STREAM_SHA
    raw=gzip.decompress((SOURCE/'direct_word_integration/DIRECT_WORD_INTEGRATION_RESULTS.json.gz').read_bytes())
    assert sha256(raw).hexdigest()==top.BANK_SHA
    rec=json.loads(raw)['compiled_error_certificate']
    eps={r['m']:F(r['phase_operator_error_bound']) for r in rec['phase_occurrence_rows']}
    assert eps=={2:0,3:F(1,8),4:F(1,4)} and sum((5-k)*v for k,v in eps.items())==F(1,2)
    cls,_,calls,bank,rd,vendor=lib.imports(ROOT,stage,aa)
    assert vendor['git_blob']==top.VENDOR_BLOB
    return top,lib,cls,calls,bank,rd


def table(lib,rd,program):
    result={}
    cost=Counter()
    for s in range(1,5):
        for h in product((0,1),repeat=s):
            op=rd.Ops()
            n=1<<s
            words=lib.bind_word(rd,op,program,h)
            v=[rd.alpha(op,words,x) for x in range(n)]
            assert all(op.dot(w,w)==1 for w in v)
            d={}
            for r in range(1,n):
                j=rd.carry(op,words,r,rd.eye())
                assert j==sum(op.dot(v[x+r],v[x]) for x in range(n-r))
                assert 2*(n-r)+2*j>=0
                d[r]=j
                cost['carry_queries']+=1
                cost['direct_products']+=n-r
            result[h]=d
            c=lib.cost(op)
            for k,z in c.items():
                if k.startswith('peak'):
                    cost[k]=max(cost[k],z)
                if k in ('expression_requests','kernel_calls','unique_graphs_and_use_record_bytes'):
                    cost[k]+=z
            cost['prefix_words']+=1
    return result,cost


def fixture(api,a,lag):
    top,lib,cls,calls,bank,rd=api
    first=len(calls)
    pr=cls(N,a,4,bank,61)
    init=len(calls)-first
    probe=len(calls)
    rs={}
    cols=0
    for s in range(1,5):
        rs[s]=[]
        for r in range(1,1<<s):
            ok,proof=lib.certify(pr,s,r)
            cols+=len(proof)
            if ok:
                rs[s].append(r)
    rest=len(calls)
    d=min(rs[4],default=16)
    leaves,cost,peak=top.native_tree(lib,pr)
    cost.update(peak,probe_columns=cols,admit_records=init,probe_records=rest-probe,tree_records=len(calls)-rest)
    costs=Counter()
    for table0 in pr.lazy_factory.tables.values():
        costs.update(table0.stats)
    assert costs['column_requests']==costs['computed_columns']+costs['cache_hits']
    cost['lazy_tables']=costs
    if lag is None:
        lag=table(lib,rd,pr)
    for s in range(1,5):
        n=1<<s
        assert rs[s]==[r for r in range(1,n) if (r*(16//n))%d==0]
        for h in product((0,1),repeat=s):
            p=sum(v for w,v in leaves.items() if w[:s]==h)
            assert p==F(1,n)+F(2,n*n)*sum(lag[0][h][r] for r in rs[s])
    x=[leaves.get(tuple((k>>j)&1 for j in range(4)),F(0)) for k in range(16)]
    assert sum(x)==1
    return dict(a=a,d=d,rs=rs,law=list(map(str,x)),cost=cost),lag


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--rp',type=Path,required=True)
    ap.add_argument('--audit',type=Path,required=True)
    opt=ap.parse_args()
    with TemporaryDirectory() as temp:
        api=bind(Path(temp).resolve(),opt.rp,opt.audit)
        first=len(api[3])
        lag=None
        records=[]
        for a in BASE:
            z,lag=fixture(api,a,lag)
            records.append(z)
            print('checked',a,z['d'],len(api[3]),file=sys.stderr,flush=True)
        assert sorted(z['d'] for z in records)==list(range(1,17))
        results=dict(rp_sha256=RP,audit_sha256=AUDIT,N=N,plan=PLAN,prior_bank=api[0].BANK_SHA,
                     initial_records=first,feedback=lag[1],cases=records,final_records=len(api[3]))
        print(json.dumps(results,separators=(',',':'),sort_keys=True))


if __name__=='__main__':
    main()
