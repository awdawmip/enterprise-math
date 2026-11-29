from pathlib import Path
import numpy as np, hashlib, json
C=2331
A=[(b,b//13,13*(b%13)-1) for b in range(4,180) if b%13]
def hist(lines,prefix):
    a=np.zeros(C+1,dtype=np.int64)
    for t in next(l for l in lines if l.startswith(prefix+' ')).split()[1:]:
        i,n=map(int,t.split(':'));a[i]=n
    return a
def suffix(Q):
    R=C-169*Q
    D=np.zeros((len(A)+1,Q+1,R+1),dtype=np.int64);D[-1,0,0]=1
    for i in range(len(A)-1,-1,-1):
        _,q,w=A[i];d=D[i];d[:]=D[i+1]
        if q:
            for j in range(q,Q+1):d[j,w:]+=d[j-q,:-w]
        else:
            for j in range(w):d[:,j::w]=np.cumsum(d[:,j::w],axis=1)
    return D
D=suffix(10);d=D[0,10].copy(); assert int(d.sum())==186722182; del D
D=suffix(8);Q=8;R=C-169*Q;assert int(D[0,Q].sum())==1615733203
out=[]
for lo,hi in [(20100000,30100000),(30100000,70100000),(70100000,71100000)]:
    path=Path(f'slab_{lo}.txt'); lines=path.read_text().splitlines();assert lines[0]==f'RANK {lo} {hi} TOTAL 1615733203' and lines[-1]=='COMPLETE' and not any(l.startswith('MATCH ') for l in lines);assert next(l for l in lines if l.startswith('LEFT ')).endswith('VALID 0');assert np.array_equal(hist(lines,'LEFT_HIST')[169*10:],d)
    rh=np.zeros(C+1,dtype=np.int64); counts=[0,0]
    def rec(i,q,r,rank):
        counts[0]+=1; a=D[i,q,:r+1];n=int(a.sum())
        if not n or rank>=hi or rank+n<=lo:return
        if lo<=rank and rank+n<=hi:
            rh[C-r:C+1]+=a;counts[1]+=1;return
        if q==0:
            if lo<=rank<hi:rh[C-r]+=1
            rank+=1
        for j in range(i,len(A)):
            _,v,w=A[j]
            if v>q:break
            if w>r:continue
            k=int(D[j,q-v,:r-w+1].sum())
            if k and rank+k>lo and rank<hi:rec(j,q-v,r-w,rank)
            rank+=k
            if rank>=hi:break
    rec(0,Q,R,0)
    assert int(rh.sum())==hi-lo and np.array_equal(rh,hist(lines,'RIGHT_HIST'))
    out.append({'scope':[lo,hi],'right_coeffs':int(np.count_nonzero(rh)),'verifier_nodes':counts[0],'whole_suffix_subtrees':counts[1],'observations':[l for l in lines if l.startswith(('RANK ','RIGHT ','LEFT '))]})
assert Path('slab_70100000.txt').read_bytes()==Path('slab_70100000_baseline.txt').read_bytes()
# Extremal bit layout combinations: key, rank including bit 30, x, rem, all carry choices.
from itertools import product
cases=0
for k,rank,x,rem,e in product([0,13**9-1],[0,(1<<30)-1,1<<30,1615733202],product([0,28560],repeat=3),[0,979],product([-1,0,1],repeat=3)):
    kr=(k<<30)|(rank&((1<<30)-1)); p=sum(v<<(15*j) for j,v in enumerate(x))|(rem<<45)|sum((v+1)<<(55+2*j) for j,v in enumerate(e))|((rank>>30)<<61)
    assert kr<1<<64 and p<1<<64 and kr>>30==k and ((kr&((1<<30)-1))|((p>>61)<<30))==rank and tuple((p>>(15*j))&32767 for j in range(3))==x and ((p>>45)&1023)==rem and tuple(((p>>(55+2*j))&3)-1 for j in range(3))==e
    cases+=1
files=['high_q.cpp','rank_carry_next.cpp','rank_core.hpp','packed_right.cpp','verify_1800.py']+[str(p) for p in sorted(Path('.').glob('slab_*'))]
result={'left_coeffs':int(np.count_nonzero(d)),'slabs':out,'crosscheck_stdout_identical':True,'packing_boundary_cases':cases,'hashes':{f:hashlib.sha256(Path(f).read_bytes()).hexdigest() for f in files}}
Path('certificate_1800.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
