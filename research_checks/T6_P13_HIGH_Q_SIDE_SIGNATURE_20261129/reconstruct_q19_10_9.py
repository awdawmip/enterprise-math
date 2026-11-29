# Rebuild only deterministically derivable histograms/plans, not search observations.
from pathlib import Path
import hashlib,json
src=Path('verify_q19_10_9.py').read_text()
exec(src.split('bh=np.zeros(C+1')[0])
data=json.loads(Path('observed.json').read_text())
def histline(h):return 'HIST'+''.join(f' {i}:{int(v)}' for i,v in enumerate(h) if v)
for file,record in data.items():
    out=[]
    for line in record['lines']:
        out.append(line)
        if line.startswith('BUILD_SHARD '):
            _,sh,lo,hi,*_=line.split();h=np.zeros(C+1,dtype=np.int64);range_hist(0,10,R10,int(lo),int(hi),h);out.append(histline(h))
        elif line.startswith('SHALLOW '):out.append(histline(shallow))
        elif line.startswith('REFINE_PREFIX '):
            out.append(histline(refine));out.extend(f'PLAN {k} {lo} {hi} {n}' for k,(lo,hi,n) in enumerate(chunks))
        elif line.startswith('WEIGHTED_CHUNK '):
            _,a,b,*_=line.split();lo,hi,n=chunks[int(a)];h,v=expected(j for j,_ in work[lo:hi]);out.append(histline(h))
    raw=('\n'.join(out)+'\n').encode();assert hashlib.sha256(raw).hexdigest()==record['sha256'],file
    if Path(file).exists():assert Path(file).read_bytes()==raw
    else:Path(file).write_bytes(raw)
    print('EXACT_RECONSTRUCTION',file,len(raw))
