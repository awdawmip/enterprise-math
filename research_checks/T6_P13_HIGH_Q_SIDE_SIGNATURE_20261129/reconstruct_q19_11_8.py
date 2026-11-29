# Reconstruct exact observed text from counters and independent DP; not a rerun.
from pathlib import Path
import json,hashlib
exec(Path('verify_q19_11_8.py').read_text().split('fields=')[0])
source=json.loads(Path('q19_11_8_observed_pairs.json').read_text())
q11=suffix(11,3);build=np.zeros(C+1,dtype=np.int64);build[169*11:]=q11[0,11]
bc=q11.cumsum(axis=2);bv=int(bc[0,11,-1]+bc[0,:11,-13].sum())
def fmt_hist(h,label='HIST'):
    return label+''.join(f' {i}:{int(v)}' for i,v in enumerate(h) if v)+'\n'
def stats(kind,a,b,h,v,pair,window):
    return f'{kind} {a} {b} base {int(h.sum())} visits {v} quotient_pairs {pair} window_pairs {window} budget_hits 0 full_matches 0\n'+fmt_hist(h)
common=f'BUILD Q 11 base {int(build.sum())} visits {bv}\n'+fmt_hist(build,'BUILD_HIST')+f'JOBS {len(jobs)}\n'+stats('SHALLOW',0,0,shallow,sv,*source['shallow'])
wp=f'WEIGHTED_PLAN outer 0 {len(jobs)} work {len(work)} chunks {len(chunks)} expected {sum(c[2] for c in chunks)+int(refine.sum())} limit 2000000\n'+stats('REFINE_PREFIX',0,len(jobs),refine,rv,*source['refine'])+''.join(f'PLAN {i} {lo} {hi} {n}\n' for i,(lo,hi,n) in enumerate(chunks))
for file,rec in source['files'].items():
    lo,hi=rec['lo'],rec['hi'];s=common+wp;assert len(rec['pairs'])==hi-lo
    for i,(p,w) in zip(range(lo,hi),rec['pairs']):
        a,b,_=chunks[i];h,v=expected(j for j,_ in work[a:b]);s+=stats('WEIGHTED_CHUNK',i,i+1,h,v,p,w)
    if rec['complete']:s+=f'WEIGHTED_COMPLETE {lo} {hi}\n'
    assert hashlib.sha256(s.encode()).hexdigest()==rec['sha256'],file
    if Path(file).exists():assert s.encode()==Path(file).read_bytes(),file
    else:Path(file).write_bytes(s.encode())
    print(file,rec['sha256'])
