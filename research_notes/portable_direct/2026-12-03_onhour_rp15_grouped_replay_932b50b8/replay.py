"""RP15 grouped bit-plane ledger, bounded native replay; no external phase."""
import sys, pathlib, time, hashlib, json, gzip, bisect, statistics
from fractions import Fraction as F
from collections import Counter
ROOT=pathlib.Path(__file__).resolve().parent/'frozen'/'RP14_Run'
sys.path.insert(0,str(ROOT))
from rp15_fused.restore_verify import hashes
from rp15_fused.run import build,make,PLAN,CALLS,encode,load,make_program,Tape,DemandDriver,DemandFactory
from rp15_fused.engine import FusedBudget,field_mass
from rp11_closed.engine import Row,canonical,maxbits,pow2
from rp14_budget.engine import sqrt_ticks

# Same exact diagonal BRC observer. Group the signed bit planes by the original
# ascending cap grid. Magnitudes are legal only in these same-sign C/J pairings.
def ledger(rep, rows, caps):
    dc=[0]*len(caps);dj=[0]*len(caps); events=0;nonzero=0;bits=0
    for w,x,absn,b,offset in rows:
        for weight,v in zip(rep.weights,absn):
            if not v:continue
            nonzero+=1;bits+=v.bit_length()
            # Each set bit is assigned to its first visible cap. Aggregate all
            # bits in the same cap bucket without scanning zero components.
            q=0
            first=bisect.bisect_left(caps,b-v.bit_length()+1)
            for j in range(first,len(caps)):
                s=max(0,b-caps[j]);p=(v>>s)<<s
                if p!=q:
                    d=p-q;dc[j]+=(weight*d*(p+q))<<offset
                    dj[j]+=(weight*v*d)<<offset;events+=1;q=p
                if s==0:break
    for j in range(1,len(caps)):
        dc[j]+=dc[j-1];dj[j]+=dj[j-1]
    return tuple(zip(dc,dj)),dict(events=events,nonzero=nonzero,component_bits=bits)

# Generate a separate candidate method from the byte-verified frozen engine;
# only the C/J loop is replaced. Keep all control, materialization, exact
# certificate checks, candidate order, debit and counters other than scan metrics.
def variant():
    import inspect,textwrap
    source=textwrap.dedent(inspect.getsource(FusedBudget.finish_budget))
    a=source.index('            cn=jn=0;pending=[]') if '            cn=jn=0;pending=[]' in source else source.index('        cn=jn=0;pending=[]')
    b=source.index('C=F(cn)*scale;',a);b=source.rfind('\n',a,b)+1
    indent=source[a:source.index('cn=jn',a)]
    block=indent+'''cn,jn=aggregate[cap_index];pending=None\n'''
    source=source[:a]+block+source[b:]
    source=source.replace('for K in self.caps:', '''aggregate,work=ledger(self.replica,rows,self.caps)
    self.performance.update(work)
    for cap_index,K in enumerate(self.caps):''')
    # Pending None now means either exact shortcut or delayed materialization.
    source=source.replace('if pending is None:out=raw','''if largest<=K:out=raw
            else:
                out={w:(x if b<=K else canonical(tuple((-v if n<0 else v) for n,v in zip(x.n,(v>>max(0,b-K) for v in absn))),x.e+max(0,b-K))) for w,x,absn,b,offset in rows}
                self.performance['materialized_selected_rows']+=sum(b>K for _,_,_,b,_ in rows)''')
    old='''            else:
                out={w:(x if n is None else canonical(n,x.e+s)) for w,x,n,s in pending}
                self.performance['materialized_selected_rows']+=sum(n is not None for _,_,n,_ in pending)'''
    assert old in source,source
    source=source.replace(old,'')
    ns=globals().copy();exec(compile(source,'<RP15-grouped-bitplane>','exec'),ns)
    return type('GroupedBudget',(FusedBudget,),{'finish_budget':ns['finish_budget']}),source

def main():
    t=time.perf_counter();hc=hashes();cb,rep,setup=build();cls,source=variant();(ROOT.parent.parent/'generated_method.py').write_text(source)
    packets=load(ROOT/'rp15_fused/evidence/MICRO_REAL_FIELDS.json.gz');cases={tuple(p['case']) for p in packets}
    engines={c:(make(c,'fused',cb,rep),cls(make_program(c,cb),cb,rep,F(1,100),'carry')) for c in cases}
    rows=[];tot=Counter();checks=0
    for p in packets:
        h=tuple(p['h']);raw={int(w):Row(tuple(x[0]),x[1]) for w,x in p['raw'].items()};left=p['remaining'];A=F(p['A']);e,v=engines[tuple(p['case'])]
        got=e.finish_budget(h,raw,left,A);new=v.finish_budget(h,raw,left,A)
        assert got==new and encode(got[2])==p['certificate'],(p['case'],h)
        # Check every candidate observer C,J independently through original replica
        # norm/inner and toward (not ordinary trigonometric or external model).
        from rp11_closed.engine import toward
        base=min(x.e for x in raw.values());scale=pow2(2*base)
        rr=[(w,x,tuple(abs(z) for z in x.n),maxbits(x.n),2*(x.e-base)) for w,x in raw.items()]
        agg,work=ledger(rep,rr,e.caps)
        for K,(cn,jn) in zip(e.caps,agg):
            y={w:toward(x,K) for w,x in raw.items()}
            assert F(cn)*scale==sum((rep.norm(q) for q in y.values()),F())
            assert F(jn)*scale==sum((rep.inner(x,y[w]) for w,x in raw.items()),F());checks+=1
        rows.append((h,raw,left,A,tuple(p['case'])))
    # Same 98 fields, paired timing including ledger creation and materialization;
    # no claim that the historical sample is independent or whole-solver speedup.
    timings=[]
    for repeat in range(3):
        for k in ([0,1] if repeat%2==0 else [1,0]):
            before=time.perf_counter_ns()
            for h,raw,left,A,c in rows:engines[c][k].finish_budget(h,raw,left,A)
            timings.append({'repeat':repeat,'variant':['fused','grouped'][k],'ns':time.perf_counter_ns()-before})
    result=dict(status='PASS',manifest_counts=hc,actual_bank_core_calls=setup['actual_core_calls'],total_core_calls=len(CALLS),fields=len(rows),candidate_scores=checks,complete_original_certificate_matches=len(rows),timings=timings,baseline_counts={str(c):dict(e.performance) for c,(e,v) in engines.items()},grouped_counts={str(c):dict(v.performance) for c,(e,v) in engines.items()},seconds=time.perf_counter()-t,scope='frozen actual BRC bank; 98 original raw fields; all 11 candidate C/J; complete selected outputs, candidate histories and debit; not whole-law or RNG replay')
    print(json.dumps(result,ensure_ascii=False,indent=2));(ROOT.parent.parent/'result.json').write_text(json.dumps(result,indent=2))
if __name__=='__main__':main()
