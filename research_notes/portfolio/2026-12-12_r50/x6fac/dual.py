"""Keep the full factored synthetic input strictly on the validation side."""
import runpy
import sys
from pathlib import Path
from hashlib import sha256

api=runpy.run_path(str(Path(__file__).with_name('readout.py')))
if len(sys.argv)==1:
    print('static const Input inputs[] = {')
    for b,i,p,q,sel in api['cases']():
        print('{%d,%d,%d,%d,{%s}},' % (b,i,p,q,','.join(map(str,sel))))
    print('};')
elif len(sys.argv)==3:
    n=0
    for (u,t),line in zip(api['rows'](sys.argv[1]),Path(sys.argv[2]).read_text().splitlines(),strict=True):
        vals=[u['b'],u['i'],u['N']]
        for a,hot,w in u['seeds'].values():
            vals.extend(k for z in a for k in z)
            vals.extend(hot)
        assert ' '.join(map(str,vals))==line,(u['b'],u['i'])
        n+=1
    print(n,sha256(Path(sys.argv[2]).read_bytes()).hexdigest())
else:
    raise SystemExit('usage: dual.py [raw reference]')
