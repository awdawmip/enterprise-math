# Reconstruct exact raw output text using observed pair counters and independently
# computed mass/visit counts. This does not rerun the signature search.
from pathlib import Path
import json,hashlib
exec(Path('verify_q19_complete.py').read_text().split('fields=')[0])
source=json.loads(Path('q19_13_6_observed_pairs.json').read_text())
q13=suffix(13,3);build=np.zeros(C+1,dtype=np.int64);build[169*13:]=q13[0,13]
bc=q13.cumsum(axis=2);bv=int(bc[0,13,-1]+bc[0,:13,-13].sum())
def fmt_hist(h,label='HIST'):
    return label+''.join(f' {i}:{int(v)}' for i,v in enumerate(h) if v)+'\n'
def stats(kind,a,b,h,v,pair,window):
    return f'{kind} {a} {b} base {int(h.sum())} visits {v} quotient_pairs {pair} window_pairs {window} budget_hits 0 full_matches 0\n'+fmt_hist(h)
common=f'BUILD Q 13 base {int(build.sum())} visits {bv}\n'+fmt_hist(build,'BUILD_HIST')+f'JOBS {len(jobs)}\n'+stats('SHALLOW',0,0,shallow,sv,84,0)
wp=f'WEIGHTED_PLAN outer 0 1000 work {len(work)} chunks {len(chunks)} expected {sum(c[2] for c in chunks)+int(refine.sum())} limit 2000000\n'+stats('REFINE_PREFIX',0,1000,refine,rv,0,0)+''.join(f'PLAN {i} {lo} {hi} {n}\n' for i,(lo,hi,n) in enumerate(chunks))
ranges={'tail.txt':(19000,19487),'midtail.txt':(10000,19000),'mid.txt':(2000,10000),'midlow.txt':(1000,2000),'w0_10.txt':(0,10),'w10_30.txt':(10,30),'w30_45.txt':(30,45)}
for file,(lo,hi) in ranges.items():
    weighted=file.startswith('w');s=common+(wp if weighted else '')
    it=list(range(lo,hi,1 if weighted else 64));assert len(it)==len(source[file])
    for i,(p,w) in zip(it,source[file]):
        if weighted:
            a,b,_=chunks[i];h,v=expected(j for j,_ in work[a:b]);s+=stats('WEIGHTED_CHUNK',i,i+1,h,v,p,w)
        else:
            j=min(hi,i+64);h,v=expected(jobs[i:j]);s+=stats('CHUNK',i,j,h,v,p,w)
    s+=('WEIGHTED_COMPLETE' if weighted else 'COMPLETE')+f' {lo} {hi}\n'
    if Path(file).exists():assert s.encode()==Path(file).read_bytes(),file
    else:Path(file).write_bytes(s.encode())
    print(file,hashlib.sha256(s.encode()).hexdigest())
