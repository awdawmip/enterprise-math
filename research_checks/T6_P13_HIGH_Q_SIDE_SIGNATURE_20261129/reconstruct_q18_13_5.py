from pathlib import Path
import json,hashlib
src=Path('verify_q18_13_5.py').read_text()
exec(src.split("for file in ['q18_0_20.txt'")[0])
def histline(h,prefix='HIST'):return prefix+''.join(f' {i}:{int(v)}' for i,v in enumerate(h) if v)
for file,record in json.loads(Path('q18_13_5_observed.json').read_text()).items():
    out=[]
    for line in record['lines']:
        out.append(line)
        if line.startswith('BUILD Q '):out.append(histline(build,'BUILD_HIST'))
        elif line.startswith('SHALLOW '):out.append(histline(shallow))
        elif line.startswith('REFINE_PREFIX '):
            out.append(histline(refine));out.extend(f'PLAN {k} {lo} {hi} {n}' for k,(lo,hi,n) in enumerate(chunks))
        elif line.startswith('WEIGHTED_CHUNK '):
            _,a,b,*_=line.split();lo,hi,n=chunks[int(a)];h,v=expected(j for j,_ in work[lo:hi]);out.append(histline(h))
    raw=('\n'.join(out)+'\n').encode();assert hashlib.sha256(raw).hexdigest()==record['sha256'],file
    if Path(file).exists():assert Path(file).read_bytes()==raw
    else:Path(file).write_bytes(raw)
    print('EXACT_RECONSTRUCTION',file,len(raw))
